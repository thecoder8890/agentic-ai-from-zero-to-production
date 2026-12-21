# 02 — Local LLM Agent (Ollama Adapter + Offline Mock)

Demonstrates a clean `LocalModelAdapter` interface with a deterministic offline `FakeOllamaAdapter` (default) and an opt-in live `OllamaAdapter` targeting `http://localhost:11434/api/chat`.

## Run Offline (Default)

```bash
python3 examples/02-local-llm-agent/local_agent.py "Classify incident: API returning HTTP 503"
```

## Run Live Against Local Ollama (Opt-In)

```bash
python3 examples/02-local-llm-agent/local_agent.py --live --model qwen3:4b "Classify incident: API returning HTTP 503"
```
