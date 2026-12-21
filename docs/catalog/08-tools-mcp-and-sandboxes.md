# 08 — Tools, MCP, and Sandboxes

Model Context Protocol specifications, SDKs, reference servers, tool connectors, and isolated code execution sandboxes.

> **Catalog Status**: 18 unique entries (18 independently verified, 0 pending upstream verification). Records marked `pending` have not yet been audited against upstream license files.

## What Problem This Layer Solves

Standardizing how agents discover and call external tools (via Model Context Protocol) while isolating untrusted code and command execution.

## When to Use It (and When to Skip It)

Use MCP when exposing internal tools across multiple agent clients/IDEs; always use isolated sandboxes when executing agent-generated code.

## Architecture Overview

```mermaid
flowchart LR
  Client["Agent / MCP Client"] <-->|JSON-RPC / Transports| Server["MCP Server (Schema + AuthZ)"]
  Server --> ReadOnly["Validated Domain APIs"]
  Server --> Sandbox["Ephemeral Execution Sandbox"]
```

*Text alternative:* Flowchart showing an MCP client communicating over JSON-RPC with an MCP server that enforces schemas and authorization before calling domain APIs or an ephemeral execution sandbox.

## Catalog Comparison Table

| Name | Sub-Category | Languages | License / Openness | Local | Status | Official Link |
|---|---|---|---|---|---|---|
| **A2A Protocol** (`a2a-protocol`) | Protocol | N/A | Apache-2.0 (open source) | unknown | Verified (2026-12-21) | [Project](https://github.com/a2aproject/A2A) |
| **Arcade** (`arcade`) | Tool platform | Python | MIT (arcade-mcp) + Arcade Cloud (open core) | unknown | Verified (2026-12-21) | [Project](https://github.com/ArcadeAI/arcade-mcp) |
| **Chrome DevTools MCP** (`chrome-devtools-mcp`) | Server | TypeScript | Apache-2.0 (open source) | unknown | Verified (2026-12-22) | [Project](https://github.com/ChromeDevTools/chrome-devtools-mcp) |
| **Composio** (`composio`) | Tool platform | Python, TypeScript | MIT (SDKs/CLI) + Enterprise self-hosting (open core) | unknown | Verified (2026-12-21) | [Project](https://github.com/ComposioHQ/composio) |
| **Daytona** (`daytona`) | Sandbox | Go, TypeScript | Apache-2.0 (legacy public) / private core (open core) | unknown | Verified (2026-12-21) | [Project](https://github.com/daytonaio/daytona) |
| **E2B** (`e2b`) | Sandbox | Python, TypeScript | Apache-2.0 (open source) | unknown | Verified (2026-12-21) | [Project](https://github.com/e2b-dev/E2B) |
| **FastMCP** (`fastmcp`) | SDK | Python | Apache-2.0 (open source) | unknown | Verified (2026-12-21) | [Project](https://github.com/PrefectHQ/fastmcp) |
| **Firecracker** (`firecracker`) | Sandbox | Rust | Apache-2.0 (open source) | unknown | Verified (2026-12-22) | [Project](https://github.com/firecracker-microvm/firecracker) |
| **gVisor** (`gvisor`) | Sandbox | Go | Apache-2.0 (open source) | unknown | Verified (2026-12-22) | [Project](https://github.com/gvisor/gvisor) |
| **MCP Inspector** (`mcp-inspector`) | Dev tool | TypeScript | Apache-2.0 (transitioning from MIT) (open source) | unknown | Verified (2026-12-22) | [Project](https://github.com/modelcontextprotocol/inspector) |
| **MCP Python SDK** (`mcp-python-sdk`) | SDK | Python | MIT (open source) | yes | Verified (2026-12-21) | [Project](https://github.com/modelcontextprotocol/python-sdk) |
| **MCP Servers** (`mcp-servers`) | Reference servers | Python, TypeScript | Apache-2.0 (transitioning from MIT) (open source) | unknown | Verified (2026-12-22) | [Project](https://github.com/modelcontextprotocol/servers) |
| **MCP TypeScript SDK** (`mcp-typescript-sdk`) | SDK | TypeScript | MIT (open source) | unknown | Verified (2026-12-21) | [Project](https://github.com/modelcontextprotocol/typescript-sdk) |
| **microsandbox** (`microsandbox`) | Sandbox | Rust | Apache-2.0 (open source) | unknown | Verified (2026-12-21) | [Project](https://github.com/superradcompany/microsandbox) |
| **Model Context Protocol** (`model-context-protocol`) | Protocol | N/A | MIT / Apache-2.0 (code & spec); CC-BY-4.0 (docs) (open source) | unknown | Verified (2026-12-21) | [Project](https://github.com/modelcontextprotocol/modelcontextprotocol) |
| **Open WebUI Tools** (`open-webui-tools`) | Tool registry | Python | Open WebUI License (main) / MIT (mcpo, open-terminal) (source available) | unknown | Verified (2026-12-21) | [Project](https://github.com/open-webui/open-webui) |
| **Playwright MCP** (`playwright-mcp`) | Server | TypeScript | Apache-2.0 (open source) | unknown | Verified (2026-12-22) | [Project](https://github.com/microsoft/playwright-mcp) |
| **SearxNG** (`searxng`) | Search tool | Python | AGPL-3.0 (open source) | unknown | Verified (2026-12-21) | [Project](https://github.com/searxng/searxng) |

## Verified Entry Notes & Tradeoffs

### A2A Protocol (`a2a-protocol`)

- **Summary**: Protocol component in the tools, mcp, and sandboxes layer; review the upstream repository and documentation for current APIs, runtime prerequisites, and release status.
- **Best for**: Engineers building or evaluating protocol capabilities within the tools, mcp, and sandboxes layer.
- **Tradeoffs**: Pending independent upstream verification of current maintenance status, exact license boundaries, and deployment requirements.
- **Verified license**: `Apache-2.0` ([license source](https://github.com/a2aproject/A2A/blob/main/LICENSE), checked 2026-12-21)

### Arcade (`arcade`)

- **Summary**: Tool platform component in the tools, mcp, and sandboxes layer; review the upstream repository and documentation for current APIs, runtime prerequisites, and release status.
- **Best for**: Engineers building or evaluating tool platform capabilities within the tools, mcp, and sandboxes layer.
- **Tradeoffs**: Pending independent upstream verification of current maintenance status, exact license boundaries, and deployment requirements.
- **Verified license**: `MIT (arcade-mcp) + Arcade Cloud` ([license source](https://pypi.org/project/arcade-mcp/), checked 2026-12-21)

### Chrome DevTools MCP (`chrome-devtools-mcp`)

- **Summary**: Server component in the tools, mcp, and sandboxes layer; review the upstream repository and documentation for current APIs, runtime prerequisites, and release status.
- **Best for**: Engineers building or evaluating server capabilities within the tools, mcp, and sandboxes layer.
- **Tradeoffs**: Apache-2.0 (Chrome DevTools team).
- **Verified license**: `Apache-2.0` ([license source](https://github.com/ChromeDevTools/chrome-devtools-mcp/blob/main/LICENSE), checked 2026-12-22)

### Composio (`composio`)

- **Summary**: Tool platform component in the tools, mcp, and sandboxes layer; review the upstream repository and documentation for current APIs, runtime prerequisites, and release status.
- **Best for**: Engineers building or evaluating tool platform capabilities within the tools, mcp, and sandboxes layer.
- **Tradeoffs**: Pending independent upstream verification of current maintenance status, exact license boundaries, and deployment requirements.
- **Verified license**: `MIT (SDKs/CLI) + Enterprise self-hosting` ([license source](https://github.com/ComposioHQ/composio/blob/next/LICENSE), checked 2026-12-21)

### Daytona (`daytona`)

- **Summary**: Sandbox component in the tools, mcp, and sandboxes layer; review the upstream repository and documentation for current APIs, runtime prerequisites, and release status.
- **Best for**: Engineers building or evaluating sandbox capabilities within the tools, mcp, and sandboxes layer.
- **Tradeoffs**: Pending independent upstream verification of current maintenance status, exact license boundaries, and deployment requirements.
- **Verified license**: `Apache-2.0 (legacy public) / private core` ([license source](https://github.com/daytonaio/daytona), checked 2026-12-21)

### E2B (`e2b`)

- **Summary**: Sandbox component in the tools, mcp, and sandboxes layer; review the upstream repository and documentation for current APIs, runtime prerequisites, and release status.
- **Best for**: Engineers building or evaluating sandbox capabilities within the tools, mcp, and sandboxes layer.
- **Tradeoffs**: Pending independent upstream verification of current maintenance status, exact license boundaries, and deployment requirements.
- **Verified license**: `Apache-2.0` ([license source](https://github.com/e2b-dev/E2B/blob/main/LICENSE), checked 2026-12-21)

### FastMCP (`fastmcp`)

- **Summary**: SDK component in the tools, mcp, and sandboxes layer; review the upstream repository and documentation for current APIs, runtime prerequisites, and release status.
- **Best for**: Engineers building or evaluating sdk capabilities within the tools, mcp, and sandboxes layer.
- **Tradeoffs**: Pending independent upstream verification of current maintenance status, exact license boundaries, and deployment requirements.
- **Verified license**: `Apache-2.0` ([license source](https://github.com/PrefectHQ/fastmcp/blob/main/LICENSE), checked 2026-12-21)

### Firecracker (`firecracker`)

- **Summary**: Sandbox component in the tools, mcp, and sandboxes layer; review the upstream repository and documentation for current APIs, runtime prerequisites, and release status.
- **Best for**: Engineers building or evaluating sandbox capabilities within the tools, mcp, and sandboxes layer.
- **Tradeoffs**: Apache-2.0 (AWS).
- **Verified license**: `Apache-2.0` ([license source](https://github.com/firecracker-microvm/firecracker/blob/master/LICENSE), checked 2026-12-22)

### gVisor (`gvisor`)

- **Summary**: Sandbox component in the tools, mcp, and sandboxes layer; review the upstream repository and documentation for current APIs, runtime prerequisites, and release status.
- **Best for**: Engineers building or evaluating sandbox capabilities within the tools, mcp, and sandboxes layer.
- **Tradeoffs**: Apache-2.0 (Google).
- **Verified license**: `Apache-2.0` ([license source](https://github.com/google/gvisor/blob/master/runsc/main.go), checked 2026-12-22)

### MCP Inspector (`mcp-inspector`)

- **Summary**: Dev tool component in the tools, mcp, and sandboxes layer; review the upstream repository and documentation for current APIs, runtime prerequisites, and release status.
- **Best for**: Engineers building or evaluating dev tool capabilities within the tools, mcp, and sandboxes layer.
- **Tradeoffs**: MCP MIT->Apache-2.0 transition.
- **Verified license**: `Apache-2.0 (transitioning from MIT)` ([license source](https://github.com/modelcontextprotocol/inspector/blob/main/LICENSE), checked 2026-12-22)

### MCP Python SDK (`mcp-python-sdk`)

- **Summary**: Official Python SDK for implementing Model Context Protocol (MCP) servers and clients over standard transports.
- **Best for**: Exposing internal APIs, databases, and domain tools to MCP-compatible agent clients with typed schemas.
- **Tradeoffs**: Protocol specifications evolve quickly; pin SDK versions and validate inputs strictly at server boundaries.
- **Verified license**: `MIT` ([license source](https://github.com/modelcontextprotocol/python-sdk/blob/main/LICENSE), checked 2026-12-21)
- **Related IDs**: `model-context-protocol`, `fastmcp`

### MCP Servers (`mcp-servers`)

- **Summary**: Reference servers component in the tools, mcp, and sandboxes layer; review the upstream repository and documentation for current APIs, runtime prerequisites, and release status.
- **Best for**: Engineers building or evaluating reference servers capabilities within the tools, mcp, and sandboxes layer.
- **Tradeoffs**: MCP MIT->Apache-2.0 transition; docs CC-BY-4.0.
- **Verified license**: `Apache-2.0 (transitioning from MIT)` ([license source](https://github.com/modelcontextprotocol/servers/blob/main/LICENSE), checked 2026-12-22)

### MCP TypeScript SDK (`mcp-typescript-sdk`)

- **Summary**: SDK component in the tools, mcp, and sandboxes layer; review the upstream repository and documentation for current APIs, runtime prerequisites, and release status.
- **Best for**: Engineers building or evaluating sdk capabilities within the tools, mcp, and sandboxes layer.
- **Tradeoffs**: Pending independent upstream verification of current maintenance status, exact license boundaries, and deployment requirements.
- **Verified license**: `MIT` ([license source](https://github.com/modelcontextprotocol/typescript-sdk/blob/main/LICENSE), checked 2026-12-21)

### microsandbox (`microsandbox`)

- **Summary**: Sandbox component in the tools, mcp, and sandboxes layer; review the upstream repository and documentation for current APIs, runtime prerequisites, and release status.
- **Best for**: Engineers building or evaluating sandbox capabilities within the tools, mcp, and sandboxes layer.
- **Tradeoffs**: Pending independent upstream verification of current maintenance status, exact license boundaries, and deployment requirements.
- **Verified license**: `Apache-2.0` ([license source](https://github.com/superradcompany/microsandbox), checked 2026-12-21)

### Model Context Protocol (`model-context-protocol`)

- **Summary**: Protocol component in the tools, mcp, and sandboxes layer; review the upstream repository and documentation for current APIs, runtime prerequisites, and release status.
- **Best for**: Engineers building or evaluating protocol capabilities within the tools, mcp, and sandboxes layer.
- **Tradeoffs**: Pending independent upstream verification of current maintenance status, exact license boundaries, and deployment requirements.
- **Verified license**: `MIT / Apache-2.0 (code & spec); CC-BY-4.0 (docs)` ([license source](https://github.com/modelcontextprotocol/modelcontextprotocol/blob/main/LICENSE), checked 2026-12-21)

### Open WebUI Tools (`open-webui-tools`)

- **Summary**: Tool registry component in the tools, mcp, and sandboxes layer; review the upstream repository and documentation for current APIs, runtime prerequisites, and release status.
- **Best for**: Engineers building or evaluating tool registry capabilities within the tools, mcp, and sandboxes layer.
- **Tradeoffs**: Pending independent upstream verification of current maintenance status, exact license boundaries, and deployment requirements.
- **Verified license**: `Open WebUI License (main) / MIT (mcpo, open-terminal)` ([license source](https://github.com/open-webui/open-webui/blob/main/LICENSE), checked 2026-12-21)

### Playwright MCP (`playwright-mcp`)

- **Summary**: Server component in the tools, mcp, and sandboxes layer; review the upstream repository and documentation for current APIs, runtime prerequisites, and release status.
- **Best for**: Engineers building or evaluating server capabilities within the tools, mcp, and sandboxes layer.
- **Tradeoffs**: Apache-2.0 (Microsoft).
- **Verified license**: `Apache-2.0` ([license source](https://github.com/microsoft/playwright-mcp), checked 2026-12-22)

### SearxNG (`searxng`)

- **Summary**: Search tool component in the tools, mcp, and sandboxes layer; review the upstream repository and documentation for current APIs, runtime prerequisites, and release status.
- **Best for**: Engineers building or evaluating search tool capabilities within the tools, mcp, and sandboxes layer.
- **Tradeoffs**: Pending independent upstream verification of current maintenance status, exact license boundaries, and deployment requirements.
- **Verified license**: `AGPL-3.0` ([license source](https://github.com/searxng/searxng/blob/master/LICENSE), checked 2026-12-21)

## Constraint-Based Decision Guide

- **Standardized tool servers**: Use the official MCP Python or TypeScript SDKs, or FastMCP for concise Python servers.
- **Executing model-generated code**: Use container or microVM sandboxes with CPU, memory, network, and filesystem limits.

## Common Pitfalls and Mitigations

- **Over-broad tool permissions**: Split read-only tools from mutating tools and require explicit approval for destructive actions.
- **Missing input validation**: Treat every LLM-generated tool argument as untrusted user input.

## Related Categories

- [`01-agent-frameworks`](01-agent-frameworks.md)
- [`02-coding-and-cua-agents`](02-coding-and-cua-agents.md)
- [`10-guardrails-and-security`](10-guardrails-and-security.md)

## Corrections & Verification

Spot a license change, moved repository, or stale status? Follow the [Verification & Corrections Methodology](../methodology/index.md) or open a Catalog Correction issue using `.github/ISSUE_TEMPLATE/correction.md`.
