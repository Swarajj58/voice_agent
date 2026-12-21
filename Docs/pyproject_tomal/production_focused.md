# Python Packaging: Development and Production Deployment

## 1. Development vs Production

Python projects generally use two different installation approaches.

| Feature | Development | Production |
|---|---|---|
| Installation | Editable | Wheel package |
| Command | `pip install -e .` | `pip install dist/package.whl` |
| Source code | Original project directory | Installed package |
| Code changes | Immediately reflected | Rebuild and reinstall |
| Main purpose | Development and debugging | Deployment and execution |
| Recommended | Yes | Yes |

### Development example

```powershell
python -m pip install -e .
```

This connects the installed package to your original project directory.

When you modify a Python file, the changes are available without reinstalling.

### Production example

```powershell
python -m pip install dist/voice_to_voice-0.1.0-py3-none-any.whl
```

This installs a built distribution of your project.

The deployment environment uses the installed package rather than depending on your development directory.

---

# 2. Recommended Project Structure

For our voice-to-voice assistant, we can use a structure like this:

```text
voice-to-voice/
│
├── pyproject.toml
├── README.md
├── .gitignore
│
├── configs/
│   ├── __init__.py
│   └── config.py
│
├── audio_stt/
│   ├── __init__.py
│   ├── audio_capture.py
│   └── transcription.py
│
├── brain/
│   ├── __init__.py
│   ├── ollama_adapter.py
│   └── prompts.py
│
├── tts_voice/
│   └── __init__.py
│
├── pipeline/
│   ├── __init__.py
│   └── assistant.py
│
├── telemetry_ui/
│   └── __init__.py
│
└── tests/
    ├── __init__.py
    └── test_ollama.py
```

This is a suggested structure. We can expand it as the project develops.

---

# 3. Production-Ready pyproject.toml

For our current root-level package structure, we can use setuptools.

Example:

```toml
[build-system]
requires = ["setuptools>=64", "wheel"]
build-backend = "setuptools.build_meta"

[project]
name = "voice-to-voice"
version = "0.1.0"
description = "A local voice-to-voice AI assistant"
requires-python = ">=3.11"

dependencies = [
    "faster-whisper",
    "numpy",
    "requests",
    "python-dotenv"
]

[tool.setuptools.packages.find]
where = ["."]
include = [
    "configs*",
    "audio_stt*",
    "brain*",
    "tts_voice*",
    "pipeline*",
    "telemetry_ui*"
]
exclude = [
    "tests*",
    "tests_sctipts*"
]
```

Important: The dependency list is an example based on our current project. Add every actual runtime dependency that the application needs. Remove packages that are not used.

### Understanding the configuration

**[build-system]**

Defines the tools used to build the package.

**[project]**

Defines project metadata and dependencies.

**dependencies**

Lists the packages that should be installed when someone installs our application.

**[tool.setuptools.packages.find]**

Defines how setuptools discovers our Python packages.

**include**

Defines which package directories should be included in the distribution.

**exclude**

Defines which directories should not be included.

---

# 4. Development Installation Workflow

Whenever we work on the project locally, use this workflow.

### Step 1: Open project directory

```powershell
cd C:\Users\swara\Downloads\voice-to-voice
```

### Step 2: Activate virtual environment

```powershell
.\voice_venv\Scripts\Activate.ps1
```

### Step 3: Upgrade packaging tools

```powershell
python -m pip install --upgrade pip setuptools wheel
```

### Step 4: Install project in editable mode

```powershell
python -m pip install -e .
```

### Step 5: Verify installation

```powershell
python -m pip show voice-to-voice
```

### Step 6: Test package imports

```powershell
python -c "from configs.config import OLLAMA_MODEL; print(OLLAMA_MODEL)"
```

If the model name prints successfully, the import works.

---

# 5. Production Build Workflow

When our application is ready for deployment, we should build a wheel distribution.

A wheel is a pre-built Python distribution that can be installed using pip.

### Step 1: Install the build package

```powershell
python -m pip install --upgrade build
```

### Step 2: Build the project

Run this from the project root:

```powershell
python -m build
```

This creates two directories/files inside `dist/`:

```text
dist/
    voice_to_voice-0.1.0.tar.gz
    voice_to_voice-0.1.0-py3-none-any.whl
```

The two files represent:

- `.whl`: Wheel distribution.
- `.tar.gz`: Source distribution.

For a normal pure-Python application, the wheel is usually the convenient installation format.

### Step 3: Create a clean production environment

```powershell
python -m venv production_venv
```

Activate it:

```powershell
.\production_venv\Scripts\Activate.ps1
```

### Step 4: Install the wheel

```powershell
python -m pip install dist/voice_to_voice-0.1.0-py3-none-any.whl
```

Pip will install the package and its declared dependencies.

### Step 5: Verify installation

```powershell
python -m pip show voice-to-voice
```

### Step 6: Test imports

```powershell
python -c "from configs.config import OLLAMA_MODEL; print(OLLAMA_MODEL)"
```

If successful, the package is installed and importable.

