package dev.awesome.agent;

import java.util.concurrent.atomic.AtomicInteger;
import org.springframework.stereotype.Service;

@Service
public class ResilientAgentService {
    private static final int MAX_PROMPT_LENGTH = 4000;
    private static final int MAX_ATTEMPTS = 2;
    private static final int FAILURE_THRESHOLD = 3;

    private final AgentClient client;
    private final AtomicInteger consecutiveFailures = new AtomicInteger(0);

    public ResilientAgentService(AgentClient client) {
        this.client = client;
    }

    public String invoke(String prompt) {
        if (prompt == null || prompt.isBlank()) {
            throw new IllegalArgumentException("Prompt is required");
        }
        if (prompt.length() > MAX_PROMPT_LENGTH) {
            throw new IllegalArgumentException("Prompt exceeds max length of " + MAX_PROMPT_LENGTH);
        }
        if (consecutiveFailures.get() >= FAILURE_THRESHOLD) {
            throw new IllegalStateException("Circuit breaker open: upstream agent temporarily unavailable");
        }

        RuntimeException lastError = null;
        for (int attempt = 1; attempt <= MAX_ATTEMPTS; attempt++) {
            try {
                String response = client.complete(prompt);
                consecutiveFailures.set(0);
                return response;
            } catch (RuntimeException ex) {
                lastError = ex;
                consecutiveFailures.incrementAndGet();
            }
        }
        throw lastError;
    }
}
