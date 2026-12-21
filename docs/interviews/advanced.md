# Interview Track: Advanced Production Architecture, Serving & Security (Q26–Q40)

## Advanced Production Architecture, Serving & Security (Q26–Q40)

26. **Excessive Agency & How to Limit It**: Granting an agent broad write/delete/external permissions. Mitigate with least-privilege read-only defaults, tool allowlists, parameter bounds, and mandatory human approval for destructive or financial actions.
27. **Designing a 10M-User Support Agent**: Stateless API gateway + JWT tenant isolation -> async queue/SSE streaming -> deterministic FAQ/routing layer -> hybrid RAG with tenant ACLs -> bounded agent fallback -> human handoff + Langfuse/OTel telemetry + strict token/rate limits.
28. **Debugging Dev-Works / Prod-Fails Agents**: Inspect full production traces (not just final output), diff prompt/model/retriever versions, replay failing traces locally against golden fixtures, and check for context truncation, rate-limit retries, or messy real-world documents.
29. **What Is Context Engineering**: Systematically curating what enters the finite context window at every step — tool definitions, retrieved evidence, memory summaries, and pruned history — to maximize signal-to-noise ratio.
30. **vLLM vs. Ollama**: Ollama optimizes single-user local ergonomics (GGUF, CLI); vLLM optimizes multi-user GPU server throughput via PagedAttention, continuous batching, and tensor parallelism.
31. **Calculating VRAM Requirements**: $\text{Total VRAM} \approx \text{Weight Memory} + \text{KV Cache} + \text{Activation/CUDA Overhead}$. For 4-bit weights, weights take roughly $0.55\text{–}0.65\text{ GB}$ per billion parameters; add ~20–30% headroom plus per-concurrent-sequence KV cache.
32. **Speculative Decoding**: Using a small fast draft model to propose multiple tokens that a larger target model verifies in parallel, reducing generation latency without altering output distribution.
33. **Why Prefix Caching Matters for Agents**: Multi-step agent loops resend the same long system prompt, tool schemas, and early conversation turns repeatedly; caching KV states for shared prefixes cuts time-to-first-token and compute cost dramatically.
34. **Versioning Prompts and Agents**: Treat system prompts, tool schemas, model IDs, and retriever configs as versioned immutable artifacts in Git/registry, gated by automated eval suites before rollout.
35. **What Is GRPO**: Group Relative Policy Optimization — a reinforcement learning post-training method that scores groups of sampled completions against verifiable rewards without requiring a separate value/critic network, lowering memory overhead.
36. **Building a Golden Dataset from Scratch**: Start with 30–50 realistic synthetic and domain-expert-written cases covering happy paths, edge cases, adversarial prompts, and unanswerable queries; expand continuously from real anonymized production failures.
37. **A2A vs. MCP**: MCP standardizes how an agent connects to tools and data sources (agent-to-tool); A2A (Agent-to-Agent) protocols standardize capability discovery, task delegation, and state exchange between independent agents across service boundaries.
38. **Failure Modes of Multi-Agent Systems**: Context loss across handoffs, infinite critic/writer ping-pong loops, conflicting tool mutations, multiplied token latency/cost, and unclear error attribution.
39. **Build vs. Buy an Agent Platform**: Buy when speed-to-market and standard SaaS connectors outweigh customization; build over open-source primitives when data residency, unit economics, custom workflows, or deep backend integration are core differentiators.
40. **Key Shifts in Agent Engineering (2024–2026)**: Shift from brittle monolithic prompt chains to typed graphs and bounded workflows, standardization of tool integration via MCP, stronger small open-weight models, prefix caching, and treating evals + tracing as first-class CI gates.

---
