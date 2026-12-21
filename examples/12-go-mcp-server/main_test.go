package main

import (
	"bytes"
	"encoding/json"
	"strings"
	"testing"
)

func TestMCPStdioLifecycleAndTools(t *testing.T) {
	input := strings.Join([]string{
		`{"jsonrpc":"2.0","id":1,"method":"initialize","params":{"protocolVersion":"2025-11-25","capabilities":{},"clientInfo":{"name":"test","version":"0.1"}}}`,
		`{"jsonrpc":"2.0","method":"notifications/initialized"}`,
		`{"jsonrpc":"2.0","id":2,"method":"tools/list","params":{}}`,
		`{"jsonrpc":"2.0","id":3,"method":"tools/call","params":{"name":"check_budget_gate","arguments":{"projected_cost_usd":0.4,"max_cost_usd":1.0,"projected_tokens":12000,"max_tokens":50000,"projected_latency_ms":1800,"max_latency_ms":5000}}}`,
		`{"jsonrpc":"2.0","id":4,"method":"tools/call","params":{"name":"validate_agent_policy","arguments":{"requested_tools":["read_db","shell_exec"],"allowed_tools":["read_db"],"max_steps":30,"timeout_seconds":60,"allow_external_egress":true,"requires_human_approval":false}}}`,
	}, "\n") + "\n"

	var out bytes.Buffer
	if err := serve(strings.NewReader(input), &out); err != nil {
		t.Fatalf("serve failed: %v", err)
	}
	lines := strings.Split(strings.TrimSpace(out.String()), "\n")
	if len(lines) != 4 {
		t.Fatalf("expected 4 responses (notification must emit 0), got %d", len(lines))
	}
	var r3 map[string]any
	if err := json.Unmarshal([]byte(lines[2]), &r3); err != nil {
		t.Fatalf("invalid json: %v", err)
	}
	sc := r3["result"].(map[string]any)["structuredContent"].(map[string]any)
	if sc["allowed"] != true {
		t.Fatalf("expected budget gate allowed=true, got %v", sc)
	}
	var r4 map[string]any
	_ = json.Unmarshal([]byte(lines[3]), &r4)
	sc4 := r4["result"].(map[string]any)["structuredContent"].(map[string]any)
	if sc4["valid"] != false {
		t.Fatalf("expected policy valid=false, got %v", sc4)
	}
}
