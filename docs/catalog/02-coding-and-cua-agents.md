# 02 — Coding and Computer-Use Agents

Autonomous coding assistants, IDE extensions, CLI agents, browser automation engines, and computer-use agents.

> **Catalog Status**: 22 unique entries (0 independently verified, 22 pending upstream verification). Records marked `pending` have not yet been audited against upstream license files.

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
| **Aider** (`aider`) | Coding agent | Python | Apache-2.0 (open source) | unknown | Pending | [Project](https://github.com/Aider-AI/aider) |
| **browser-use** (`browser-use`) | Browser agent | Python | MIT (open source) | unknown | Pending | [Project](https://github.com/browser-use/browser-use) |
| **Cline** (`cline`) | IDE agent | TypeScript | Apache-2.0 (open source) | unknown | Pending | [Project](https://github.com/cline/cline) |
| **Continue** (`continue`) | IDE agent | TypeScript | Apache-2.0 (open source) | unknown | Pending | [Project](https://github.com/continuedev/continue) |
| **Gemini CLI** (`gemini-cli`) | Coding agent | TypeScript | Apache-2.0 (open source) | unknown | Pending | [Project](https://github.com/google-gemini/gemini-cli) |
| **goose** (`goose`) | Coding agent | Rust | Apache-2.0 (open source) | unknown | Pending | [Project](https://github.com/block/goose) |
| **GPT Engineer** (`gpt-engineer`) | Scaffolding | Python | MIT (open source) | unknown | Pending | [Project](https://github.com/AntonOsika/gpt-engineer) |
| **Kilo Code** (`kilo-code`) | IDE agent | TypeScript | Apache-2.0 (open source) | unknown | Pending | [Project](https://github.com/Kilo-Org/kilocode) |
| **Midscene** (`midscene`) | Browser agent | TypeScript | MIT (open source) | unknown | Pending | [Project](https://github.com/web-infra-dev/midscene) |
| **Open Interpreter** (`open-interpreter`) | Code execution | Python | AGPL-3.0 (open source) | unknown | Pending | [Project](https://github.com/OpenInterpreter/open-interpreter) |
| **OpenAI Codex CLI** (`openai-codex-cli`) | Coding agent | Rust, TypeScript | Apache-2.0 (open source) | unknown | Pending | [Project](https://github.com/openai/codex) |
| **OpenCode** (`opencode`) | Coding agent | TypeScript, Go | MIT (open source) | unknown | Pending | [Project](https://github.com/sst/opencode) |
| **OpenHands** (`openhands`) | Coding agent | Python, TypeScript | MIT (open source) | unknown | Pending | [Project](https://github.com/All-Hands-AI/OpenHands) |
| **Plandex** (`plandex`) | Coding agent | Go | MIT (open source) | unknown | Pending | [Project](https://github.com/plandex-ai/plandex) |
| **Playwright** (`playwright`) | Browser control | TypeScript | Apache-2.0 (open source) | unknown | Pending | [Project](https://github.com/microsoft/playwright) |
| **Qwen Code** (`qwen-code`) | Coding agent | TypeScript | Apache-2.0 (open source) | unknown | Pending | [Project](https://github.com/QwenLM/qwen-code) |
| **Roo Code** (`roo-code`) | IDE agent | TypeScript | Apache-2.0 (open source) | unknown | Pending | [Project](https://github.com/RooCodeInc/Roo-Code) |
| **Self-Operating Computer** (`self-operating-computer`) | CUA | Python | MIT (open source) | unknown | Pending | [Project](https://github.com/OthersideAI/self-operating-computer) |
| **Skyvern** (`skyvern`) | Browser agent | Python | AGPL-3.0 (open source) | unknown | Pending | [Project](https://github.com/Skyvern-AI/skyvern) |
| **Stagehand** (`stagehand`) | Browser agent | TypeScript | MIT (open source) | unknown | Pending | [Project](https://github.com/browserbase/stagehand) |
| **SWE-agent** (`swe-agent`) | Research agent | Python | MIT (open source) | unknown | Pending | [Project](https://github.com/SWE-agent/SWE-agent) |
| **UI-TARS** (`ui-tars`) | CUA model | Python | Apache-2.0 (open source) | unknown | Pending | [Project](https://github.com/bytedance/UI-TARS) |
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

Spot a license change, moved repository, or stale status? Open a [Catalog Correction](../../.github/ISSUE_TEMPLATE/correction.md) with an official upstream link.
