package main

import (
	"bufio"
	"bytes"
	"encoding/json"
	"fmt"
	"io"
	"os"
	"slices"
	"sort"
	"strings"
)

const ProtocolVersion = "2025-11-25"

type RPCRequest struct {
	JSONRPC string          `json:"jsonrpc"`
	ID      json.RawMessage `json:"id,omitempty"`
	Method  string          `json:"method"`
	Params  json.RawMessage `json:"params,omitempty"`
}

type RPCError struct {
	Code    int    `json:"code"`
	Message string `json:"message"`
}

type RPCResponse struct {
	JSONRPC string          `json:"jsonrpc"`
	ID      json.RawMessage `json:"id,omitempty"`
	Result  any             `json:"result,omitempty"`
	Error   *RPCError       `json:"error,omitempty"`
}

type BudgetInput struct {
	ProjectedCostUSD   float64 `json:"projected_cost_usd"`
	MaxCostUSD         float64 `json:"max_cost_usd"`
	ProjectedTokens    int     `json:"projected_tokens"`
	MaxTokens          int     `json:"max_tokens"`
	ProjectedLatencyMS int     `json:"projected_latency_ms"`
	MaxLatencyMS       int     `json:"max_latency_ms"`
}

type PolicyInput struct {
	RequestedTools        []string `json:"requested_tools"`
	AllowedTools          []string `json:"allowed_tools"`
	MaxSteps              int      `json:"max_steps"`
	TimeoutSeconds        int      `json:"timeout_seconds"`
	AllowExternalEgress   bool     `json:"allow_external_egress"`
	RequiresHumanApproval bool     `json:"requires_human_approval"`
}

func decodeStrict(raw []byte, dst any) error {
	dec := json.NewDecoder(bytes.NewReader(raw))
	dec.DisallowUnknownFields()
	return dec.Decode(dst)
}

func toolResult(payload any, isErr bool) map[string]any {
	b, _ := json.Marshal(payload)
	return map[string]any{
		"content":           []map[string]string{{"type": "text", "text": string(b)}},
		"structuredContent": payload,
		"isError":           isErr,
	}
}

func handleRequest(req RPCRequest) *RPCResponse {
	if len(req.ID) == 0 {
		return nil // notification
	}
	switch req.Method {
	case "initialize":
		return &RPCResponse{
			JSONRPC: "2.0",
			ID:      req.ID,
			Result: map[string]any{
				"protocolVersion": ProtocolVersion,
				"capabilities":    map[string]any{"tools": map[string]any{"listChanged": false}},
				"serverInfo":      map[string]string{"name": "go-agent-guardrails", "version": "1.0.0"},
			},
		}
	case "tools/list":
		return &RPCResponse{
			JSONRPC: "2.0",
			ID:      req.ID,
			Result: map[string]any{
				"tools": []map[string]any{
					{"name": "check_budget_gate", "description": "Evaluate projected cost, tokens, and latency against budget caps."},
					{"name": "validate_agent_policy", "description": "Validate tool allowlists, step caps, timeout, and egress approval."},
				},
			},
		}
	case "tools/call":
		var params struct {
			Name      string          `json:"name"`
			Arguments json.RawMessage `json:"arguments"`
		}
		if err := json.Unmarshal(req.Params, &params); err != nil {
			return &RPCResponse{JSONRPC: "2.0", ID: req.ID, Error: &RPCError{Code: -32602, Message: "invalid params"}}
		}
		switch params.Name {
		case "check_budget_gate":
			var in BudgetInput
			if err := decodeStrict(params.Arguments, &in); err != nil || in.MaxCostUSD < 0 || in.MaxTokens < 0 || in.MaxLatencyMS < 0 {
				return &RPCResponse{JSONRPC: "2.0", ID: req.ID, Result: map[string]any{"content": []map[string]string{{"type": "text", "text": "invalid arguments for check_budget_gate"}}, "isError": true}}
			}
			breaches := []string{}
			if in.ProjectedCostUSD > in.MaxCostUSD {
				breaches = append(breaches, "cost_usd")
			}
			if in.ProjectedTokens > in.MaxTokens {
				breaches = append(breaches, "tokens")
			}
			if in.ProjectedLatencyMS > in.MaxLatencyMS {
				breaches = append(breaches, "latency_ms")
			}
			return &RPCResponse{JSONRPC: "2.0", ID: req.ID, Result: toolResult(map[string]any{
				"allowed":            len(breaches) == 0,
				"breaches":           breaches,
				"headroom_cost_usd":  in.MaxCostUSD - in.ProjectedCostUSD,
				"headroom_tokens":    in.MaxTokens - in.ProjectedTokens,
				"headroom_latency_ms": in.MaxLatencyMS - in.ProjectedLatencyMS,
			}, false)}
		case "validate_agent_policy":
			var in PolicyInput
			if err := decodeStrict(params.Arguments, &in); err != nil || in.MaxSteps < 1 || in.TimeoutSeconds < 1 {
				return &RPCResponse{JSONRPC: "2.0", ID: req.ID, Result: map[string]any{"content": []map[string]string{{"type": "text", "text": "invalid arguments for validate_agent_policy"}}, "isError": true}}
			}
			violations := []string{}
			for _, t := range in.RequestedTools {
				if !slices.Contains(in.AllowedTools, t) {
					violations = append(violations, "tool_not_allowed:"+t)
				}
			}
			if in.MaxSteps > 25 {
				violations = append(violations, "max_steps_exceeded")
			}
			if in.TimeoutSeconds > 300 {
				violations = append(violations, "timeout_exceeded")
			}
			if in.AllowExternalEgress && !in.RequiresHumanApproval {
				violations = append(violations, "egress_requires_approval")
			}
			sort.Strings(violations)
			return &RPCResponse{JSONRPC: "2.0", ID: req.ID, Result: toolResult(map[string]any{
				"valid":      len(violations) == 0,
				"violations": violations,
			}, false)}
		default:
			return &RPCResponse{JSONRPC: "2.0", ID: req.ID, Error: &RPCError{Code: -32602, Message: "Unknown tool: " + params.Name}}
		}
	default:
		return &RPCResponse{JSONRPC: "2.0", ID: req.ID, Error: &RPCError{Code: -32601, Message: "Method not found"}}
	}
}

func serve(in io.Reader, out io.Writer) error {
	scanner := bufio.NewScanner(in)
	scanner.Buffer(make([]byte, 64*1024), 1024*1024)
	for scanner.Scan() {
		line := strings.TrimSpace(scanner.Text())
		if line == "" {
			continue
		}
		var req RPCRequest
		if err := json.Unmarshal([]byte(line), &req); err != nil {
			b, _ := json.Marshal(RPCResponse{JSONRPC: "2.0", Error: &RPCError{Code: -32700, Message: "Parse error"}})
			fmt.Fprintln(out, string(b))
			continue
		}
		if resp := handleRequest(req); resp != nil {
			b, _ := json.Marshal(resp)
			fmt.Fprintln(out, string(b))
		}
	}
	return scanner.Err()
}

func main() {
	if err := serve(os.Stdin, os.Stdout); err != nil {
		fmt.Fprintln(os.Stderr, err)
		os.Exit(1)
	}
}
