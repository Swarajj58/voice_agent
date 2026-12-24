# Pipecat Beginner Guide

**Simple explanations + installation + verification so you can start building voice AI bots.**

Pipecat is an open-source Python framework for building real-time voice and multimodal AI agents.  
It lets you connect speech-to-text, large language models (LLMs), and text-to-speech services into a smooth, low-latency conversation pipeline.

Official docs:
- [Introduction](https://docs.pipecat.ai/pipecat/get-started/introduction)
- [Quickstart](https://docs.pipecat.ai/pipecat/get-started/quickstart)
- [Transports](https://docs.pipecat.ai/pipecat/learn/transports)

---

## 1. Four Important Concepts

| Concept     | Meaning (simple language) |
|-------------|---------------------------|
| **Pipeline** | The complete processing workflow. Think of it as an assembly line that moves data from one step to the next. |
| **Frame**    | A unit of audio, text, or control information. Frames are like packages that travel along the pipeline. |
| **Processor**| A component that processes frames and then forwards them. Each processor has one job (e.g. convert speech → text). |
| **Transport**| Connects the pipeline to the outside world (microphone, speaker, browser, phone, etc.). |

### How they work together (example)

1. Your **microphone transport** captures your voice and creates **audio frames**.
2. Those frames travel through **processors** (speech-to-text → LLM → text-to-speech).
3. The final **output transport** plays the generated audio back to you through the speaker or browser.

In short:  
**Transport** → **Frames** flow through **Processors** inside a **Pipeline** → **Transport** again.

---

## 2. Installation

### Requirements
- Python **3.11 – 3.14**
- Recommended package manager: **uv** (fast and modern)

### Install uv (if you don’t have it)

```bash
# macOS / Linux
curl -LsSf https://astral.sh/uv/install.sh | sh

# Windows (PowerShell)
powershell -ExecutionPolicy ByPass -c "irm https://astral.sh/uv/install.ps1 | iex"
```

### Install Pipecat CLI (recommended way)

```bash
uv tool install "pipecat-ai[cli]"
```

Verify the CLI is installed:

```bash
pipecat --version
```

### Install Pipecat in a project

```bash
# Create a new folder
mkdir my-pipecat-bot
cd my-pipecat-bot

# Create virtual environment + install core package with common extras
uv init
uv add "pipecat-ai[daily,deepgram,openai,cartesia,silero,local]"
```

> The `local` extra is needed for the local microphone/speaker transport.

On **macOS** you also need PortAudio:

```bash
brew install portaudio
```

---

## 3. Quickstart (easiest way to run your first bot)

```bash
# Install CLI (if not already done)
uv tool install "pipecat-ai[cli]"

# Create the official quickstart project
pipecat init quickstart
cd pipecat-quickstart

# Copy environment file and add your API keys
cp .env.example .env
# Edit .env and put:
# DEEPGRAM_API_KEY=...
# OPENAI_API_KEY=...
# CARTESIA_API_KEY=...

# Install dependencies
uv sync

# Run the bot
uv run bot.py
```

You will see something like:

```
🚀 WebRTC server starting at http://localhost:7860/client
```

Open that URL in your browser → click **Connect** → talk to the bot.

---

## 4. Local Audio Transport (microphone + speaker on your computer)

Local audio transport uses your computer’s microphone and speakers directly (via PyAudio).  
This is perfect for testing without a browser.

### Basic example

```python
import asyncio
import os
from dotenv import load_dotenv
from loguru import logger

from pipecat.pipeline.pipeline import Pipeline
from pipecat.pipeline.worker import PipelineWorker
from pipecat.services.cartesia.tts import CartesiaTTSService
from pipecat.transports.local.audio import LocalAudioTransport, LocalAudioTransportParams
from pipecat.workers.runner import WorkerRunner
from pipecat.frames.frames import TTSSpeakFrame, EndFrame

load_dotenv()

async def main():
    # 1. Create local transport (microphone + speaker)
    transport = LocalAudioTransport(
        LocalAudioTransportParams(
            audio_in_enabled=True,   # listen to microphone
            audio_out_enabled=True,  # play through speakers
        )
    )

    # 2. Create a simple TTS service (you need CARTESIA_API_KEY in .env)
    tts = CartesiaTTSService(
        api_key=os.getenv("CARTESIA_API_KEY"),
        settings=CartesiaTTSService.Settings(
            voice="86e30c1d-714b-4074-a1f2-1cb6b552fb49",  # default voice
        ),
    )

    # 3. Build a tiny pipeline: TTS → speakers
    pipeline = Pipeline([
        tts,
        transport.output(),
    ])

    # 4. Create worker and runner
    worker = PipelineWorker(pipeline)
    runner = WorkerRunner()

    await runner.add_workers(worker)

    # Make the bot say something
    await worker.queue_frames([
        TTSSpeakFrame("Hello! This is your local Pipecat bot speaking."),
        EndFrame(),
    ])

    await runner.run()

if __name__ == "__main__":
    asyncio.run(main())
```

Run it:

```bash
uv run your_script.py
```

You should hear the voice through your speakers.

---

## 5. Verification Checklist

After installation, check these points:

| Check | Command / Action | Expected Result |
|-------|------------------|-----------------|
| Python version | `python --version` | 3.11 – 3.14 |
| uv installed | `uv --version` | Shows version |
| Pipecat CLI | `pipecat --version` | Shows version |
| Package installed | `uv run python -c "import pipecat; print(pipecat.__version__)"` | Prints version |
| Local audio works | Run the local audio example above | You hear speech |
| Quickstart works | `uv run bot.py` then open browser | You can talk to the bot |

### Common problems

- **“No module named pyaudio”** → Install the local extra:  
  `uv add "pipecat-ai[local]"`
- **macOS PortAudio error** → `brew install portaudio`
- **API key errors** → Make sure `.env` has the correct keys and you ran `load_dotenv()`

---

## 6. Typical Full Pipeline (for reference)

```python
pipeline = Pipeline([
    transport.input(),          # Receive audio from mic / browser
    stt,                        # Speech → Text
    user_aggregator,            # Add user text to conversation history
    llm,                        # Generate reply
    tts,                        # Text → Speech
    transport.output(),         # Play audio
    assistant_aggregator,       # Save bot reply to history
])
```

Frames travel from left to right.  
Each processor does its job and pushes the frame (or a new one) to the next processor.

---

## Next Steps

1. Finish the [official Quickstart](https://docs.pipecat.ai/pipecat/get-started/quickstart).
2. Read the [Pipeline & Frames](https://docs.pipecat.ai/pipecat/learn/pipeline) page.
3. Explore different Transports (Daily, WebRTC, Twilio, Local Audio…).
4. Swap STT / LLM / TTS providers — Pipecat makes this easy.

Happy building!  
You now understand the core ideas and have a working installation path.
```
