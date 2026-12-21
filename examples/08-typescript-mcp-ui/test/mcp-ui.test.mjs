import test from "node:test";
import assert from "node:assert/strict";
import { runTool } from "../src/tools.mjs";
import { handleRequest } from "../src/streaming-server.mjs";

test("estimate_vram computes expected 4-bit 70B VRAM footprint", () => {
  const res = runTool("estimate_vram", { paramsBillions: 70, quantBits: 4, contextTokens: 8192 });
  assert.equal(res.weightsGb, 35);
  assert.ok(res.estimatedTotalVramGb > 40);
});

test("check_license_risk distinguishes source-available vs OSI permissive", () => {
  assert.equal(runTool("check_license_risk", { license: "BUSL-1.1" }).category, "source-available");
  assert.equal(runTool("check_license_risk", { license: "Apache-2.0" }).osiApproved, true);
});

test("SSE /api/stream emits tool_start, tool_result, token, and done frames", () => {
  let status = 0;
  let headers = {};
  let body = "";
  const mockRes = {
    writeHead(code, hdrs) { status = code; headers = hdrs; },
    write(chunk) { body += chunk; },
    end(chunk = "") { body += chunk; }
  };
  handleRequest({ url: "/api/stream?q=Estimate+4-bit+VRAM+for+70B+model" }, mockRes);
  assert.equal(status, 200);
  assert.match(headers["content-type"] || "", /text\/event-stream/);
  const events = body
    .trim()
    .split("\n\n")
    .map((line) => JSON.parse(line.replace(/^data:\s*/, "")));
  assert.deepEqual(events.map((e) => e.type), ["tool_start", "tool_result", "token", "done"]);
  assert.equal(events[1].payload.weightsGb, 35);
});
