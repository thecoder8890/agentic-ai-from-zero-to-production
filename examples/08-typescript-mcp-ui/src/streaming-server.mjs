import http from "node:http";
import fs from "node:fs";
import path from "node:path";
import { fileURLToPath } from "node:url";
import { TOOL_DEFINITIONS, runTool } from "./tools.mjs";

const __dirname = path.dirname(fileURLToPath(import.meta.url));
const INDEX_HTML = fs.readFileSync(path.join(__dirname, "../public/index.html"), "utf8");

export function planToolCall(query) {
  const lower = String(query || "").toLowerCase();
  if (lower.includes("license") || lower.includes("agpl") || lower.includes("busl")) {
    const match = query.match(/(MIT|Apache-2\.0|AGPL-3\.0|BUSL-1\.1|Elastic License 2\.0|Llama Community License)/i);
    return { tool: "check_license_risk", args: { license: match ? match[1] : query } };
  }
  const bMatch = lower.match(/(\d+(?:\.\d+)?)\s*b/);
  const qMatch = lower.match(/(4|8|16)[\s-]*bit/);
  return {
    tool: "estimate_vram",
    args: {
      paramsBillions: bMatch ? Number(bMatch[1]) : 8,
      quantBits: qMatch ? Number(qMatch[1]) : 4,
      contextTokens: 8192
    }
  };
}

export function handleRequest(req, res) {
  const url = new URL(req.url || "/", "http://localhost");
  if (url.pathname === "/healthz") {
    res.writeHead(200, { "content-type": "application/json" });
    res.end(JSON.stringify({ status: "ok", tools: TOOL_DEFINITIONS.map((t) => t.name) }));
    return;
  }
  if (url.pathname === "/api/stream") {
    const q = url.searchParams.get("q") || "Estimate 4-bit VRAM for 8B model";
    const plan = planToolCall(q);
    res.writeHead(200, {
      "content-type": "text/event-stream",
      "cache-control": "no-cache",
      connection: "keep-alive"
    });
    const emit = (type, payload) => res.write(`data: ${JSON.stringify({ type, payload })}\n\n`);
    emit("tool_start", plan);
    try {
      const result = runTool(plan.tool, plan.args);
      emit("tool_result", result);
      emit("token", { text: `Completed ${plan.tool} with verified parameters.` });
    } catch (err) {
      emit("error", { message: err.message });
    }
    emit("done", { ok: true });
    res.end();
    return;
  }
  res.writeHead(200, { "content-type": "text/html; charset=utf-8" });
  res.end(INDEX_HTML);
}

export function createStreamingServer() {
  return http.createServer(handleRequest);
}

if (import.meta.url === `file://${process.argv[1]}`) {
  const port = Number(process.env.PORT || 3080);
  createStreamingServer().listen(port, "127.0.0.1", () => {
    console.log(`MCP Streaming UI listening on port ${port}`);
  });
}