---

# 6. What Happens When We Add a New Folder?

This is an important question.

The answer depends on how package discovery is configured.

### Scenario A: We use explicit package names

For example:

```toml
[tool.setuptools.packages.find]
where = ["."]
include = [
    "configs*",
    "audio_stt*",
    "brain*",
    "pipeline*"
]
```

Now suppose we add a new directory:

```text
voice-to-voice/
    database/
        __init__.py
        database.py
```

We must add the new package to the include list:

```toml
include = [
    "configs*",
    "audio_stt*",
    "brain*",
    "pipeline*",
    "database*"
]
```

Then rerun:

```powershell
python -m pip install -e .
```

This ensures the new package is discovered by the editable installation.

For production, rebuild the wheel:

```powershell
python -m build
```

Then install the new wheel in the deployment environment.

### Scenario B: We use automatic package discovery

Instead of explicitly listing package names, we can configure:

```toml
[tool.setuptools.packages.find]
where = ["."]
```

This tells setuptools to discover eligible packages automatically.

If we add:

```text
database/
    __init__.py
    database.py
```

Setuptools can discover the new package without editing the include list.

However, we still need to consider:

- Whether the new folder is intended to be a Python package.
- Whether it should be excluded from the distribution.
- Whether it has dependencies that must be declared.
- Whether it contains tests or development-only code.

For our project, automatic discovery may be more convenient as the architecture grows.

**Important:** After adding a new package, rerun editable installation to refresh package discovery metadata:

```powershell
python -m pip install -e .
```

For production, rebuild the distribution:

```powershell
python -m build
```

---

# 7. When Do We Need to Reinstall?

| Change | Development: rerun install? | Production: rebuild? |
|---|---|---|
| Modify existing `.py` file | No | Yes |
| Add new `.py` file inside an existing package | Usually no | Yes |
| Add a new package folder | Yes, safest | Yes |
| Change `pyproject.toml` package discovery | Yes | Yes |
| Add a runtime dependency | Yes | Yes |
| Change project version | Not always required for imports | Yes |
| Change configuration values in an existing Python file | No | Yes, for a new deployment build |

Why?

Editable installation points to your source code, but package discovery and installation metadata are established during installation.

Production wheels contain the packaged code at build time. Therefore, changes to source code require a new build.

---

# 8. Production Deployment Considerations

Packaging is only one part of production deployment.

For our voice assistant, we also need to consider the following.

### A. Configuration and environment variables

Do not hardcode sensitive credentials in Python files.

Use environment variables or a `.env` file for local development.

Example:

```python
import os

OLLAMA_BASE_URL = os.getenv(
    "OLLAMA_BASE_URL",
    "http://localhost:11434"
)
```

Do not commit real secrets or API keys to Git.

### B. Logging

Use Python's logging module rather than relying entirely on print statements.

Example:

```python
import logging

logger = logging.getLogger(__name__)

logger.info("Ollama connection successful")
logger.error("Ollama connection failed")
```

### C. Error handling

Handle errors such as:

- Ollama service unavailable.
- Model not downloaded.
- API request timeout.
- Microphone unavailable.
- Invalid audio file.
- STT transcription failure.

### D. Dependencies

Keep runtime dependencies in `pyproject.toml`.

Use a lockfile or another dependency-pinning strategy to make deployments reproducible.

### E. Model availability

Our application depends on external model assets:

- Faster-Whisper model files.
- Ollama.
- Qwen3 4B.

Installing our Python wheel does not automatically install Ollama or download the Qwen3 model.

Those components must be provisioned separately.

### F. Testing

Before deployment, test:

- Audio recording.
- Audio normalization.
- Speech recognition.
- LLM response generation.
- Conversation history.
- Text-to-speech.
- Full pipeline execution.

---

# 9. Commands Quick Reference

## Development

```powershell
cd C:\Users\swara\Downloads\voice-to-voice

.\voice_venv\Scripts\Activate.ps1

python -m pip install --upgrade pip setuptools wheel

python -m pip install -e .

python -m pip show voice-to-voice
```

## Production build

```powershell
python -m pip install --upgrade build

python -m build
```

## Production installation

```powershell
python -m venv production_venv

.\production_venv\Scripts\Activate.ps1

python -m pip install dist/voice_to_voice-0.1.0-py3-none-any.whl

python -m pip show voice-to-voice
```

---

# 10. Final Recommendations

For our current voice-to-voice AI assistant:

1. Use editable installation during development.
2. Use setuptools for package discovery and building.
3. Keep runtime dependencies in `pyproject.toml`.
4. Prefer automatic package discovery if we want to add new modules frequently.
5. Build a wheel when preparing a release.
6. Install that wheel in a clean deployment environment.
7. Provision Ollama and AI model files separately.
8. Test the complete voice pipeline before deployment.

**Remember:**

Development:

```powershell
python -m pip install -e .
```

Production:

```powershell
python -m build
```

Then install the generated wheel:

```powershell
python -m pip install dist/voice_to_voice-0.1.0-py3-none-any.whl
```