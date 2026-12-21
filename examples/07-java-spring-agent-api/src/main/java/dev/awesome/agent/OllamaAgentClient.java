package dev.awesome.agent;

import org.springframework.ai.chat.client.ChatClient;
import org.springframework.context.annotation.Profile;
import org.springframework.stereotype.Component;

@Component
@Profile("ollama")
public class OllamaAgentClient implements AgentClient {

  private final ChatClient chatClient;

  public OllamaAgentClient(ChatClient.Builder chatClientBuilder) {
    this.chatClient = chatClientBuilder.build();
  }

  @Override
  public String complete(String prompt) {
    return chatClient.prompt()
        .user(prompt)
        .call()
        .content();
  }
}
