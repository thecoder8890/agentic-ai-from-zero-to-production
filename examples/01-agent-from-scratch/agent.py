#!/usr/bin/env python3
"""Bounded Think-Act-Observe agent loop using only the Python standard library."""
from __future__ import annotations

import ast
import operator
import re
import sys
from dataclasses import dataclass, field
from typing import Callable

OPS = {
    ast.Add: operator.add,
    ast.Sub: operator.sub,
    ast.Mult: operator.mul,
    ast.Div: operator.truediv,
}

SYNTHETIC_POLICIES = {
    "return": "Synthetic Policy P-101: Standard items may be returned unused within 30 calendar days.",
    "shipping": "Synthetic Policy P-102: Standard domestic shipping takes 3 to 5 business days.",
}


def safe_calculate(expression: str) -> str:
    """Safely evaluate simple arithmetic expressions without eval()."""
    if not re.fullmatch(r"[0-9+\-*/().\s]+", expression):
        raise ValueError("Expression contains disallowed characters")

    def _eval(node):
        if isinstance(node, ast.Constant) and isinstance(node.value, (int, float)):
            return node.value
        if isinstance(node, ast.BinOp) and type(node.op) in OPS:
            return OPS[type(node.op)](_eval(node.left), _eval(node.right))
        if isinstance(node, ast.UnaryOp) and isinstance(node.op, ast.USub):
            return -_eval(node.operand)
        raise ValueError(f"Unsupported AST node: {type(node).__name__}")

    tree = ast.parse(expression, mode="eval")
    result = _eval(tree.body)
    return str(int(result) if isinstance(result, float) and result.is_integer() else result)


def lookup_policy(topic: str) -> str:
    key = topic.strip().lower()
    for k, text in SYNTHETIC_POLICIES.items():
        if k in key:
            return text
    return f"No synthetic policy found for topic {topic!r}."


@dataclass
class AgentResult:
    final_answer: str
    steps_taken: int
    stopped_by_limit: bool
    trace: list[dict] = field(default_factory=list)


class MockPlannerLLM:
    """Deterministic offline planner that emits tool calls or a final answer."""

    def __init__(self, force_loop: bool = False):
        self.force_loop = force_loop

    def next_action(self, goal: str, observations: list[dict]) -> dict:
        if self.force_loop:
            return {"type": "tool", "name": "calculator", "args": {"expression": "1 + 1"}}

        done_tools = {o["tool"] for o in observations}
        expr_match = re.search(r"\([0-9+\-*/().\s]+\)\s*[+\-*/]\s*[0-9]+|[0-9]+\s*[+\-*/]\s*[0-9]+", goal)
        if expr_match and "calculator" not in done_tools:
            return {"type": "tool", "name": "calculator", "args": {"expression": expr_match.group(0)}}
        if ("return" in goal.lower() or "shipping" in goal.lower()) and "lookup_policy" not in done_tools:
            topic = "return" if "return" in goal.lower() else "shipping"
            return {"type": "tool", "name": "lookup_policy", "args": {"topic": topic}}

        parts = [f"{o['tool']}={o['output']}" for o in observations]
        answer = " | ".join(parts) if parts else f"No tool needed for: {goal}"
        return {"type": "final", "content": answer}


class BoundedAgent:
    def __init__(self, llm: MockPlannerLLM, tools: dict[str, Callable], max_steps: int = 5):
        self.llm = llm
        self.tools = tools
        self.max_steps = max_steps

    def run(self, goal: str) -> AgentResult:
        observations: list[dict] = []
        trace: list[dict] = []
        for step in range(1, self.max_steps + 1):
            action = self.llm.next_action(goal, observations)
            if action["type"] == "final":
                trace.append({"step": step, "type": "final"})
                return AgentResult(action["content"], step, False, trace)
            tool_name = action["name"]
            args = action.get("args", {})
            if tool_name not in self.tools:
                output = f"ERROR: Unknown tool {tool_name!r}"
            else:
                try:
                    output = self.tools[tool_name](**args)
                except Exception as exc:
                    output = f"ERROR: {exc}"
            observations.append({"tool": tool_name, "args": args, "output": output})
            trace.append({"step": step, "type": "tool", "tool": tool_name, "output": output})
        return AgentResult(
            final_answer="Stopped: max_steps budget reached without final answer.",
            steps_taken=self.max_steps,
            stopped_by_limit=True,
            trace=trace,
        )


def build_default_agent(max_steps: int = 5, force_loop: bool = False) -> BoundedAgent:
    return BoundedAgent(
        llm=MockPlannerLLM(force_loop=force_loop),
        tools={"calculator": safe_calculate, "lookup_policy": lookup_policy},
        max_steps=max_steps,
    )


if __name__ == "__main__":
    prompt = " ".join(sys.argv[1:]) or "Compute (18 * 4) + 7 and check return policy"
    res = build_default_agent().run(prompt)
    print(f"Answer: {res.final_answer}")
    print(f"Steps: {res.steps_taken} | Stopped by limit: {res.stopped_by_limit}")
