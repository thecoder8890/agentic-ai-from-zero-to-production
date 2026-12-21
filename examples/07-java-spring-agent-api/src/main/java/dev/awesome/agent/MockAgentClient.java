package dev.awesome.agent;

import org.springframework.context.annotation.Profile;
import org.springframework.stereotype.Component;

@Component
@Profile("!ollama")
public class MockAgentClient implements AgentClient {
    @Override
    public String complete(String prompt) {
        if (prompt == null || prompt.isBlank()) {
            throw new IllegalArgumentException("Prompt must not be blank");
        }
        return "[mock-agent] Processed request safely: " + prompt.trim();
    }
}
