# 02 — Coding and Computer-Use Agents

Autonomous coding assistants, IDE extensions, CLI agents, browser automation engines, and computer-use agents.

> **Catalog Status**: 22 unique entries (22 independently verified, 0 pending upstream verification). Records marked `pending` have not yet been audited against upstream license files.

## What Problem This Layer Solves

Automating repository-scale code edits, test-driven bug fixes, browser workflows, and GUI desktop actions safely.

## When to Use It (and When to Skip It)

Use coding agents for scoped refactors, migration scripts, and CI-assisted PRs; use browser/CUA agents only when no stable API exists. Skip autonomous execution on production credentials or unreviewed main branches.

## Architecture Overview

```mermaid
flowchart LR
  Task["Scoped Issue / Task"] --> Plan["Repo Map & Diff Plan"]
  Plan --> Sandbox["Isolated Execution Sandbox"]
  Sandbox --> Tests["Automated Lint & Test Gate"]
  Tests -->|Fail| Plan
  Tests -->|Pass| Review["Human Diff Approval"]
```

*Text alternative:* Flowchart showing a scoped task moving through repository mapping, isolated sandbox execution, automated test gates with retry loop, and mandatory human diff approval.

## Catalog Comparison Table

| Name | Sub-Category | Languages | License / Openness | Local | Status | Official Link |
|---|---|---|---|---|---|---|
| **Aider** (`aider`) | Coding agent | Python | Apache-2.0 (open source) | unknown | Verified (2026-12-21) | [Project](https://github.com/Aider-AI/aider) |
| **browser-use** (`browser-use`) | Browser agent | Python | MIT (open source) | unknown | Verified (2026-12-22) | [Project](https://github.com/browser-use/browser-use) |
| **Cline** (`cline`) | IDE agent | TypeScript | Apache-2.0 (open source) | unknown | Verified (2026-12-21) | [Project](https://github.com/cline/cline) |
| **Continue** (`continue`) | IDE agent | TypeScript | Apache-2.0 (open source) | unknown | Verified (2026-12-22) | [Project](https://github.com/continuedev/continue) |
| **Gemini CLI** (`gemini-cli`) | Coding agent | TypeScript | Apache-2.0 (open source) | unknown | Verified (2026-12-22) | [Project](https://github.com/google-gemini/gemini-cli) |
| **goose** (`goose`) | Coding agent | Rust | Apache-2.0 (open source) | unknown | Verified (2026-12-21) | [Project](https://github.com/aaif-goose/goose) |
| **GPT Engineer** (`gpt-engineer`) | Scaffolding | Python | MIT (open source) | unknown | Verified (2026-12-21) | [Project](https://github.com/AntonOsika/gpt-engineer) |
| **Kilo Code** (`kilo-code`) | IDE agent | TypeScript | MIT (open source) | unknown | Verified (2026-12-22) | [Project](https://github.com/Kilo-Org/kilocode) |
| **Midscene** (`midscene`) | Browser agent | TypeScript | MIT (open source) | unknown | Verified (2026-12-22) | [Project](https://github.com/web-infra-dev/midscene) |
| **Open Interpreter** (`open-interpreter`) | Code execution | Python | Apache-2.0 (open source) | unknown | Verified (2026-12-21) | [Project](https://github.com/openinterpreter/openinterpreter) |
| **OpenAI Codex CLI** (`openai-codex-cli`) | Coding agent | Rust, TypeScript | Apache-2.0 (open source) | unknown | Verified (2026-12-22) | [Project](https://github.com/openai/codex) |
| **OpenCode** (`opencode`) | Coding agent | TypeScript, Go | MIT (open source) | unknown | Verified (2026-12-22) | [Project](https://github.com/anomalyco/opencode) |
| **OpenHands** (`openhands`) | Coding agent | Python, TypeScript | MIT (open source) | unknown | Verified (2026-12-21) | [Project](https://github.com/OpenHands/OpenHands) |
| **Plandex** (`plandex`) | Coding agent | Go | MIT (open source) | unknown | Verified (2026-12-22) | [Project](https://github.com/plandex-ai/plandex) |
| **Playwright** (`playwright`) | Browser control | TypeScript | Apache-2.0 (open source) | unknown | Verified (2026-12-22) | [Project](https://github.com/microsoft/playwright) |
| **Qwen Code** (`qwen-code`) | Coding agent | TypeScript | Apache-2.0 (open source) | unknown | Verified (2026-12-22) | [Project](https://github.com/QwenLM/qwen-code) |
| **Roo Code** (`roo-code`) | IDE agent | TypeScript | Apache-2.0 (open source) | unknown | Verified (2026-12-22) | [Project](https://github.com/RooCodeInc/Roo-Code) |
| **Self-Operating Computer** (`self-operating-computer`) | CUA | Python | MIT (open source) | unknown | Verified (2026-12-22) | [Project](https://github.com/OthersideAI/self-operating-computer) |
| **Skyvern** (`skyvern`) | Browser agent | Python | AGPL-3.0 (open source) | unknown | Verified (2026-12-21) | [Project](https://github.com/Skyvern-AI/skyvern) |
| **Stagehand** (`stagehand`) | Browser agent | TypeScript | MIT (open source) | unknown | Verified (2026-12-22) | [Project](https://github.com/browserbase/stagehand) |
| **SWE-agent** (`swe-agent`) | Research agent | Python | MIT (open source) | unknown | Verified (2026-12-22) | [Project](https://github.com/SWE-agent/SWE-agent) |
| **UI-TARS** (`ui-tars`) | CUA model | Python | Apache-2.0 (open source) | unknown | Verified (2026-12-22) | [Project](https://github.com/bytedance/UI-TARS) |

## Verified Entry Notes & Tradeoffs

### Aider (`aider`)

- **Summary**: Coding agent component in the coding and computer-use agents layer; review the upstream repository and documentation for current APIs, runtime prerequisites, and release status.
- **Best for**: Engineers building or evaluating coding agent capabilities within the coding and computer-use agents layer.
- **Tradeoffs**: Pending independent upstream verification of current maintenance status, exact license boundaries, and deployment requirements.
- **Verified license**: `Apache-2.0` ([license source](https://github.com/Aider-AI/aider/blob/main/LICENSE.txt), checked 2026-12-21)

### browser-use (`browser-use`)

- **Summary**: Browser agent component in the coding and computer-use agents layer; review the upstream repository and documentation for current APIs, runtime prerequisites, and release status.
- **Best for**: Engineers building or evaluating browser agent capabilities within the coding and computer-use agents layer.
- **Tradeoffs**: MIT License.
- **Verified license**: `MIT` ([license source](https://github.com/browser-use/browser-use/blob/main/LICENSE), checked 2026-12-22)

### Cline (`cline`)

- **Summary**: IDE agent component in the coding and computer-use agents layer; review the upstream repository and documentation for current APIs, runtime prerequisites, and release status.
- **Best for**: Engineers building or evaluating ide agent capabilities within the coding and computer-use agents layer.
- **Tradeoffs**: Pending independent upstream verification of current maintenance status, exact license boundaries, and deployment requirements.
- **Verified license**: `Apache-2.0` ([license source](https://github.com/cline/cline), checked 2026-12-21)

### Continue (`continue`)

- **Summary**: IDE agent component in the coding and computer-use agents layer; review the upstream repository and documentation for current APIs, runtime prerequisites, and release status.
- **Best for**: Engineers building or evaluating ide agent capabilities within the coding and computer-use agents layer.
- **Tradeoffs**: Apache-2.0 (continuedev/continue).
- **Verified license**: `Apache-2.0` ([license source](https://github.com/continuedev/continue/blob/main/LICENSE), checked 2026-12-22)

### Gemini CLI (`gemini-cli`)

- **Summary**: Coding agent component in the coding and computer-use agents layer; review the upstream repository and documentation for current APIs, runtime prerequisites, and release status.
- **Best for**: Engineers building or evaluating coding agent capabilities within the coding and computer-use agents layer.
- **Tradeoffs**: Apache-2.0 (google-gemini/gemini-cli).
- **Verified license**: `Apache-2.0` ([license source](https://github.com/google-gemini/gemini-cli/blob/main/LICENSE), checked 2026-12-22)

### goose (`goose`)

- **Summary**: Coding agent component in the coding and computer-use agents layer; review the upstream repository and documentation for current APIs, runtime prerequisites, and release status.
- **Best for**: Engineers building or evaluating coding agent capabilities within the coding and computer-use agents layer.
- **Tradeoffs**: Pending independent upstream verification of current maintenance status, exact license boundaries, and deployment requirements.
- **Verified license**: `Apache-2.0` ([license source](https://github.com/aaif-goose/goose/blob/main/LICENSE), checked 2026-12-21)

### GPT Engineer (`gpt-engineer`)

- **Summary**: Scaffolding component in the coding and computer-use agents layer; review the upstream repository and documentation for current APIs, runtime prerequisites, and release status.
- **Best for**: Engineers building or evaluating scaffolding capabilities within the coding and computer-use agents layer.
- **Tradeoffs**: Pending independent upstream verification of current maintenance status, exact license boundaries, and deployment requirements.
- **Verified license**: `MIT` ([license source](https://github.com/AntonOsika/gpt-engineer), checked 2026-12-21)

### Kilo Code (`kilo-code`)

- **Summary**: IDE agent component in the coding and computer-use agents layer; review the upstream repository and documentation for current APIs, runtime prerequisites, and release status.
- **Best for**: Engineers building or evaluating ide agent capabilities within the coding and computer-use agents layer.
- **Tradeoffs**: MIT License (Kilo Code; corrected from Apache-2.0).
- **Verified license**: `MIT` ([license source](https://github.com/Kilo-Org/kilocode/blob/main/LICENSE), checked 2026-12-22)

### Midscene (`midscene`)

- **Summary**: Browser agent component in the coding and computer-use agents layer; review the upstream repository and documentation for current APIs, runtime prerequisites, and release status.
- **Best for**: Engineers building or evaluating browser agent capabilities within the coding and computer-use agents layer.
- **Tradeoffs**: MIT License (ByteDance).
- **Verified license**: `MIT` ([license source](https://github.com/web-infra-dev/midscene/blob/main/LICENSE), checked 2026-12-22)

### Open Interpreter (`open-interpreter`)

- **Summary**: Code execution component in the coding and computer-use agents layer; review the upstream repository and documentation for current APIs, runtime prerequisites, and release status.
- **Best for**: Engineers building or evaluating code execution capabilities within the coding and computer-use agents layer.
- **Tradeoffs**: Pending independent upstream verification of current maintenance status, exact license boundaries, and deployment requirements.
- **Verified license**: `Apache-2.0` ([license source](https://github.com/openinterpreter/interpreter-workstation/blob/main/LICENSE), checked 2026-12-21)

### OpenAI Codex CLI (`openai-codex-cli`)

- **Summary**: Coding agent component in the coding and computer-use agents layer; review the upstream repository and documentation for current APIs, runtime prerequisites, and release status.
- **Best for**: Engineers building or evaluating coding agent capabilities within the coding and computer-use agents layer.
- **Tradeoffs**: Apache-2.0 (openai/codex).
- **Verified license**: `Apache-2.0` ([license source](https://github.com/openai/codex/blob/main/LICENSE), checked 2026-12-22)

### OpenCode (`opencode`)

- **Summary**: Coding agent component in the coding and computer-use agents layer; review the upstream repository and documentation for current APIs, runtime prerequisites, and release status.
- **Best for**: Engineers building or evaluating coding agent capabilities within the coding and computer-use agents layer.
- **Tradeoffs**: MIT (anomalyco/opencode; predecessor opencode-ai/opencode archived Sep 2025).
- **Verified license**: `MIT` ([license source](https://github.com/anomalyco/opencode/blob/dev/LICENSE), checked 2026-12-22)

### OpenHands (`openhands`)

- **Summary**: Coding agent component in the coding and computer-use agents layer; review the upstream repository and documentation for current APIs, runtime prerequisites, and release status.
- **Best for**: Engineers building or evaluating coding agent capabilities within the coding and computer-use agents layer.
- **Tradeoffs**: Pending independent upstream verification of current maintenance status, exact license boundaries, and deployment requirements.
- **Verified license**: `MIT` ([license source](https://github.com/OpenHands/OpenHands/blob/main/LICENSE), checked 2026-12-21)

### Plandex (`plandex`)

- **Summary**: Coding agent component in the coding and computer-use agents layer; review the upstream repository and documentation for current APIs, runtime prerequisites, and release status.
- **Best for**: Engineers building or evaluating coding agent capabilities within the coding and computer-use agents layer.
- **Tradeoffs**: MIT; self-hosted local mode active (hosted Cloud shut down).
- **Verified license**: `MIT` ([license source](https://github.com/plandex-ai/plandex/blob/main/LICENSE), checked 2026-12-22)

### Playwright (`playwright`)

- **Summary**: Browser control component in the coding and computer-use agents layer; review the upstream repository and documentation for current APIs, runtime prerequisites, and release status.
- **Best for**: Engineers building or evaluating browser control capabilities within the coding and computer-use agents layer.
- **Tradeoffs**: Apache-2.0 (Microsoft).
- **Verified license**: `Apache-2.0` ([license source](https://github.com/microsoft/playwright/blob/main/LICENSE), checked 2026-12-22)

### Qwen Code (`qwen-code`)

- **Summary**: Coding agent component in the coding and computer-use agents layer; review the upstream repository and documentation for current APIs, runtime prerequisites, and release status.
- **Best for**: Engineers building or evaluating coding agent capabilities within the coding and computer-use agents layer.
- **Tradeoffs**: LICENSE blob present on QwenLM/qwen-code; direct text not browsable.
- **Verified license**: `Apache-2.0` ([license source](https://github.com/QwenLM/qwen-code/blob/main/LICENSE), checked 2026-12-22)

### Roo Code (`roo-code`)

- **Summary**: IDE agent component in the coding and computer-use agents layer; review the upstream repository and documentation for current APIs, runtime prerequisites, and release status.
- **Best for**: Engineers building or evaluating ide agent capabilities within the coding and computer-use agents layer.
- **Tradeoffs**: ARCHIVED May 15, 2026 (extension shut down; README points to ZooCode/Cline).
- **Verified license**: `Apache-2.0` ([license source](https://github.com/RooCodeInc/Roo-Code/blob/main/LICENSE), checked 2026-12-22)

### Self-Operating Computer (`self-operating-computer`)

- **Summary**: CUA component in the coding and computer-use agents layer; review the upstream repository and documentation for current APIs, runtime prerequisites, and release status.
- **Best for**: Engineers building or evaluating cua capabilities within the coding and computer-use agents layer.
- **Tradeoffs**: MIT License.
- **Verified license**: `MIT` ([license source](https://github.com/OthersideAI/self-operating-computer), checked 2026-12-22)

### Skyvern (`skyvern`)

- **Summary**: Browser agent component in the coding and computer-use agents layer; review the upstream repository and documentation for current APIs, runtime prerequisites, and release status.
- **Best for**: Engineers building or evaluating browser agent capabilities within the coding and computer-use agents layer.
- **Tradeoffs**: Pending independent upstream verification of current maintenance status, exact license boundaries, and deployment requirements.
- **Verified license**: `AGPL-3.0` ([license source](https://github.com/Skyvern-AI/skyvern/blob/main/LICENSE), checked 2026-12-21)

### Stagehand (`stagehand`)

- **Summary**: Browser agent component in the coding and computer-use agents layer; review the upstream repository and documentation for current APIs, runtime prerequisites, and release status.
- **Best for**: Engineers building or evaluating browser agent capabilities within the coding and computer-use agents layer.
- **Tradeoffs**: MIT License (pairs with optional Browserbase cloud).
- **Verified license**: `MIT` ([license source](https://github.com/browserbase/stagehand/blob/main/LICENSE), checked 2026-12-22)

### SWE-agent (`swe-agent`)

- **Summary**: Research agent component in the coding and computer-use agents layer; review the upstream repository and documentation for current APIs, runtime prerequisites, and release status.
- **Best for**: Engineers building or evaluating research agent capabilities within the coding and computer-use agents layer.
- **Tradeoffs**: DEPRECATED: development moved to mini-swe-agent per README.
- **Verified license**: `MIT` ([license source](https://github.com/SWE-agent/SWE-agent), checked 2026-12-22)

### UI-TARS (`ui-tars`)

- **Summary**: CUA model component in the coding and computer-use agents layer; review the upstream repository and documentation for current APIs, runtime prerequisites, and release status.
- **Best for**: Engineers building or evaluating cua model capabilities within the coding and computer-use agents layer.
- **Tradeoffs**: ARCHIVED Nov 9, 2026 (read-only); companion UI-TARS-desktop is Apache-2.0.
- **Verified license**: `Apache-2.0` ([license source](https://github.com/bytedance/UI-TARS), checked 2026-12-22)

## Constraint-Based Decision Guide

- **Terminal-first Git workflows**: Evaluate CLI pair programmers with explicit diff review (e.g., Aider).
- **Interactive IDE editing**: Evaluate editor extensions with per-command approval (e.g., Cline, Roo Code).
- **Headless issue-to-PR automation**: Run containerized coding agents (e.g., OpenHands) inside ephemeral sandboxes.
- **Web portal automation without APIs**: Combine structured DOM automation with screenshot verification and strict domain allowlists.

## Common Pitfalls and Mitigations

- **Unconstrained shell access**: Never run coding or CUA agents directly against host credentials or production databases.
- **Secret leakage in prompts/diffs**: Redact `.env` files, tokens, and internal keys before context assembly.
- **Skipping test gates**: Require deterministic unit/integration test execution before opening PRs.

## Related Categories

- [`04-open-weight-models`](04-open-weight-models.md)
- [`08-tools-mcp-and-sandboxes`](08-tools-mcp-and-sandboxes.md)
- [`10-guardrails-and-security`](10-guardrails-and-security.md)

## Corrections & Verification

Spot a license change, moved repository, or stale status? Follow the [Verification & Corrections Methodology](../methodology/index.md) or open a Catalog Correction issue using `.github/ISSUE_TEMPLATE/correction.md`.
