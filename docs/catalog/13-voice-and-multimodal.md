# 13 — Voice and Multimodal

Speech-to-text (ASR), text-to-speech (TTS), voice activity detection, real-time voice pipelines, and vision-language tooling.

> **Catalog Status**: 19 unique entries (19 independently verified, 0 pending upstream verification). Records marked `pending` have not yet been audited against upstream license files.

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
| **ChatTTS** (`chattts`) | Text to speech | Python | AGPL-3.0 (code) / CC-BY-NC-4.0 (weights) (open weight) | unknown | Verified (2026-12-22) | [Project](https://github.com/2noise/ChatTTS) |
| **ComfyUI** (`comfyui`) | Image and video | Python | GPL-3.0 (open source) | unknown | Verified (2026-12-22) | [Project](https://github.com/Comfy-Org/ComfyUI) |
| **Coqui TTS** (`coqui-tts`) | Text to speech | Python | MPL-2.0 (code) / CPML (XTTS weights) (open weight) | unknown | Verified (2026-12-22) | [Project](https://github.com/coqui-ai/TTS) |
| **F5-TTS** (`f5-tts`) | Text to speech | Python | MIT (code) / CC-BY-NC-4.0 (weights) (open weight) | unknown | Verified (2026-12-22) | [Project](https://github.com/SWivid/F5-TTS) |
| **faster-whisper** (`faster-whisper`) | Speech to text | Python | MIT (open source) | unknown | Verified (2026-12-22) | [Project](https://github.com/SYSTRAN/faster-whisper) |
| **IndicTrans2** (`indictrans2`) | Translation | Python | MIT (open weight) | unknown | Verified (2026-12-22) | [Project](https://github.com/AI4Bharat/IndicTrans2) |
| **Kokoro** (`kokoro`) | Text to speech | Python | Apache-2.0 (open weight) | unknown | Verified (2026-12-21) | [Project](https://github.com/hexgrad/kokoro) |
| **LiveKit Agents** (`livekit-agents`) | Voice framework | Python, Node | Apache-2.0 (open source) | unknown | Verified (2026-12-21) | [Project](https://github.com/livekit/agents) |
| **Moshi** (`moshi`) | Speech to speech | Python, Rust | MIT + Apache-2.0 (code) / CC-BY-4.0 (weights) (open weight) | unknown | Verified (2026-12-22) | [Project](https://github.com/kyutai-labs/moshi) |
| **NVIDIA NeMo** (`nvidia-nemo`) | Speech toolkit | Python | Apache-2.0 (open source) | unknown | Verified (2026-12-22) | [Project](https://github.com/NVIDIA-NeMo/Speech) |
| **Orpheus TTS** (`orpheus-tts`) | Text to speech | Python | Apache-2.0 (code) / Llama license (weights) (open weight) | unknown | Verified (2026-12-22) | [Project](https://github.com/canopyai/Orpheus-TTS) |
| **Pipecat** (`pipecat`) | Voice framework | Python | BSD-2-Clause (open source) | partial | Verified (2026-12-21) | [Project](https://github.com/pipecat-ai/pipecat) |
| **Piper** (`piper`) | Text to speech | C++, Python | GPL-3.0-or-later (OHF-Voice/piper1-gpl) (open source) | unknown | Verified (2026-12-22) | [Project](https://github.com/rhasspy/piper) |
| **SAM 2** (`sam-2`) | Vision | Python | Apache-2.0 (open weight) | unknown | Verified (2026-12-22) | [Project](https://github.com/facebookresearch/sam2) |
| **Silero VAD** (`silero-vad`) | Voice activity | Python | MIT (open source) | unknown | Verified (2026-12-22) | [Project](https://github.com/snakers4/silero-vad) |
| **Ultravox** (`ultravox`) | Speech LLM | Python | MIT (open weight) | unknown | Verified (2026-12-22) | [Project](https://github.com/fixie-ai/ultravox) |
| **Whisper** (`whisper`) | Speech to text | Python | MIT (open weight) | unknown | Verified (2026-12-21) | [Project](https://github.com/openai/whisper) |
| **whisper.cpp** (`whisper-cpp`) | Speech to text | C++ | MIT (open source) | unknown | Verified (2026-12-22) | [Project](https://github.com/ggml-org/whisper.cpp) |
| **WhisperX** (`whisperx`) | Speech to text | Python | BSD-2-Clause (open source) | unknown | Verified (2026-12-22) | [Project](https://github.com/m-bain/whisperX) |

## Verified Entry Notes & Tradeoffs

### ChatTTS (`chattts`)

- **Summary**: Text to speech component in the voice and multimodal layer; review the upstream repository and documentation for current APIs, runtime prerequisites, and release status.
- **Best for**: Engineers building or evaluating text to speech capabilities within the voice and multimodal layer.
- **Tradeoffs**: Code AGPL-3.0; pretrained weights CC-BY-NC-4.0 (non-commercial).
- **Verified license**: `AGPL-3.0 (code) / CC-BY-NC-4.0 (weights)` ([license source](https://github.com/2noise/ChatTTS/blob/main/LICENSE), checked 2026-12-22)

### ComfyUI (`comfyui`)

- **Summary**: Image and video component in the voice and multimodal layer; review the upstream repository and documentation for current APIs, runtime prerequisites, and release status.
- **Best for**: Engineers building or evaluating image and video capabilities within the voice and multimodal layer.
- **Tradeoffs**: GPL-3.0 (Comfy-Org/ComfyUI).
- **Verified license**: `GPL-3.0` ([license source](https://github.com/Comfy-Org/ComfyUI/blob/master/LICENSE), checked 2026-12-22)

### Coqui TTS (`coqui-tts`)

- **Summary**: Text to speech component in the voice and multimodal layer; review the upstream repository and documentation for current APIs, runtime prerequisites, and release status.
- **Best for**: Engineers building or evaluating text to speech capabilities within the voice and multimodal layer.
- **Tradeoffs**: Original coqui-ai/TTS unmaintained; XTTS non-commercial CPML; community fork idiap/coqui-ai-TTS.
- **Verified license**: `MPL-2.0 (code) / CPML (XTTS weights)` ([license source](https://github.com/coqui-ai/TTS/blob/dev/LICENSE.txt), checked 2026-12-22)

### F5-TTS (`f5-tts`)

- **Summary**: Text to speech component in the voice and multimodal layer; review the upstream repository and documentation for current APIs, runtime prerequisites, and release status.
- **Best for**: Engineers building or evaluating text to speech capabilities within the voice and multimodal layer.
- **Tradeoffs**: Code MIT; pretrained HF weights CC-BY-NC-4.0 (non-commercial).
- **Verified license**: `MIT (code) / CC-BY-NC-4.0 (weights)` ([license source](https://github.com/SWivid/F5-TTS/blob/main/LICENSE), checked 2026-12-22)

### faster-whisper (`faster-whisper`)

- **Summary**: Speech to text component in the voice and multimodal layer; review the upstream repository and documentation for current APIs, runtime prerequisites, and release status.
- **Best for**: Engineers building or evaluating speech to text capabilities within the voice and multimodal layer.
- **Tradeoffs**: MIT inference library.
- **Verified license**: `MIT` ([license source](https://github.com/SYSTRAN/faster-whisper/blob/master/LICENSE), checked 2026-12-22)

### IndicTrans2 (`indictrans2`)

- **Summary**: Translation component in the voice and multimodal layer; review the upstream repository and documentation for current APIs, runtime prerequisites, and release status.
- **Best for**: Engineers building or evaluating translation capabilities within the voice and multimodal layer.
- **Tradeoffs**: MIT code and checkpoints.
- **Verified license**: `MIT` ([license source](https://github.com/AI4Bharat/IndicTrans2/blob/main/LICENSE), checked 2026-12-22)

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

### Moshi (`moshi`)

- **Summary**: Speech to speech component in the voice and multimodal layer; review the upstream repository and documentation for current APIs, runtime prerequisites, and release status.
- **Best for**: Engineers building or evaluating speech to speech capabilities within the voice and multimodal layer.
- **Tradeoffs**: Python/web MIT, Rust Apache-2.0, standard weights CC-BY-4.0.
- **Verified license**: `MIT + Apache-2.0 (code) / CC-BY-4.0 (weights)` ([license source](https://github.com/kyutai-labs/moshi), checked 2026-12-22)

### NVIDIA NeMo (`nvidia-nemo`)

- **Summary**: Speech toolkit component in the voice and multimodal layer; review the upstream repository and documentation for current APIs, runtime prerequisites, and release status.
- **Best for**: Engineers building or evaluating speech toolkit capabilities within the voice and multimodal layer.
- **Tradeoffs**: Apache-2.0 (NVIDIA-NeMo org).
- **Verified license**: `Apache-2.0` ([license source](https://github.com/NVIDIA-NeMo/Speech/blob/main/LICENSE), checked 2026-12-22)

### Orpheus TTS (`orpheus-tts`)

- **Summary**: Text to speech component in the voice and multimodal layer; review the upstream repository and documentation for current APIs, runtime prerequisites, and release status.
- **Best for**: Engineers building or evaluating text to speech capabilities within the voice and multimodal layer.
- **Tradeoffs**: Code Apache-2.0; weights inherit Llama license.
- **Verified license**: `Apache-2.0 (code) / Llama license (weights)` ([license source](https://github.com/canopyai/Orpheus-TTS), checked 2026-12-22)

### Pipecat (`pipecat`)

- **Summary**: Open-source Python framework for building real-time voice and multimodal conversational agents with streaming pipelines and barge-in support.
- **Best for**: Low-latency voice agents combining VAD, speech-to-text, LLM reasoning, and streaming text-to-speech.
- **Tradeoffs**: Real-time audio pipelines require careful WebRTC/transport tuning and regional deployment close to end users.
- **Verified license**: `BSD-2-Clause` ([license source](https://github.com/pipecat-ai/pipecat/blob/main/LICENSE), checked 2026-12-21)
- **Related IDs**: `faster-whisper`, `qdrant`

### Piper (`piper`)

- **Summary**: Text to speech component in the voice and multimodal layer; review the upstream repository and documentation for current APIs, runtime prerequisites, and release status.
- **Best for**: Engineers building or evaluating text to speech capabilities within the voice and multimodal layer.
- **Tradeoffs**: Original rhasspy/piper (MIT) archived Oct 6, 2025; active fork is OHF-Voice/piper1-gpl (GPL-3.0).
- **Verified license**: `GPL-3.0-or-later (OHF-Voice/piper1-gpl)` ([license source](https://github.com/OHF-Voice/piper1-gpl/blob/main/COPYING), checked 2026-12-22)

### SAM 2 (`sam-2`)

- **Summary**: Vision component in the voice and multimodal layer; review the upstream repository and documentation for current APIs, runtime prerequisites, and release status.
- **Best for**: Engineers building or evaluating vision capabilities within the voice and multimodal layer.
- **Tradeoffs**: Apache-2.0 code and weights.
- **Verified license**: `Apache-2.0` ([license source](https://github.com/facebookresearch/sam2/blob/main/LICENSE), checked 2026-12-22)

### Silero VAD (`silero-vad`)

- **Summary**: Voice activity component in the voice and multimodal layer; review the upstream repository and documentation for current APIs, runtime prerequisites, and release status.
- **Best for**: Engineers building or evaluating voice activity capabilities within the voice and multimodal layer.
- **Tradeoffs**: MIT.
- **Verified license**: `MIT` ([license source](https://github.com/snakers4/silero-vad/blob/master/LICENSE), checked 2026-12-22)

### Ultravox (`ultravox`)

- **Summary**: Speech LLM component in the voice and multimodal layer; review the upstream repository and documentation for current APIs, runtime prerequisites, and release status.
- **Best for**: Engineers building or evaluating speech llm capabilities within the voice and multimodal layer.
- **Tradeoffs**: Code MIT; backbone Llama terms apply to derivative weights.
- **Verified license**: `MIT` ([license source](https://github.com/fixie-ai/ultravox/blob/main/LICENSE), checked 2026-12-22)

### Whisper (`whisper`)

- **Summary**: Speech to text component in the voice and multimodal layer; review the upstream repository and documentation for current APIs, runtime prerequisites, and release status.
- **Best for**: Engineers building or evaluating speech to text capabilities within the voice and multimodal layer.
- **Tradeoffs**: Pending independent upstream verification of current maintenance status, exact license boundaries, and deployment requirements.
- **Verified license**: `MIT` ([license source](https://github.com/openai/whisper/blob/main/LICENSE), checked 2026-12-21)

### whisper.cpp (`whisper-cpp`)

- **Summary**: Speech to text component in the voice and multimodal layer; review the upstream repository and documentation for current APIs, runtime prerequisites, and release status.
- **Best for**: Engineers building or evaluating speech to text capabilities within the voice and multimodal layer.
- **Tradeoffs**: MIT (ggml-org).
- **Verified license**: `MIT` ([license source](https://github.com/ggml-org/whisper.cpp/blob/master/LICENSE), checked 2026-12-22)

### WhisperX (`whisperx`)

- **Summary**: Speech to text component in the voice and multimodal layer; review the upstream repository and documentation for current APIs, runtime prerequisites, and release status.
- **Best for**: Engineers building or evaluating speech to text capabilities within the voice and multimodal layer.
- **Tradeoffs**: BSD-2-Clause.
- **Verified license**: `BSD-2-Clause` ([license source](https://github.com/m-bain/whisperX/blob/main/LICENSE), checked 2026-12-22)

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
