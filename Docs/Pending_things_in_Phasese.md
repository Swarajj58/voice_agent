
# VoxOps Voice Agent — Project Progress Tracker

## Phase 0: Repository, Environment & Configuration Setup

**Status: Mostly Complete**

### Sub-Phase 0.1 — Repository & Folder Structure

- [x] Create Git repository.
- [x] Create project README.
- [x] Create architecture documentation.
- [x] Create `.gitignore`.
- [x] Create initial project structure.
- [ ] Organize all implementation code into the final modular structure:
  - [ ] `config/`
  - [ ] `audio_stt/`
  - [ ] `brain/`
  - [ ] `tts_voice/`
  - [ ] `pipeline/`
  - [ ] `telemetry_ui/`
- [ ] Move tested scripts from the `test/` area into their respective production modules.
- [ ] Review and improve the final folder structure.

**Note:** Current implementation and testing are primarily inside test scripts. Final modular organization is intentionally postponed.

### Sub-Phase 0.2 — System & Local Runtime Installation

- [x] Install Python 3.11.
- [x] Create an isolated Python virtual environment.
- [x] Install FFmpeg on Windows.
- [x] Verify FFmpeg from the terminal.
- [x] Verify microphone recording.
- [x] Capture microphone audio.
- [x] Normalize audio to 16 kHz, mono WAV using FFmpeg.
- [x] Install Ollama.
- [x] Download and run a local Ollama model.
- [x] Install and configure CPU-based PyTorch for Kokoro.
- [x] Install eSpeak NG for Kokoro phonemization.
- [ ] Finalize and document the selected local model configurations.

### Sub-Phase 0.3 — Centralized Configuration & Provider Setup

- [x] Create `.env` file.
- [x] Create configuration files.
- [x] Configure prompt provider, prompt name, and prompt version.
- [x] Implement versioned YAML prompt loading.
- [x] Configure local Ollama integration.
- [ ] Create Groq developer account and configure API key.
- [ ] Create Google AI Studio account and configure API key.
- [ ] Add cloud provider settings to the central configuration.
- [ ] Implement provider selection (`cloud_primary` / `local_offline`).
- [ ] Configure centralized settings for STT, LLM, TTS, VAD, and conversation history.
- [ ] Add configuration validation and sensible defaults.

---

## Phase 1: Turn-Based Voice-to-Text & Voice-to-Voice Prototype

**Status: Core local Python prototype complete; cloud integrations and browser UI pending.**

### Day 1 — Microphone Capture & Speech-to-Text

#### Sub-Phase 1.1A — Audio Capture & Normalization

<badge color="success">Complete</badge>

- [x] Implement microphone audio recording using FFmpeg.
- [x] Support audio file input.
- [x] Convert audio to 16 kHz mono WAV.
- [x] Validate audio file existence and non-empty content.
- [x] Calculate audio RMS.
- [x] Detect empty and near-silent recordings using an RMS threshold.
- [x] Test silence and normal speech recordings.
- [x] Save recorded and converted audio files in separate directories.

#### Sub-Phase 1.1B — Speech-to-Text Adapter

<badge color="warning">Partially complete</badge>

- [x] Install `faster-whisper`.
- [x] Configure local CPU inference.
- [x] Load the Whisper model.
- [x] Implement audio transcription from a file path.
- [x] Return transcribed text and processing time.
- [x] Test local speech recognition.
- [x] Complete accuracy testing with five different test sentences.
- [x] Test technical terms and natural speaking accents systematically.
- [ ] Improve transcription reliability where necessary.
- [ ] Integrate Groq Whisper cloud STT.
- [ ] Create a unified local/cloud STT adapter interface.
- [ ] Test switching between local and cloud STT.

**Day 1 Exit Criteria:**
- [x] Verify five test sentences with local Whisper.
- [ ] Verify the same five sentences with Groq Whisper.
- [ ] Compare transcription accuracy and processing time.

*Cloud STT is intentionally postponed. Local STT is the current priority.*

### Day 2 — Spoken-Style LLM Brain & Local Fallback

#### Sub-Phase 1.2A — LLM Integration

<badge color="warning">Partially complete</badge>

- [x] Install Ollama.
- [x] Download and configure a local LLM.
- [x] Implement Ollama `/api/chat` integration.
- [x] Send conversation messages to the local model.
- [x] Receive and extract assistant responses.
- [x] Measure LLM response time.
- [x] Implement a conversation history manager.
- [x] Preserve system instructions and recent conversation messages.
- [ ] Complete and verify conversation history trimming at the configured turn limit.
- [ ] Integrate a cloud LLM API.
- [ ] Create a unified local/cloud LLM adapter interface.
- [ ] Implement automatic or configurable provider fallback.
- [ ] Compare local and cloud response quality and latency.

#### Sub-Phase 1.2B — Spoken Prompt Engineering

<badge color="success">Core implementation complete</badge>

- [x] Create a spoken-style system prompt.
- [x] Enforce concise, conversational responses.
- [x] Encourage natural phrasing suitable for speech.
- [x] Avoid Markdown, bullet points, and tables in spoken responses.
- [x] Configure instructions for spelling out units and abbreviations.
- [x] Add instructions for handling ambiguity and uncertainty.
- [x] Store prompts in versioned YAML files.
- [x] Load prompts through the configuration system.
- [ ] Evaluate prompt quality across a wider range of real voice conversations.
- [ ] Refine the prompt based on actual TTS output.

#### Day 2 Exit Criteria

