#!/usr/bin/env python3
"""Minimal read-only JSON-RPC 2.0 MCP-style server and client with strict validation."""
from __future__ import annotations

import json

SYNTHETIC_RECORDS = [
    {"id": "svc-auth", "owner": "identity-team", "tier": 1, "language": "Java"},
    {"id": "svc-rag", "owner": "ai-platform", "tier": 2, "language": "Python"},
    {"id": "svc-billing", "owner": "payments-team", "tier": 1, "language": "Java"},
]

TOOL_SCHEMAS = [
    {
        "name": "search_services",
        "description": "Read-only search over synthetic internal service directory.",
        "inputSchema": {
            "type": "object",
            "properties": {
                "language": {"type": "string"},
                "max_results": {"type": "integer", "minimum": 1, "maximum": 5},
            },
            "additionalProperties": False,
        },
    }
]


class ReadOnlyMCPServer:
    def handle_request(self, raw_json: str) -> str:
        req = json.loads(raw_json)
        req_id = req.get("id")
        method = req.get("method")
        params = req.get("params") or {}

        if method == "tools/list":
            return json.dumps({"jsonrpc": "2.0", "id": req_id, "result": {"tools": TOOL_SCHEMAS}})

        if method == "tools/call":
            name = params.get("name")
            args = params.get("arguments") or {}
            if name != "search_services":
                return self._error(req_id, -32601, f"Tool {name!r} is not allowlisted")
            allowed_keys = {"language", "max_results"}
            extra = set(args.keys()) - allowed_keys
            if extra:
                return self._error(req_id, -32602, f"Unexpected arguments: {sorted(extra)}")
            max_results = args.get("max_results", 5)
            if not isinstance(max_results, int) or not (1 <= max_results <= 5):
                return self._error(req_id, -32602, "max_results must be an integer between 1 and 5")
            lang = args.get("language")
            matches = [
                r for r in SYNTHETIC_RECORDS
                if not lang or r["language"].lower() == str(lang).lower()
            ][:max_results]
            return json.dumps({
                "jsonrpc": "2.0",
                "id": req_id,
                "result": {"content": [{"type": "json", "data": matches}]},
            })

        return self._error(req_id, -32601, f"Unsupported method {method!r}")

    @staticmethod
    def _error(req_id, code: int, message: str) -> str:
        return json.dumps({"jsonrpc": "2.0", "id": req_id, "error": {"code": code, "message": message}})


class MCPClient:
    def __init__(self, server: ReadOnlyMCPServer):
        self.server = server
        self._seq = 0

    def call(self, method: str, params: dict | None = None) -> dict:
        self._seq += 1
        payload = {"jsonrpc": "2.0", "id": self._seq, "method": method, "params": params or {}}
        return json.loads(self.server.handle_request(json.dumps(payload)))


if __name__ == "__main__":
    client = MCPClient(ReadOnlyMCPServer())
    print("Tools:", json.dumps(client.call("tools/list"), indent=2))
    print("Search Java:", json.dumps(client.call("tools/call", {"name": "search_services", "arguments": {"language": "Java", "max_results": 2}}), indent=2))
