import { McpServer } from "@modelcontextprotocol/sdk/server/mcp.js";
import { StdioServerTransport } from "@modelcontextprotocol/sdk/server/stdio.js";
import { z } from "zod";
import { runTool } from "./tools.mjs";

export function createAgentMcpServer(): McpServer {
  const server = new McpServer({
    name: "awesome-ai-agent-engineering-mcp",
    version: "0.1.0"
  });

  server.tool(
    "estimate_vram",
    "Estimate GPU VRAM (GB) for quantized open-weight LLM inference.",
    {
      paramsBillions: z.number().positive(),
      quantBits: z.union([z.literal(4), z.literal(8), z.literal(16)]).default(4),
      contextTokens: z.number().int().positive().default(8192)
    },
    async (args) => ({
      content: [{ type: "text", text: JSON.stringify(runTool("estimate_vram", args), null, 2) }]
    })
  );

  server.tool(
    "check_license_risk",
    "Classify an upstream license string into OSI permissive, copyleft, source-available, or open-weight.",
    { license: z.string().min(1) },
    async (args) => ({
      content: [{ type: "text", text: JSON.stringify(runTool("check_license_risk", args), null, 2) }]
    })
  );

  return server;
}

if (import.meta.url === `file://${process.argv[1]}`) {
  const transport = new StdioServerTransport();
  await createAgentMcpServer().connect(transport);
}
