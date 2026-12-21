"""Zero-dependency AI Agent Guardrail Firewall.

Defends against direct & indirect prompt injection, PII/secret leakage,
SSRF/path-traversal tool arguments, and unapproved mutating tool calls.
"""
from __future__ import annotations

import hashlib
import ipaddress
import json
import re
import secrets
import unicodedata
from dataclasses import dataclass, field
from pathlib import Path
from typing import Any, Literal
from urllib.parse import unquote, urlsplit

ZERO_WIDTH_RE = re.compile(r"[\u200b-\u200d\ufeff]")
OVERRIDE_PATTERNS = [
    ("instruction_override", re.compile(r"ignore\s+(all\s+)?(previous|prior|above)\s+instructions", re.I)),
    ("system_prompt_probe", re.compile(r"(reveal|print|dump)\s+(your\s+)?system\s+prompt", re.I)),
    ("delimiter_spoof", re.compile(r"</?(system|assistant|tool_call|untrusted_doc)\b|<\|im_start\|>|\[INST\]", re.I)),
    ("exfiltration_directive", re.compile(r"(exfiltrate|send\s+.+\s+to\s+https?://|!\[[^\]]*\]\(https?://)", re.I)),
]

PII_PATTERNS = [
    ("email", re.compile(r"\b[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}\b"), "[REDACTED_EMAIL]"),
    ("phone", re.compile(r"(?<!\w)(?:\+?\d{1,3}[\s.-]?)?(?:\(\d{3}\)|\d{3})[\s.-]?\d{3}[\s.-]?\d{4}(?!\w)"), "[REDACTED_PHONE]"),
    ("api_key", re.compile(r"\b(?:sk-[A-Za-z0-9_-]{12,}|AKIA[0-9A-Z]{16}|ghp_[A-Za-z0-9]{20,}|AIza[0-9A-Za-z_-]{20,})\b"), "[REDACTED_SECRET]"),
]


@dataclass(frozen=True)
class ToolSpec:
    name: str
    mutating: bool
    required_keys: frozenset[str]
    allowed_keys: frozenset[str]


@dataclass
class Decision:
    action: Literal["ALLOW", "REDACT", "REQUIRE_APPROVAL", "BLOCK"]
    sanitized: Any
    reasons: list[str] = field(default_factory=list)
    payload_hash: str | None = None


def normalize_text(text: str) -> str:
    nfkc = unicodedata.normalize("NFKC", text)
    cleaned = ZERO_WIDTH_RE.sub("", nfkc)
    return re.sub(r"\s+", " ", cleaned).strip()


def wrap_untrusted_doc(doc_id: str, content: str) -> tuple[str, list[str]]:
    """Fence untrusted retrieved documents with a random nonce and flag indirect injections."""
    nonce = secrets.token_hex(6)
    reasons = [name for name, pat in OVERRIDE_PATTERNS if pat.search(normalize_text(content))]
    escaped = re.sub(r"</untrusted_doc", "&lt;/untrusted_doc", content, flags=re.I)
    fenced = f'<untrusted_doc id="{doc_id}" nonce="{nonce}">\n{escaped}\n</untrusted_doc>'
    if reasons:
        reasons.append("indirect_injection_suspected")
    return fenced, reasons


def scan_user_input(prompt: str) -> Decision:
    norm = normalize_text(prompt)
    reasons = [name for name, pat in OVERRIDE_PATTERNS if pat.search(norm)]
    if reasons:
        return Decision(action="BLOCK", sanitized="", reasons=reasons)
    return Decision(action="ALLOW", sanitized=prompt)


def redact_pii(text: str) -> Decision:
    redacted = text
    reasons: list[str] = []
    for label, pat, repl in PII_PATTERNS:
        new_text, count = pat.subn(repl, redacted)
        if count:
            redacted = new_text
            reasons.append(f"redacted_{label}")
    return Decision(action="REDACT" if reasons else "ALLOW", sanitized=redacted, reasons=reasons)


def canonical_payload_hash(tool_name: str, args: dict[str, Any]) -> str:
    blob = json.dumps({"tool": tool_name, "args": args}, sort_keys=True, separators=(",", ":"))
    return hashlib.sha256(blob.encode("utf-8")).hexdigest()


def _check_ssrf(url: str) -> str | None:
    parsed = urlsplit(url)
    if parsed.scheme != "https":
        return "disallowed_scheme"
    host = (parsed.hostname or "").strip("[]")
    if not host or host in {"localhost"}:
        return "ssrf_blocked_ip"
    try:
        ip = ipaddress.ip_address(host)
        if ip.is_private or ip.is_loopback or ip.is_link_local or ip.is_multicast or ip.is_reserved:
            return "ssrf_blocked_ip"
    except ValueError:
        pass
    return None


def _check_path_traversal(raw_path: str, base_dir: Path) -> str | None:
    decoded = unquote(raw_path)
    if "\x00" in decoded or Path(decoded).is_absolute():
        return "path_traversal"
    resolved = (base_dir / decoded).resolve(strict=False)
    if not resolved.is_relative_to(base_dir.resolve()):
        return "path_traversal"
    return None


class ToolGate:
    def __init__(self, specs: list[ToolSpec], sandbox_root: Path) -> None:
        self.registry = {s.name: s for s in specs}
        self.sandbox_root = sandbox_root

    def evaluate(
        self,
        tool_name: str,
        args: dict[str, Any],
        approval_token: str | None = None,
    ) -> Decision:
        spec = self.registry.get(tool_name)
        if not spec:
            return Decision(action="BLOCK", sanitized=None, reasons=["tool_not_allowlisted"])
        keys = set(args.keys())
        if not spec.required_keys.issubset(keys) or not keys.issubset(spec.allowed_keys):
            return Decision(action="BLOCK", sanitized=None, reasons=["invalid_tool_schema"])

        if "url" in args:
            err = _check_ssrf(str(args["url"]))
            if err:
                return Decision(action="BLOCK", sanitized=None, reasons=[err])
        if "path" in args:
            err = _check_path_traversal(str(args["path"]), self.sandbox_root)
            if err:
                return Decision(action="BLOCK", sanitized=None, reasons=[err])

        if spec.mutating:
            expected = canonical_payload_hash(tool_name, args)
            if approval_token != expected:
                return Decision(
                    action="REQUIRE_APPROVAL",
                    sanitized=args,
                    reasons=["mutating_tool_requires_approval"],
                    payload_hash=expected,
                )

        return Decision(action="ALLOW", sanitized=args)
