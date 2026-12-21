# Interview Track: Fundamentals & Reliability (Q1–Q12)

## Fundamentals & Reliability (Q1–Q12)

1. **Workflow vs. Agent**: A workflow executes predetermined control flow written in code; an agent lets an LLM dynamically choose the next tool or branch at runtime. *Pitfall*: Using an agent where a deterministic `if/else` workflow is cheaper and more reliable.
2. **Think-Act-Observe Loop**: The runtime sends goal + history + tool schemas to the model, executes any requested tool deterministically, appends the observation, and repeats until a stop condition or `max_steps` is reached.
3. **How Function Calling Works**: You pass JSON schemas describing allowed tools; the model emits structured tool-name + argument JSON (not executable code); your application validates and executes the function and returns the result as a tool message.
4. **ReAct Pattern**: Interleaving reasoning steps with external tool actions reduces hallucination by grounding intermediate conclusions in real observations (Yao et al., 2022).
5. **Why Multi-Step Agents Fail More Often**: Per-step errors compound exponentially ($p^n$). At 95% per-step reliability, a 20-step chain succeeds only ~35.8% of the time. Keep loops short and validate each step.
6. **What Is RAG and When You Do Not Need It**: Retrieval-Augmented Generation fetches relevant external passages at query time. Skip RAG when your knowledge fits cleanly in a cached prompt or when the task is pure formatting/code transformation.
7. **Chunking & Why Chunk Size Matters**: Too small loses surrounding context; too large dilutes embeddings and wastes context tokens. Use structure-aware chunking (headings, tables, sections) with metadata.
8. **What Is an Embedding**: A dense numeric vector representing semantic meaning so similar concepts lie close together under cosine or dot-product similarity.
9. **Vector Database vs. Relational Database**: Relational DBs optimize exact ACID queries and joins; vector DBs optimize approximate nearest neighbor (ANN) search (e.g., HNSW). Extensions like `pgvector` bridge both at moderate scale.
10. **What Is Prompt Injection**: Untrusted user input or retrieved content crafted to hijack model instructions or trigger unauthorized tool calls. Mitigation requires runtime authorization and data/instruction separation, never prompt wording alone.
11. **What Is MCP (Model Context Protocol)**: An open client-server protocol standardizing how agents discover and invoke external tools, resources, and prompts over JSON-RPC transports instead of custom per-app glue code.
12. **Temperature & When to Set It to Zero**: Temperature scales token sampling randomness. Set to `0` (or near-zero) for tool calling, structured JSON extraction, routing, and reproducible evaluations.
