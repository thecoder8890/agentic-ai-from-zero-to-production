package dev.awesome.agent;

import static org.junit.jupiter.api.Assertions.assertThrows;
import static org.junit.jupiter.api.Assertions.assertTrue;

import org.junit.jupiter.api.Test;

class ResilientAgentServiceTest {
    @Test
    void returnsMockResponseForValidPrompt() {
        ResilientAgentService service = new ResilientAgentService(new MockAgentClient());
        String result = service.invoke("Summarize refund policy");
        assertTrue(result.contains("Summarize refund policy"));
    }

    @Test
    void opensCircuitAfterRepeatedFailures() {
        AgentClient failingClient = prompt -> { throw new RuntimeException("timeout"); };
        ResilientAgentService service = new ResilientAgentService(failingClient);
        assertThrows(RuntimeException.class, () -> service.invoke("first"));
        assertThrows(RuntimeException.class, () -> service.invoke("second"));
        assertThrows(IllegalStateException.class, () -> service.invoke("third"));
    }
}
