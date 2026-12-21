# 08 — Tools, MCP, and Sandboxes

Model Context Protocol specifications, SDKs, reference servers, tool connectors, and isolated code execution sandboxes.

> **Catalog Status**: 18 unique entries (1 independently verified, 17 pending upstream verification). Records marked `pending` have not yet been audited against upstream license files.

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
| **MCP Python SDK** (`mcp-python-sdk`) | SDK | Python | MIT (open source) | yes | Verified (2026-12-21) | [Project](https://github.com/modelcontextprotocol/python-sdk) |
| **A2A Protocol** (`a2a-protocol`) | Protocol | N/A | Apache-2.0 (open source) | unknown | Pending | [Project](https://github.com/a2aproject/A2A) |
| **Arcade** (`arcade`) | Tool platform | Python | MIT (open source) | unknown | Pending | [Project](https://github.com/ArcadeAI/arcade-ai) |
| **Chrome DevTools MCP** (`chrome-devtools-mcp`) | Server | TypeScript | Apache-2.0 (open source) | unknown | Pending | [Project](https://github.com/ChromeDevTools/chrome-devtools-mcp) |
| **Composio** (`composio`) | Tool platform | Python, TypeScript | Elastic v2 (source available) | unknown | Pending | [Project](https://github.com/ComposioHQ/composio) |
| **Daytona** (`daytona`) | Sandbox | Go, TypeScript | AGPL-3.0 (open source) | unknown | Pending | [Project](https://github.com/daytonaio/daytona) |
| **E2B** (`e2b`) | Sandbox | Python, TypeScript | Apache-2.0 (open source) | unknown | Pending | [Project](https://github.com/e2b-dev/E2B) |
| **FastMCP** (`fastmcp`) | SDK | Python | Apache-2.0 (open source) | unknown | Pending | [Project](https://github.com/jlowin/fastmcp) |
| **Firecracker** (`firecracker`) | Sandbox | Rust | Apache-2.0 (open source) | unknown | Pending | [Project](https://github.com/firecracker-microvm/firecracker) |
| **gVisor** (`gvisor`) | Sandbox | Go | Apache-2.0 (open source) | unknown | Pending | [Project](https://github.com/google/gvisor) |
| **MCP Inspector** (`mcp-inspector`) | Dev tool | TypeScript | MIT (open source) | unknown | Pending | [Project](https://github.com/modelcontextprotocol/inspector) |
| **MCP Servers** (`mcp-servers`) | Reference servers | Python, TypeScript | MIT (open source) | unknown | Pending | [Project](https://github.com/modelcontextprotocol/servers) |
| **MCP TypeScript SDK** (`mcp-typescript-sdk`) | SDK | TypeScript | MIT (open source) | unknown | Pending | [Project](https://github.com/modelcontextprotocol/typescript-sdk) |
| **microsandbox** (`microsandbox`) | Sandbox | Rust | Apache-2.0 (open source) | unknown | Pending | [Project](https://github.com/microsandbox/microsandbox) |
| **Model Context Protocol** (`model-context-protocol`) | Protocol | N/A | MIT (open source) | unknown | Pending | [Project](https://github.com/modelcontextprotocol/modelcontextprotocol) |
| **Open WebUI Tools** (`open-webui-tools`) | Tool registry | Python | BSD-3 (open source) | unknown | Pending | [Project](https://github.com/open-webui/open-webui) |
| **Playwright MCP** (`playwright-mcp`) | Server | TypeScript | Apache-2.0 (open source) | unknown | Pending | [Project](https://github.com/microsoft/playwright-mcp) |
| **SearxNG** (`searxng`) | Search tool | Python | AGPL-3.0 (open source) | unknown | Pending | [Project](https://github.com/searxng/searxng) |

## Verified Entry Notes & Tradeoffs

### MCP Python SDK (`mcp-python-sdk`)

- **Summary**: Official Python SDK for implementing Model Context Protocol (MCP) servers and clients over standard transports.
- **Best for**: Exposing internal APIs, databases, and domain tools to MCP-compatible agent clients with typed schemas.
- **Tradeoffs**: Protocol specifications evolve quickly; pin SDK versions and validate inputs strictly at server boundaries.
- **Verified license**: `MIT` ([license source](https://github.com/modelcontextprotocol/python-sdk/blob/main/LICENSE), checked 2026-12-21)
- **Related IDs**: `model-context-protocol`, `fastmcp`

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

Spot a license change, moved repository, or stale status? Open a [Catalog Correction](../../.github/ISSUE_TEMPLATE/correction.md) with an official upstream link.