- [x] Send user text to the local LLM.
- [x] Generate conversational responses.
- [x] Maintain conversation context.
- [ ] Validate spoken response quality across a wider test set.
- [ ] Test cloud LLM responses once cloud integration is implemented.

### Day 3 — End-to-End Voice-to-Voice Prototype

#### Sub-Phase 1.3A — Local Fast TTS

<badge color="success">Complete</badge>

- [x] Install Kokoro-82M.
- [x] Configure Kokoro for CPU inference.
- [x] Install and configure eSpeak NG.
- [x] Initialize the Kokoro pipeline.
- [x] Generate speech from text.
- [x] Convert generated audio into a NumPy array.
- [x] Save generated speech as WAV files.
- [x] Support combining generated audio chunks.
- [x] Test generated WAV playback.
- [x] Verify Kokoro works offline after model files are downloaded.
- [ ] Explore custom voice cloning using a separate voice-cloning solution.

*Custom voice cloning is a future enhancement, not a blocker for standard TTS.*

#### Sub-Phase 1.3B — End-to-End Pipeline & Basic UI

**Python pipeline: <badge color="success">Core complete</badge>**

- [x] Connect microphone recording to audio normalization.
- [x] Connect audio validation and silence detection.
- [x] Connect normalized audio to local Whisper STT.
- [x] Pass transcription to the local Ollama LLM.
- [x] Maintain conversation history across turns.
- [x] Pass the LLM response to Kokoro TTS.
- [x] Generate and save assistant response WAV files.
- [x] Implement a turn-based Python orchestration loop.
- [x] Load models once and reuse them across turns.
- [x] Generate uniquely named input and response audio files.

**Browser UI: <badge color="warning">Deferred</badge>**

- [ ] Build a minimal browser interface.
- [ ] Add a record button.
- [ ] Display the user's transcribed text.
- [ ] Display the AI's text response.
- [ ] Add an audio player for generated speech.
- [ ] Implement automatic audio playback.
- [ ] Connect the browser UI to the existing Python pipeline.

*Decision: Browser UI development is intentionally postponed until a later phase. The current Python pipeline will remain the foundation.*

#### Day 3 Exit Criteria

- [x] Capture a voice input.
- [x] Convert speech to text.
- [x] Generate an LLM response.
- [x] Convert the response to speech.
- [x] Save and play the generated audio.
- [ ] Complete the browser-based record-to-response experience.

---

## Pending Work — Future Development Backlog

These items are not part of the completed local turn-based prototype. They should be tracked as future development.

### Cloud Provider Integration

- [ ] Groq Whisper cloud STT.
- [ ] Cloud LLM API integration.
- [ ] Unified local/cloud STT adapter.
- [ ] Unified local/cloud LLM adapter.
- [ ] Provider switching and fallback logic.
- [ ] Cloud versus local latency and accuracy benchmarks.

### Real-Time Voice Processing

- [ ] Integrate Silero VAD.
- [ ] Implement continuous microphone capture.
- [ ] Implement audio chunk processing.
- [ ] Detect speech start and speech end.
- [ ] Implement configurable silence timeout.
- [ ] Connect VAD with the STT pipeline.
- [ ] Reduce end-to-end response latency.
- [ ] Implement real-time streaming orchestration.
- [ ] Implement interruption handling (barge-in).
- [ ] Stop TTS playback when the user interrupts.

### TTS & Audio Playback Enhancements

- [ ] Implement a dedicated audio playback module.
- [ ] Explore custom voice cloning.
- [ ] Evaluate additional TTS voices.
- [ ] Optimize speech generation and playback latency.

### Telemetry, Database & UI

- [ ] Create SQLite database.
- [ ] Design database tables for conversations and performance metrics.
- [ ] Log STT processing time.
- [ ] Log LLM processing time.
- [ ] Log TTS generation time.
- [ ] Track end-to-end response latency.
- [ ] Build a telemetry dashboard.
- [ ] Build the browser-based voice interface.

### Production Readiness

- [ ] Refactor test scripts into modular production code.
- [ ] Add structured logging and error handling.
- [ ] Add unit and integration tests.
- [ ] Add dependency version pinning and a reproducible setup.
- [ ] Validate memory and CPU usage when STT and TTS models are loaded together.
- [ ] Add graceful recovery for model and audio failures.
- [ ] Document installation, configuration, and usage.
- [ ] Perform end-to-end testing across different environments.

---

## Current Project Status Summary

| Component | Current status |
|---|---|
| Git repository, README, docs | Complete |
| Initial project structure | Complete; final refactoring pending |
| Python environment | Complete |
| FFmpeg and audio capture | Complete |
| Local Whisper STT | Implemented; broader accuracy testing pending |
| Groq Whisper STT | Pending |
| Local Ollama LLM | Implemented |
| Cloud LLM | Pending |
| Conversation history | Implemented; limit verification pending |
| Spoken-style prompt | Core implementation complete |
| Kokoro local TTS | Complete |
| Python STT → LLM → TTS pipeline | Core complete |
| Browser UI | Deferred |
| Silero VAD and streaming | Pending |
| Interruption handling | Pending |
| SQLite telemetry | Pending |
| Custom voice cloning | Future enhancement |
| Production refactoring and testing | Pending |

**Overall milestone:** The local, turn-based Python voice-to-voice prototype is implemented. Cloud integrations, browser UI, real-time streaming, telemetry, and production refactoring remain outstanding.

**Development rule:** Keep testing components independently in the test area for now. Move them into the final modular project structure when the implementation is stable.