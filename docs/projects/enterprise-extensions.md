# Enterprise Backend Extensions

## 4 Optional Enterprise Backend Extensions

These original backend designs extend the core portfolio for senior Java/Python/TypeScript platform engineers:

1. **Enterprise Support Knowledge Agent**: Multi-tenant RAG over internal runbooks with JWT tenant filtering, citation verification, and automatic escalation to human agents when confidence is low.
2. **Compliance Document Review Assistant with Human Approval**: Stateful checkpointed workflow (`examples/05-stateful-approval-workflow/`) that flags policy clauses and pauses for compliance officer sign-off before emitting an audit record.
3. **Event-Driven Agent Work Queue**: Kafka/Redis consumer group processing inbound tickets with token-bucket rate limiting, idempotency keys, and a dead-letter queue for poison messages.
4. **Private On-Premise Java/Spring Boot Agent Gateway**: Spring Boot 3 service (`examples/07-java-spring-agent-api/`) fronting an internal vLLM/Ollama endpoint with timeouts, bounded retries, circuit breaking, and OpenTelemetry spans.
