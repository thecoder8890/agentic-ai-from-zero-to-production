# 13 — Voice and Multimodal

Speech-to-text (ASR), text-to-speech (TTS), voice activity detection, real-time voice pipelines, and vision-language tooling.

> **Catalog Status**: 19 unique entries (4 independently verified, 15 pending upstream verification). Records marked `pending` have not yet been audited against upstream license files.

## What Problem This Layer Solves

Building low-latency speech-to-text, text-to-speech, turn-taking, and vision-grounded agent pipelines.

## When to Use It (and When to Skip It)

Use voice pipelines for real-time phone/audio assistants and vision models for UI/document understanding. Account for end-to-end audio latency budgets (<800ms turn-around target) and user consent.

## Architecture Overview

```mermaid
flowchart LR
  Mic["Audio Stream"] --> VAD["Voice Activity Detection"]
  VAD --> ASR["Streaming ASR"]
  ASR --> LLM["Low-Latency LLM"]
  LLM --> TTS["Streaming TTS"]
  TTS --> Spk["Audio Out + Barge-In"]
```

*Text alternative:* Flowchart showing an audio stream moving through VAD, streaming ASR, a low-latency LLM, and streaming TTS with barge-in support.

## Catalog Comparison Table

| Name | Sub-Category | Languages | License / Openness | Local | Status | Official Link |
|---|---|---|---|---|---|---|
| **Kokoro** (`kokoro`) | Text to speech | Python | Apache-2.0 (open weight) | unknown | Verified (2026-12-21) | [Project](https://github.com/hexgrad/kokoro) |
| **LiveKit Agents** (`livekit-agents`) | Voice framework | Python, Node | Apache-2.0 (open source) | unknown | Verified (2026-12-21) | [Project](https://github.com/livekit/agents) |
| **Pipecat** (`pipecat`) | Voice framework | Python | BSD-2-Clause (open source) | partial | Verified (2026-12-21) | [Project](https://github.com/pipecat-ai/pipecat) |
| **Whisper** (`whisper`) | Speech to text | Python | MIT (open weight) | unknown | Verified (2026-12-21) | [Project](https://github.com/openai/whisper) |
| **ChatTTS** (`chattts`) | Text to speech | Python | AGPL-3.0 (open source) | unknown | Pending | [Project](https://github.com/2noise/ChatTTS) |
| **ComfyUI** (`comfyui`) | Image and video | Python | GPL-3.0 (open source) | unknown | Pending | [Project](https://github.com/Comfy-Org/ComfyUI) |
| **Coqui TTS** (`coqui-tts`) | Text to speech | Python | MPL-2.0 (open source) | unknown | Pending | [Project](https://github.com/coqui-ai/TTS) |
| **F5-TTS** (`f5-tts`) | Text to speech | Python | MIT (open source) | unknown | Pending | [Project](https://github.com/SWivid/F5-TTS) |
| **faster-whisper** (`faster-whisper`) | Speech to text | Python | MIT (open source) | unknown | Pending | [Project](https://github.com/SYSTRAN/faster-whisper) |
| **IndicTrans2** (`indictrans2`) | Translation | Python | MIT (open source) | unknown | Pending | [Project](https://github.com/AI4Bharat/IndicTrans2) |
| **Moshi** (`moshi`) | Speech to speech | Python, Rust | Apache-2.0 and CC-BY (open source) | unknown | Pending | [Project](https://github.com/kyutai-labs/moshi) |
| **NVIDIA NeMo** (`nvidia-nemo`) | Speech toolkit | Python | Apache-2.0 (open source) | unknown | Pending | [Project](https://github.com/NVIDIA-NeMo/Speech) |
| **Orpheus TTS** (`orpheus-tts`) | Text to speech | Python | Apache-2.0 (open source) | unknown | Pending | [Project](https://github.com/canopyai/Orpheus-TTS) |
| **Piper** (`piper`) | Text to speech | C++, Python | MIT (open source) | unknown | Pending | [Project](https://github.com/rhasspy/piper) |
| **SAM 2** (`sam-2`) | Vision | Python | Apache-2.0 (open source) | unknown | Pending | [Project](https://github.com/facebookresearch/sam2) |
| **Silero VAD** (`silero-vad`) | Voice activity | Python | MIT (open source) | unknown | Pending | [Project](https://github.com/snakers4/silero-vad) |
| **Ultravox** (`ultravox`) | Speech LLM | Python | MIT (open source) | unknown | Pending | [Project](https://github.com/fixie-ai/ultravox) |
| **whisper.cpp** (`whisper-cpp`) | Speech to text | C++ | MIT (open source) | unknown | Pending | [Project](https://github.com/ggml-org/whisper.cpp) |
| **WhisperX** (`whisperx`) | Speech to text | Python | BSD-2 (open source) | unknown | Pending | [Project](https://github.com/m-bain/whisperX) |

## Verified Entry Notes & Tradeoffs

### Kokoro (`kokoro`)

- **Summary**: Text to speech component in the voice and multimodal layer; review the upstream repository and documentation for current APIs, runtime prerequisites, and release status.
- **Best for**: Engineers building or evaluating text to speech capabilities within the voice and multimodal layer.
- **Tradeoffs**: Pending independent upstream verification of current maintenance status, exact license boundaries, and deployment requirements.
- **Verified license**: `Apache-2.0` ([license source](https://github.com/hexgrad/kokoro/blob/main/LICENSE), checked 2026-12-21)

### LiveKit Agents (`livekit-agents`)

- **Summary**: Voice framework component in the voice and multimodal layer; review the upstream repository and documentation for current APIs, runtime prerequisites, and release status.
- **Best for**: Engineers building or evaluating voice framework capabilities within the voice and multimodal layer.
- **Tradeoffs**: Pending independent upstream verification of current maintenance status, exact license boundaries, and deployment requirements.
- **Verified license**: `Apache-2.0` ([license source](https://github.com/livekit/agents/blob/main/LICENSE), checked 2026-12-21)

### Pipecat (`pipecat`)

- **Summary**: Open-source Python framework for building real-time voice and multimodal conversational agents with streaming pipelines and barge-in support.
- **Best for**: Low-latency voice agents combining VAD, speech-to-text, LLM reasoning, and streaming text-to-speech.
- **Tradeoffs**: Real-time audio pipelines require careful WebRTC/transport tuning and regional deployment close to end users.
- **Verified license**: `BSD-2-Clause` ([license source](https://github.com/pipecat-ai/pipecat/blob/main/LICENSE), checked 2026-12-21)
- **Related IDs**: `faster-whisper`, `qdrant`

### Whisper (`whisper`)

- **Summary**: Speech to text component in the voice and multimodal layer; review the upstream repository and documentation for current APIs, runtime prerequisites, and release status.
- **Best for**: Engineers building or evaluating speech to text capabilities within the voice and multimodal layer.
- **Tradeoffs**: Pending independent upstream verification of current maintenance status, exact license boundaries, and deployment requirements.
- **Verified license**: `MIT` ([license source](https://github.com/openai/whisper/blob/main/LICENSE), checked 2026-12-21)

## Constraint-Based Decision Guide

- **Real-time conversational voice agents**: Evaluate Pipecat or LiveKit Agents with fast VAD and streaming ASR/TTS.
- **Offline or batch transcription**: Evaluate `faster-whisper`, `whisper.cpp`, or `WhisperX` (for diarization).

## Common Pitfalls and Mitigations

- **Ignoring barge-in**: Users interrupt voice agents naturally; cancel active TTS playback cleanly on new speech detection.
- **Privacy & consent**: Obtain explicit consent before recording, transcribing, or storing user audio.

## Related Categories

- [`03-inference-and-serving`](03-inference-and-serving.md)
- [`12-agent-ui-and-low-code`](12-agent-ui-and-low-code.md)
- [`14-deployment-and-infrastructure`](14-deployment-and-infrastructure.md)

## Corrections & Verification

Spot a license change, moved repository, or stale status? Follow the [Verification & Corrections Methodology](../methodology/index.md) or open a Catalog Correction issue using `.github/ISSUE_TEMPLATE/correction.md`.
