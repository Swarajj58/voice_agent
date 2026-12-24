Phase 2 — Real-Time Streaming & Barge-In Interruption
Goal: Continuously receive microphone audio, detect speech, process it through streaming STT and LLM, generate speech incrementally, and allow the user to interrupt the assistant.
Day 4 — Pipecat Pipeline & Sentence-Level Streaming
Sub-Phase 2.1A — Understand and set up Pipecat
Pending
- [ ] Understand Pipecat's architecture and frame-based processing.
- [ ] Install Pipecat and its required dependencies.
- [ ] Understand Pipeline, FrameProcessor, and Transport.
- [ ] Understand how audio frames move between processors.
- [ ] Create a minimal Pipecat pipeline.
- [ ] Configure microphone input transport.
- [ ] Configure speaker output transport.
- [ ] Verify continuous audio input and output.
Important concept: Pipecat is the orchestration framework. It connects your existing AI components through a streaming pipeline. It does not automatically make every existing component stream-compatible.

Reference: Pipecat pipeline and frame processing.
Sub-Phase 2.1B — Streaming Speech-to-Text
Pending
- [ ] Understand streaming STT versus file-based STT.
- [ ] Integrate a streaming-compatible STT service.
- [ ] Stream microphone audio frames into STT.
- [ ] Receive incremental transcription results.
- [ ] Detect completed user utterances.
- [ ] Pass completed transcriptions into conversation context.
- [ ] Test transcription latency and accuracy.
Important: Your current faster-whisper implementation accepts an audio file. It is not automatically a streaming STT processor. We will need to investigate an appropriate streaming integration or build an adapter.

Reference: Pipecat speech-to-text.
Sub-Phase 2.1C — Streaming LLM Integration
Pending
- [ ] Integrate Ollama with Pipecat.
- [ ] Verify that the selected Ollama model supports token streaming.
- [ ] Receive generated tokens incrementally.
- [ ] Connect conversation history to the Pipecat context aggregator.
- [ ] Preserve your existing spoken-style system prompt.
- [ ] Verify that the assistant can generate a response without waiting for the complete response.
Important: Your current Ollama integration uses stream=False. This must change for token-level streaming.

Reference: Pipecat LLM inference.
Sub-Phase 2.1D — Sentence-Boundary TTS Streaming
Pending
- [ ] Understand sentence aggregation.
- [ ] Buffer incoming LLM tokens.
- [ ] Detect sentence boundaries (., ?, !).
- [ ] Send completed sentences to TTS immediately.
- [ ] Generate audio while the LLM continues generating subsequent sentences.
- [ ] Stream generated audio to speaker output.
- [ ] Evaluate whether Kokoro can meet the required streaming behavior or needs a compatible adapter.
- [ ] Measure Time-to-First-Audio (TTFA).
Important: Your current Kokoro implementation generates and saves WAV files. We need to adapt its output for incremental audio playback.

Pipecat supports sentence-level text aggregation for TTS. See Pipecat TTS documentation.
Day 4 Exit Criteria
- [ ] Microphone audio continuously enters the pipeline.
- [ ] STT produces transcription without requiring a saved WAV file for every turn.
- [ ] LLM generates incremental tokens.
- [ ] TTS starts speaking after the first complete sentence.
- [ ] The assistant speaks while the LLM generates the rest of its response.
- [ ] TTFA is measured and compared against Phase 1.
Day 5 — VAD, Barge-In & Interruption Handling
Sub-Phase 2.2A — Voice Activity Detection
Pending
- [ ] Install and integrate Silero VAD.
- [ ] Understand speech and silence detection.
- [ ] Process microphone audio in frames.
- [ ] Detect when the user starts speaking.
- [ ] Detect when the user stops speaking.
- [ ] Configure silence timeout (initially 500–600 milliseconds).
- [ ] Distinguish background noise from speech.
- [ ] Test VAD with normal speech, silence, and background noise.
Sub-Phase 2.2B — Barge-In Interruption
Pending
- [ ] Detect user speech while the assistant is speaking.
- [ ] Trigger an interruption event.
- [ ] Stop current TTS generation.
- [ ] Stop ongoing audio playback.
- [ ] Cancel or invalidate the current LLM generation where supported.
- [ ] Prevent previously generated audio from continuing to play.
- [ ] Capture the user's new utterance.
- [ ] Generate a new response using the updated conversation context.
Sub-Phase 2.2C — Conversation Context Synchronization
Pending
- [ ] Track what the assistant has actually spoken.
- [ ] Handle partially spoken responses.
- [ ] Avoid adding unspoken response text to conversation history.
- [ ] Preserve the user's interrupted input.
- [ ] Ensure conversation history remains synchronized after interruption.
- [ ] Test multiple consecutive interruptions.
Day 5 Exit Criteria
- [ ] User can speak while the assistant is speaking.
- [ ] Assistant stops playback when interrupted.
- [ ] New user speech is captured and transcribed.
- [ ] Assistant responds to the new input.
- [ ] Conversation history remains correct.
- [ ] Repeated interruptions work reliably.
Additional work to track during Phase 2
These are important engineering tasks, but they should not distract us from getting the first real-time pipeline working.
Performance and reliability
- [ ] Measure STT latency.
- [ ] Measure LLM time-to-first-token.
- [ ] Measure TTS time-to-first-audio.
- [ ] Measure end-to-end response latency.
- [ ] Monitor CPU and RAM usage.
- [ ] Handle microphone disconnections.
- [ ] Handle model and transport failures.
- [ ] Test long-running conversations.
Architecture
- [ ] Keep STT, LLM, and TTS adapters separate.
- [ ] Avoid duplicating Phase 1 business logic.
- [ ] Separate streaming orchestration from model implementations.
- [ ] Keep configuration centralized.
- [ ] Keep the existing turn-based pipeline available for comparison and fallback.
Phase 2 completion tracker
Component	Status
Pipecat setup	Pending
Continuous microphone input	Pending
Streaming STT	Pending
Streaming Ollama LLM	Pending
Sentence-level TTS	Pending
Continuous speaker playback	Pending
Silero VAD	Pending
Barge-in detection	Pending
TTS interruption	Pending
LLM cancellation	Pending
Conversation synchronization	Pending
TTFA benchmarking	Pending
Recommended implementation architecture
This is the target architecture we will gradually build:
Microphone — Continuous Audio Input

Silero VAD — Speech Detection

Pipecat — Frame-Based Orchestration

Coordinates audio, text, context and interruption events

Streaming STT

Audio → Transcription

Conversation Context + Ollama

Incremental LLM token generation

Sentence Buffer + TTS

Generate audio as sentences become available

Speaker — Incremental Audio Playback

Interruption path

User starts speaking → VAD detects speech → Pipecat interruption event → cancel current speech generation and playback → process new input.

One important recommendation before we start: Don't immediately replace faster-whisper and Kokoro. First check which Pipecat integrations support your local models and whether they can provide the streaming behavior we need. We should preserve your local-first architecture rather than accidentally introducing cloud dependencies.

The first task should be Sub-Phase 2.1A: understand Pipecat frames, transports, and pipeline execution, before writing the complete streaming pipeline.