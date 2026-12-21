package dev.awesome.agent;

import java.util.Map;
import org.springframework.http.ResponseEntity;
import org.springframework.web.bind.annotation.PostMapping;
import org.springframework.web.bind.annotation.RequestBody;
import org.springframework.web.bind.annotation.RequestMapping;
import org.springframework.web.bind.annotation.RestController;

@RestController
@RequestMapping("/api/v1/agent")
public class AgentController {
    private final ResilientAgentService service;

    public AgentController(ResilientAgentService service) {
        this.service = service;
    }

    @PostMapping("/run")
    public ResponseEntity<Map<String, String>> run(@RequestBody Map<String, String> body) {
        String output = service.invoke(body.get("prompt"));
        return ResponseEntity.ok(Map.of("status", "ok", "output", output));
    }
}
