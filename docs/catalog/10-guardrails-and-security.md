# 10 — Guardrails and Security

Runtime policy rails, input/output scanners, prompt-injection defenses, PII redaction, red-teaming tools, and security frameworks.

> **Catalog Status**: 20 unique entries (0 independently verified, 20 pending upstream verification). Records marked `pending` have not yet been audited against upstream license files.

## What Problem This Layer Solves

Defending agents against prompt injection, data exfiltration, PII leakage, excessive agency, and unsafe tool invocations.

## When to Use It (and When to Skip It)

Mandatory for any external-facing or enterprise agent with access to private data or write-capable tools. Security controls must be enforced in deterministic runtime code, not only in system prompts.

## Architecture Overview

```mermaid
flowchart LR
  In["User / Untrusted Input"] --> InScan["Input & Injection Scanner"]
  InScan --> Agent["Agent Runtime"]
  Agent --> Policy["Tool Allowlist & AuthZ Policy"]
  Policy --> OutScan["Output & PII Redaction"]
  OutScan --> Resp["Safe Response"]
```

*Text alternative:* Flowchart showing untrusted input passing through an input scanner, agent runtime, deterministic tool allowlist and authorization policy, and output PII redaction before returning a response.

## Catalog Comparison Table

| Name | Sub-Category | Languages | License / Openness | Local | Status | Official Link |
|---|---|---|---|---|---|---|
| **EU AI Act** (`eu-ai-act`) | Regulation | Regulation | Public (unclear) | unknown | Pending | [Project](https://artificialintelligenceact.eu/) |
| **garak** (`garak`) | Red teaming | Python | Apache-2.0 (open source) | unknown | Pending | [Project](https://github.com/NVIDIA/garak) |
| **Granite Guardian** (`granite-guardian`) | Safety models | Python | Apache-2.0 (open source) | unknown | Pending | [Project](https://github.com/ibm-granite/granite-guardian) |
| **Guardrails AI** (`guardrails-ai`) | Validation | Python | Apache-2.0 (open source) | unknown | Pending | [Project](https://github.com/guardrails-ai/guardrails) |
| **HashiCorp Vault** (`hashicorp-vault`) | Secrets | Go | BUSL-1.1 (unclear) | unknown | Pending | [Project](https://github.com/hashicorp/vault) |
| **India DPDP Act** (`india-dpdp-act`) | Regulation | Regulation | Public (unclear) | unknown | Pending | [Project](https://www.meity.gov.in/) |
| **LLM Guard** (`llm-guard`) | Security toolkit | Python | MIT (open source) | unknown | Pending | [Project](https://github.com/protectai/llm-guard) |
| **MITRE ATLAS** (`mitre-atlas`) | Framework | Guide | Public (unclear) | unknown | Pending | [Project](https://atlas.mitre.org/) |
| **NeMo Guardrails** (`nemo-guardrails`) | Guardrails | Python | Apache-2.0 (open source) | unknown | Pending | [Project](https://github.com/NVIDIA/NeMo-Guardrails) |
| **NIST AI Risk Management Framework** (`nist-ai-risk-management-framework`) | Framework | Guide | Public (unclear) | unknown | Pending | [Project](https://www.nist.gov/itl/ai-risk-management-framework) |
| **Open Policy Agent** (`open-policy-agent`) | Authorisation | Go | Apache-2.0 (open source) | unknown | Pending | [Project](https://github.com/open-policy-agent/opa) |
| **OWASP Top 10 for LLM Apps** (`owasp-top-10-for-llm-apps`) | Framework | Guide | CC (unclear) | unknown | Pending | [Project](https://genai.owasp.org/llm-top-10/) |
| **Presidio** (`presidio`) | PII | Python | MIT (open source) | unknown | Pending | [Project](https://github.com/microsoft/presidio) |
| **PurpleLlama and Llama Guard** (`purplellama-and-llama-guard`) | Safety models | Python | Custom (source available) | unknown | Pending | [Project](https://github.com/meta-llama/PurpleLlama) |
| **PyRIT** (`pyrit`) | Red teaming | Python | MIT (open source) | unknown | Pending | [Project](https://github.com/Azure/PyRIT) |
| **Rebuff** (`rebuff`) | Injection defence | Python | Apache-2.0 (open source) | unknown | Pending | [Project](https://github.com/protectai/rebuff) |
| **Semgrep** (`semgrep`) | Code scanning | OCaml, Python | LGPL-2.1 (open source) | unknown | Pending | [Project](https://github.com/semgrep/semgrep) |
| **ShieldGemma** (`shieldgemma`) | Safety models | Model | Gemma terms (unclear) | unknown | Pending | [Project](https://huggingface.co/google/shieldgemma-2b) |
| **SPIRE** (`spire`) | Identity | Go | Apache-2.0 (open source) | unknown | Pending | [Project](https://github.com/spiffe/spire) |
| **Trivy** (`trivy`) | Supply chain | Go | Apache-2.0 (open source) | unknown | Pending | [Project](https://github.com/aquasecurity/trivy) |
## Constraint-Based Decision Guide

- **Input/output scanning (PII, secrets, injection)**: Evaluate LLM Guard or Guardrails AI.
- **Programmable dialogue & topic rails**: Evaluate NeMo Guardrails.
- **Pre-release adversarial probing**: Run automated red-team scanners (e.g., garak) in staging environments.

## Common Pitfalls and Mitigations

- **Relying on prompt instructions for security**: Prompt injection can bypass system-prompt rules; enforce authorization in code.
- **Ignoring indirect prompt injection**: Retrieved documents, web pages, and tool outputs are untrusted data.

## Related Categories

- [`08-tools-mcp-and-sandboxes`](08-tools-mcp-and-sandboxes.md)
- [`09-observability-and-evaluation`](09-observability-and-evaluation.md)
- [`07-memory-and-context`](07-memory-and-context.md)

## Corrections & Verification

Spot a license change, moved repository, or stale status? Open a [Catalog Correction](../../.github/ISSUE_TEMPLATE/correction.md) with an official upstream link.
