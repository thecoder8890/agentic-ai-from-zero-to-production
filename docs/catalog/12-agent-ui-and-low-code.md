# 12 — Agent UI and Low-Code

Self-hosted chat frontends, rapid prototyping UIs, React agent toolkits, and visual workflow builders.

> **Catalog Status**: 16 unique entries (16 independently verified, 0 pending upstream verification). Records marked `pending` have not yet been audited against upstream license files.

## What Problem This Layer Solves

Delivering streaming chat interfaces, tool-call inspectors, human approval controls, and visual workflow builders without building a frontend from scratch.

## When to Use It (and When to Skip It)

Use self-hosted chat UIs for internal teams, React toolkits for custom product UIs, and visual builders for rapid operational workflows.

## Architecture Overview

```mermaid
flowchart LR
  UI["Streaming Agent UI"] <-->|SSE / WebSocket| API["Agent Backend API"]
  API --> Status["Tool Status & Approval Events"]
  Status --> UI
```

*Text alternative:* Flowchart showing a streaming agent UI communicating over SSE or WebSockets with an agent backend API that emits tool status and approval events.

## Catalog Comparison Table

| Name | Sub-Category | Languages | License / Openness | Local | Status | Official Link |
|---|---|---|---|---|---|---|
| **Activepieces** (`activepieces`) | Automation | TypeScript | MIT (core) + Proprietary Enterprise (packages/ee/) (open core) | unknown | Verified (2026-12-22) | [Project](https://github.com/activepieces/activepieces) |
| **AG-UI** (`ag-ui`) | Protocol | TypeScript | MIT (open source) | unknown | Verified (2026-12-21) | [Project](https://github.com/ag-ui-protocol/ag-ui) |
| **AnythingLLM** (`anythingllm`) | Desktop app | JavaScript | MIT (open source) | unknown | Verified (2026-12-21) | [Project](https://github.com/Mintplex-Labs/anything-llm) |
| **assistant-ui** (`assistant-ui`) | React toolkit | TypeScript | MIT (open source) | unknown | Verified (2026-12-22) | [Project](https://github.com/assistant-ui/assistant-ui) |
| **Chainlit** (`chainlit`) | App framework | Python | Apache-2.0 (open source) | unknown | Verified (2026-12-21) | [Project](https://github.com/Chainlit/chainlit) |
| **Cherry Studio** (`cherry-studio`) | Desktop app | TypeScript | AGPL-3.0 (CE) + Commercial (EE) (open core) | unknown | Verified (2026-12-22) | [Project](https://github.com/CherryHQ/cherry-studio) |
| **CopilotKit** (`copilotkit`) | React toolkit | TypeScript | MIT (open source) | unknown | Verified (2026-12-21) | [Project](https://github.com/CopilotKit/CopilotKit) |
| **Gradio** (`gradio`) | App framework | Python | Apache-2.0 (open source) | unknown | Verified (2026-12-21) | [Project](https://github.com/gradio-app/gradio) |
| **Jan** (`jan`) | Desktop app | TypeScript | Apache-2.0 (open source) | unknown | Verified (2026-12-22) | [Project](https://github.com/janhq/jan) |
| **LibreChat** (`librechat`) | Chat UI | TypeScript | MIT (open source) | unknown | Verified (2026-12-21) | [Project](https://github.com/LibreChat-AI/LibreChat) |
| **Lobe Chat** (`lobe-chat`) | Chat UI | TypeScript | LobeHub Community License (source available) | unknown | Verified (2026-12-21) | [Project](https://github.com/lobehub/lobehub) |
| **Open WebUI** (`open-webui`) | Chat UI | Python, Svelte, TypeScript | Open WebUI License (BSD-3 with branding restriction >50 users) (source available) | yes | Verified (2026-12-21) | [Project](https://github.com/open-webui/open-webui) |
| **Reflex** (`reflex`) | App framework | Python | Apache-2.0 (open source) | unknown | Verified (2026-12-22) | [Project](https://github.com/reflex-dev/reflex) |
| **Streamlit** (`streamlit`) | App framework | Python | Apache-2.0 (open source) | unknown | Verified (2026-12-22) | [Project](https://github.com/streamlit/streamlit) |
| **Text generation web UI** (`text-generation-web-ui`) | Local UI | Python | AGPL-3.0 (open source) | unknown | Verified (2026-12-22) | [Project](https://github.com/oobabooga/textgen) |
| **Vercel AI SDK UI** (`vercel-ai-sdk-ui`) | React toolkit | TypeScript | Apache-2.0 (open source) | unknown | Verified (2026-12-22) | [Project](https://github.com/vercel/ai) |

## Verified Entry Notes & Tradeoffs

### Activepieces (`activepieces`)

- **Summary**: Automation component in the agent ui and low-code layer; review the upstream repository and documentation for current APIs, runtime prerequisites, and release status.
- **Best for**: Engineers building or evaluating automation capabilities within the agent ui and low-code layer.
- **Tradeoffs**: Open-core: MIT core + paid Enterprise License in packages/ee/.
- **Verified license**: `MIT (core) + Proprietary Enterprise (packages/ee/)` ([license source](https://github.com/activepieces/activepieces/blob/main/LICENSE), checked 2026-12-22)

### AG-UI (`ag-ui`)

- **Summary**: Protocol component in the agent ui and low-code layer; review the upstream repository and documentation for current APIs, runtime prerequisites, and release status.
- **Best for**: Engineers building or evaluating protocol capabilities within the agent ui and low-code layer.
- **Tradeoffs**: Pending independent upstream verification of current maintenance status, exact license boundaries, and deployment requirements.
- **Verified license**: `MIT` ([license source](https://github.com/ag-ui-protocol/ag-ui/blob/main/LICENSE), checked 2026-12-21)

### AnythingLLM (`anythingllm`)

- **Summary**: Desktop app component in the agent ui and low-code layer; review the upstream repository and documentation for current APIs, runtime prerequisites, and release status.
- **Best for**: Engineers building or evaluating desktop app capabilities within the agent ui and low-code layer.
- **Tradeoffs**: Pending independent upstream verification of current maintenance status, exact license boundaries, and deployment requirements.
- **Verified license**: `MIT` ([license source](https://github.com/Mintplex-Labs/anything-llm/blob/master/LICENSE), checked 2026-12-21)

### assistant-ui (`assistant-ui`)

- **Summary**: React toolkit component in the agent ui and low-code layer; review the upstream repository and documentation for current APIs, runtime prerequisites, and release status.
- **Best for**: Engineers building or evaluating react toolkit capabilities within the agent ui and low-code layer.
- **Tradeoffs**: MIT.
- **Verified license**: `MIT` ([license source](https://github.com/assistant-ui/assistant-ui/blob/main/LICENSE), checked 2026-12-22)

### Chainlit (`chainlit`)

- **Summary**: App framework component in the agent ui and low-code layer; review the upstream repository and documentation for current APIs, runtime prerequisites, and release status.
- **Best for**: Engineers building or evaluating app framework capabilities within the agent ui and low-code layer.
- **Tradeoffs**: Pending independent upstream verification of current maintenance status, exact license boundaries, and deployment requirements.
- **Verified license**: `Apache-2.0` ([license source](https://pypi.org/project/chainlit/), checked 2026-12-21)

### Cherry Studio (`cherry-studio`)

- **Summary**: Desktop app component in the agent ui and low-code layer; review the upstream repository and documentation for current APIs, runtime prerequisites, and release status.
- **Best for**: Engineers building or evaluating desktop app capabilities within the agent ui and low-code layer.
- **Tradeoffs**: Open-core: AGPL-3.0 Community Edition + commercial Enterprise Edition.
- **Verified license**: `AGPL-3.0 (CE) + Commercial (EE)` ([license source](https://github.com/CherryHQ/cherry-studio/blob/main/LICENSE), checked 2026-12-22)

### CopilotKit (`copilotkit`)

- **Summary**: React toolkit component in the agent ui and low-code layer; review the upstream repository and documentation for current APIs, runtime prerequisites, and release status.
- **Best for**: Engineers building or evaluating react toolkit capabilities within the agent ui and low-code layer.
- **Tradeoffs**: Pending independent upstream verification of current maintenance status, exact license boundaries, and deployment requirements.
- **Verified license**: `MIT` ([license source](https://github.com/copilotkit/copilotkit/blob/main/LICENSE), checked 2026-12-21)

### Gradio (`gradio`)

- **Summary**: App framework component in the agent ui and low-code layer; review the upstream repository and documentation for current APIs, runtime prerequisites, and release status.
- **Best for**: Engineers building or evaluating app framework capabilities within the agent ui and low-code layer.
- **Tradeoffs**: Pending independent upstream verification of current maintenance status, exact license boundaries, and deployment requirements.
- **Verified license**: `Apache-2.0` ([license source](https://github.com/gradio-app/gradio), checked 2026-12-21)

### Jan (`jan`)

- **Summary**: Desktop app component in the agent ui and low-code layer; review the upstream repository and documentation for current APIs, runtime prerequisites, and release status.
- **Best for**: Engineers building or evaluating desktop app capabilities within the agent ui and low-code layer.
- **Tradeoffs**: Apache-2.0 (Menlo Research; corrected from AGPL-3.0).
- **Verified license**: `Apache-2.0` ([license source](https://github.com/janhq/jan/blob/main/LICENSE), checked 2026-12-22)

### LibreChat (`librechat`)

- **Summary**: Chat UI component in the agent ui and low-code layer; review the upstream repository and documentation for current APIs, runtime prerequisites, and release status.
- **Best for**: Engineers building or evaluating chat ui capabilities within the agent ui and low-code layer.
- **Tradeoffs**: Pending independent upstream verification of current maintenance status, exact license boundaries, and deployment requirements.
- **Verified license**: `MIT` ([license source](https://github.com/danny-avila/LibreChat), checked 2026-12-21)

### Lobe Chat (`lobe-chat`)

- **Summary**: Chat UI component in the agent ui and low-code layer; review the upstream repository and documentation for current APIs, runtime prerequisites, and release status.
- **Best for**: Engineers building or evaluating chat ui capabilities within the agent ui and low-code layer.
- **Tradeoffs**: Pending independent upstream verification of current maintenance status, exact license boundaries, and deployment requirements.
- **Verified license**: `LobeHub Community License` ([license source](https://github.com/lobehub/lobehub), checked 2026-12-21)

### Open WebUI (`open-webui`)

- **Summary**: Self-hosted web chat interface supporting local and remote LLM backends, document RAG, pipelines, and custom tool integrations.
- **Best for**: Deploying a private, browser-based assistant interface for individuals or small teams.
- **Tradeoffs**: Governed by the custom Open WebUI License, which prohibits altering or removing Open WebUI branding for deployments exceeding 50 end users in a rolling 30-day period without an enterprise license.
- **Verified license**: `Open WebUI License (BSD-3 with branding restriction >50 users)` ([license source](https://github.com/open-webui/open-webui/blob/main/LICENSE), checked 2026-12-21)
- **Related IDs**: `ollama`, `vllm`

### Reflex (`reflex`)

- **Summary**: App framework component in the agent ui and low-code layer; review the upstream repository and documentation for current APIs, runtime prerequisites, and release status.
- **Best for**: Engineers building or evaluating app framework capabilities within the agent ui and low-code layer.
- **Tradeoffs**: Apache-2.0.
- **Verified license**: `Apache-2.0` ([license source](https://github.com/reflex-dev/reflex/blob/main/LICENSE), checked 2026-12-22)

### Streamlit (`streamlit`)

- **Summary**: App framework component in the agent ui and low-code layer; review the upstream repository and documentation for current APIs, runtime prerequisites, and release status.
- **Best for**: Engineers building or evaluating app framework capabilities within the agent ui and low-code layer.
- **Tradeoffs**: Apache-2.0.
- **Verified license**: `Apache-2.0` ([license source](https://github.com/streamlit/streamlit/blob/develop/LICENSE), checked 2026-12-22)

### Text generation web UI (`text-generation-web-ui`)

- **Summary**: Local UI component in the agent ui and low-code layer; review the upstream repository and documentation for current APIs, runtime prerequisites, and release status.
- **Best for**: Engineers building or evaluating local ui capabilities within the agent ui and low-code layer.
- **Tradeoffs**: AGPL-3.0; renamed from text-generation-webui to oobabooga/textgen.
- **Verified license**: `AGPL-3.0` ([license source](https://github.com/oobabooga/textgen/blob/main/LICENSE), checked 2026-12-22)

### Vercel AI SDK UI (`vercel-ai-sdk-ui`)

- **Summary**: React toolkit component in the agent ui and low-code layer; review the upstream repository and documentation for current APIs, runtime prerequisites, and release status.
- **Best for**: Engineers building or evaluating react toolkit capabilities within the agent ui and low-code layer.
- **Tradeoffs**: Apache-2.0 (vercel/ai monorepo).
- **Verified license**: `Apache-2.0` ([license source](https://github.com/vercel/ai/blob/main/LICENSE), checked 2026-12-22)

## Constraint-Based Decision Guide

- **Turnkey self-hosted team chat**: Evaluate LibreChat, Open WebUI (note branding clause >50 users), or AnythingLLM.
- **Custom React product integration**: Evaluate Vercel AI SDK UI or CopilotKit.
- **Rapid Python demos**: Evaluate Chainlit or Streamlit.

## Common Pitfalls and Mitigations

- **Unsafe rendering of model output**: Sanitize HTML/Markdown and links rendered from untrusted tool outputs to prevent XSS.
- **Hiding agent state**: Show tool progress, citations, and explicit approval buttons rather than a silent spinner.

## Related Categories

- [`01-agent-frameworks`](01-agent-frameworks.md)
- [`13-voice-and-multimodal`](13-voice-and-multimodal.md)
- [`14-deployment-and-infrastructure`](14-deployment-and-infrastructure.md)

## Corrections & Verification

Spot a license change, moved repository, or stale status? Follow the [Verification & Corrections Methodology](../methodology/index.md) or open a Catalog Correction issue using `.github/ISSUE_TEMPLATE/correction.md`.
