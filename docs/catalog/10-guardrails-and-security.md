# 10 — Guardrails and Security

Runtime policy rails, input/output scanners, prompt-injection defenses, PII redaction, red-teaming tools, and security frameworks.

> **Catalog Status**: 20 unique entries (20 independently verified, 0 pending upstream verification). Records marked `pending` have not yet been audited against upstream license files.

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
| **EU AI Act** (`eu-ai-act`) | Regulation | Regulation | Public Legislation (not applicable) | unknown | Verified (2026-12-22) | [Project](https://artificialintelligenceact.eu/) |
| **garak** (`garak`) | Red teaming | Python | Apache-2.0 (open source) | unknown | Verified (2026-12-21) | [Project](https://github.com/NVIDIA/garak) |
| **Granite Guardian** (`granite-guardian`) | Safety models | Python | Apache-2.0 (open weight) | unknown | Verified (2026-12-22) | [Project](https://github.com/ibm-granite/granite-guardian) |
| **Guardrails AI** (`guardrails-ai`) | Validation | Python | Apache-2.0 (open source) | unknown | Verified (2026-12-21) | [Project](https://github.com/guardrails-ai/guardrails) |
| **HashiCorp Vault** (`hashicorp-vault`) | Secrets | Go | BUSL-1.1 (source available) | unknown | Verified (2026-12-21) | [Project](https://github.com/hashicorp/vault) |
| **India DPDP Act** (`india-dpdp-act`) | Regulation | Regulation | Public Legislation (not applicable) | unknown | Verified (2026-12-22) | [Project](https://www.meity.gov.in/) |
| **LLM Guard** (`llm-guard`) | Security toolkit | Python | MIT (open source) | unknown | Verified (2026-12-21) | [Project](https://github.com/protectai/llm-guard) |
| **MITRE ATLAS** (`mitre-atlas`) | Framework | Guide | Apache-2.0 (legacy) / MITRE Public Release (open source) | unknown | Verified (2026-12-22) | [Project](https://atlas.mitre.org/) |
| **NeMo Guardrails** (`nemo-guardrails`) | Guardrails | Python | Apache-2.0 (open source) | unknown | Verified (2026-12-21) | [Project](https://github.com/NVIDIA-NeMo/Guardrails) |
| **NIST AI Risk Management Framework** (`nist-ai-risk-management-framework`) | Framework | Guide | Public Domain (U.S. Gov) (not applicable) | unknown | Verified (2026-12-22) | [Project](https://www.nist.gov/itl/ai-risk-management-framework) |
| **Open Policy Agent** (`open-policy-agent`) | Authorisation | Go | Apache-2.0 (open source) | unknown | Verified (2026-12-22) | [Project](https://github.com/open-policy-agent/opa) |
| **OWASP Top 10 for LLM Apps** (`owasp-top-10-for-llm-apps`) | Framework | Guide | CC-BY-SA-4.0 (open source) | unknown | Verified (2026-12-22) | [Project](https://genai.owasp.org/llm-top-10/) |
| **Presidio** (`presidio`) | PII | Python | MIT (open source) | unknown | Verified (2026-12-21) | [Project](https://github.com/data-privacy-stack/presidio) |
| **PurpleLlama and Llama Guard** (`purplellama-and-llama-guard`) | Safety models | Python | Llama 4 Community License Agreement (open weight) | unknown | Verified (2026-12-21) | [Project](https://github.com/meta-llama/PurpleLlama) |
| **PyRIT** (`pyrit`) | Red teaming | Python | MIT (open source) | unknown | Verified (2026-12-21) | [Project](https://github.com/Azure/PyRIT) |
| **Rebuff** (`rebuff`) | Injection defence | Python | MIT (unverified file) (unclear) | unknown | Verified (2026-12-21) | [Project](https://github.com/protectai/rebuff) |
| **Semgrep** (`semgrep`) | Code scanning | OCaml, Python | LGPL-2.1 (open source) | unknown | Verified (2026-12-21) | [Project](https://github.com/semgrep/semgrep) |
| **ShieldGemma** (`shieldgemma`) | Safety models | Model | Gemma Terms of Use (open weight) | unknown | Verified (2026-12-21) | [Project](https://huggingface.co/google/shieldgemma-2b) |
| **SPIRE** (`spire`) | Identity | Go | Apache-2.0 (open source) | unknown | Verified (2026-12-22) | [Project](https://github.com/spiffe/spire) |
| **Trivy** (`trivy`) | Supply chain | Go | Apache-2.0 (open source) | unknown | Verified (2026-12-22) | [Project](https://github.com/aquasecurity/trivy) |

## Verified Entry Notes & Tradeoffs

### EU AI Act (`eu-ai-act`)

- **Summary**: Regulation component in the guardrails and security layer; review the upstream repository and documentation for current APIs, runtime prerequisites, and release status.
- **Best for**: Engineers building or evaluating regulation capabilities within the guardrails and security layer.
- **Tradeoffs**: Regulation (EU) 2024/1689 (consolidated 2026).
- **Verified license**: `Public Legislation` ([license source](https://eur-lex.europa.eu/eli/reg/2024/1689/oj/eng), checked 2026-12-22)

### garak (`garak`)

- **Summary**: Red teaming component in the guardrails and security layer; review the upstream repository and documentation for current APIs, runtime prerequisites, and release status.
- **Best for**: Engineers building or evaluating red teaming capabilities within the guardrails and security layer.
- **Tradeoffs**: Pending independent upstream verification of current maintenance status, exact license boundaries, and deployment requirements.
- **Verified license**: `Apache-2.0` ([license source](https://github.com/NVIDIA/garak), checked 2026-12-21)

### Granite Guardian (`granite-guardian`)

- **Summary**: Safety models component in the guardrails and security layer; review the upstream repository and documentation for current APIs, runtime prerequisites, and release status.
- **Best for**: Engineers building or evaluating safety models capabilities within the guardrails and security layer.
- **Tradeoffs**: Apache-2.0 risk-detection models (IBM).
- **Verified license**: `Apache-2.0` ([license source](https://github.com/ibm-granite/granite-guardian/blob/main/LICENSE), checked 2026-12-22)

### Guardrails AI (`guardrails-ai`)

- **Summary**: Validation component in the guardrails and security layer; review the upstream repository and documentation for current APIs, runtime prerequisites, and release status.
- **Best for**: Engineers building or evaluating validation capabilities within the guardrails and security layer.
- **Tradeoffs**: Pending independent upstream verification of current maintenance status, exact license boundaries, and deployment requirements.
- **Verified license**: `Apache-2.0` ([license source](https://github.com/guardrails-ai/guardrails/blob/main/LICENSE), checked 2026-12-21)

### HashiCorp Vault (`hashicorp-vault`)

- **Summary**: Secrets component in the guardrails and security layer; review the upstream repository and documentation for current APIs, runtime prerequisites, and release status.
- **Best for**: Engineers building or evaluating secrets capabilities within the guardrails and security layer.
- **Tradeoffs**: Pending independent upstream verification of current maintenance status, exact license boundaries, and deployment requirements.
- **Verified license**: `BUSL-1.1` ([license source](https://github.com/hashicorp/vault/blob/main/LICENSE), checked 2026-12-21)

### India DPDP Act (`india-dpdp-act`)

- **Summary**: Regulation component in the guardrails and security layer; review the upstream repository and documentation for current APIs, runtime prerequisites, and release status.
- **Best for**: Engineers building or evaluating regulation capabilities within the guardrails and security layer.
- **Tradeoffs**: India Digital Personal Data Protection Act 2023 + Rules 2025.
- **Verified license**: `Public Legislation` ([license source](https://www.meity.gov.in/), checked 2026-12-22)

### LLM Guard (`llm-guard`)

- **Summary**: Security toolkit component in the guardrails and security layer; review the upstream repository and documentation for current APIs, runtime prerequisites, and release status.
- **Best for**: Engineers building or evaluating security toolkit capabilities within the guardrails and security layer.
- **Tradeoffs**: Pending independent upstream verification of current maintenance status, exact license boundaries, and deployment requirements.
- **Verified license**: `MIT` ([license source](https://github.com/protectai/llm-guard/blob/main/LICENSE), checked 2026-12-21)

### MITRE ATLAS (`mitre-atlas`)

- **Summary**: Framework component in the guardrails and security layer; review the upstream repository and documentation for current APIs, runtime prerequisites, and release status.
- **Best for**: Engineers building or evaluating framework capabilities within the guardrails and security layer.
- **Tradeoffs**: Active atlas-data carries MITRE Public Release notice; legacy atlas-navigator-data Apache-2.0.
- **Verified license**: `Apache-2.0 (legacy) / MITRE Public Release` ([license source](https://github.com/mitre-atlas/atlas-navigator-data/blob/main/LICENSE), checked 2026-12-22)

### NeMo Guardrails (`nemo-guardrails`)

- **Summary**: Guardrails component in the guardrails and security layer; review the upstream repository and documentation for current APIs, runtime prerequisites, and release status.
- **Best for**: Engineers building or evaluating guardrails capabilities within the guardrails and security layer.
- **Tradeoffs**: Pending independent upstream verification of current maintenance status, exact license boundaries, and deployment requirements.
- **Verified license**: `Apache-2.0` ([license source](https://github.com/NVIDIA/NeMo-Guardrails/blob/develop/LICENSE.md), checked 2026-12-21)

### NIST AI Risk Management Framework (`nist-ai-risk-management-framework`)

- **Summary**: Framework component in the guardrails and security layer; review the upstream repository and documentation for current APIs, runtime prerequisites, and release status.
- **Best for**: Engineers building or evaluating framework capabilities within the guardrails and security layer.
- **Tradeoffs**: U.S. Government public framework (NIST AI 100-1).
- **Verified license**: `Public Domain (U.S. Gov)` ([license source](https://nvlpubs.nist.gov/nistpubs/ai/nist.ai.100-1.pdf), checked 2026-12-22)

### Open Policy Agent (`open-policy-agent`)

- **Summary**: Authorisation component in the guardrails and security layer; review the upstream repository and documentation for current APIs, runtime prerequisites, and release status.
- **Best for**: Engineers building or evaluating authorisation capabilities within the guardrails and security layer.
- **Tradeoffs**: Apache-2.0 (CNCF graduated).
- **Verified license**: `Apache-2.0` ([license source](https://github.com/open-policy-agent/opa/blob/main/LICENSE), checked 2026-12-22)

### OWASP Top 10 for LLM Apps (`owasp-top-10-for-llm-apps`)

- **Summary**: Framework component in the guardrails and security layer; review the upstream repository and documentation for current APIs, runtime prerequisites, and release status.
- **Best for**: Engineers building or evaluating framework capabilities within the guardrails and security layer.
- **Tradeoffs**: CC-BY-SA-4.0 open content (2026 edition published Aug 2026).
- **Verified license**: `CC-BY-SA-4.0` ([license source](https://github.com/owasp/www-project-top-10-for-large-language-model-applications), checked 2026-12-22)

### Presidio (`presidio`)

- **Summary**: PII component in the guardrails and security layer; review the upstream repository and documentation for current APIs, runtime prerequisites, and release status.
- **Best for**: Engineers building or evaluating pii capabilities within the guardrails and security layer.
- **Tradeoffs**: Pending independent upstream verification of current maintenance status, exact license boundaries, and deployment requirements.
- **Verified license**: `MIT` ([license source](https://github.com/data-privacy-stack/presidio/blob/main/LICENSE), checked 2026-12-21)

### PurpleLlama and Llama Guard (`purplellama-and-llama-guard`)

- **Summary**: Safety models component in the guardrails and security layer; review the upstream repository and documentation for current APIs, runtime prerequisites, and release status.
- **Best for**: Engineers building or evaluating safety models capabilities within the guardrails and security layer.
- **Tradeoffs**: Pending independent upstream verification of current maintenance status, exact license boundaries, and deployment requirements.
- **Verified license**: `Llama 4 Community License Agreement` ([license source](https://github.com/meta-llama/PurpleLlama/blob/main/Llama-Guard4/12B/LICENSE), checked 2026-12-21)

### PyRIT (`pyrit`)

- **Summary**: Red teaming component in the guardrails and security layer; review the upstream repository and documentation for current APIs, runtime prerequisites, and release status.
- **Best for**: Engineers building or evaluating red teaming capabilities within the guardrails and security layer.
- **Tradeoffs**: Pending independent upstream verification of current maintenance status, exact license boundaries, and deployment requirements.
- **Verified license**: `MIT` ([license source](https://github.com/microsoft/PyRIT/blob/main/LICENSE), checked 2026-12-21)

### Rebuff (`rebuff`)

- **Summary**: Injection defence component in the guardrails and security layer; review the upstream repository and documentation for current APIs, runtime prerequisites, and release status.
- **Best for**: Engineers building or evaluating injection defence capabilities within the guardrails and security layer.
- **Tradeoffs**: Pending independent upstream verification of current maintenance status, exact license boundaries, and deployment requirements.
- **Verified license**: `MIT (unverified file)` ([license source](https://github.com/protectai/rebuff), checked 2026-12-21)

### Semgrep (`semgrep`)

- **Summary**: Code scanning component in the guardrails and security layer; review the upstream repository and documentation for current APIs, runtime prerequisites, and release status.
- **Best for**: Engineers building or evaluating code scanning capabilities within the guardrails and security layer.
- **Tradeoffs**: Pending independent upstream verification of current maintenance status, exact license boundaries, and deployment requirements.
- **Verified license**: `LGPL-2.1` ([license source](https://github.com/semgrep/semgrep/blob/develop/LICENSE), checked 2026-12-21)

### ShieldGemma (`shieldgemma`)

- **Summary**: Safety models component in the guardrails and security layer; review the upstream repository and documentation for current APIs, runtime prerequisites, and release status.
- **Best for**: Engineers building or evaluating safety models capabilities within the guardrails and security layer.
- **Tradeoffs**: Pending independent upstream verification of current maintenance status, exact license boundaries, and deployment requirements.
- **Verified license**: `Gemma Terms of Use` ([license source](https://huggingface.co/google/shieldgemma-2-4b-it), checked 2026-12-21)

### SPIRE (`spire`)

- **Summary**: Identity component in the guardrails and security layer; review the upstream repository and documentation for current APIs, runtime prerequisites, and release status.
- **Best for**: Engineers building or evaluating identity capabilities within the guardrails and security layer.
- **Tradeoffs**: Apache-2.0 (CNCF graduated).
- **Verified license**: `Apache-2.0` ([license source](https://github.com/spiffe/spire), checked 2026-12-22)

### Trivy (`trivy`)

- **Summary**: Supply chain component in the guardrails and security layer; review the upstream repository and documentation for current APIs, runtime prerequisites, and release status.
- **Best for**: Engineers building or evaluating supply chain capabilities within the guardrails and security layer.
- **Tradeoffs**: Apache-2.0 (Aqua Security).
- **Verified license**: `Apache-2.0` ([license source](https://github.com/aquasecurity/trivy/blob/main/LICENSE), checked 2026-12-22)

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

Spot a license change, moved repository, or stale status? Follow the [Verification & Corrections Methodology](../methodology/index.md) or open a Catalog Correction issue using `.github/ISSUE_TEMPLATE/correction.md`.
