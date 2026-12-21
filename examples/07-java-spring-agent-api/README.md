# 07 — Java 21 / Spring Boot Agent API (Resilient Gateway Pattern)

Shows how backend Java teams wrap an LLM or agent endpoint behind a clean `AgentClient` interface with input validation, bounded retries, and a lightweight circuit breaker — testable offline with `MockAgentClient`.

## Build & Test (Requires Maven 3.9+ and JDK 21)

```bash
cd examples/07-java-spring-agent-api
mvn test
```
