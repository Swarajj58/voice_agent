# Python Project Setup — pyproject.toml & Editable Installation

## 1. What is pyproject.toml?

`pyproject.toml` is a configuration file used by Python projects.

It tells Python packaging tools:

- What the project is called.
- Which build system to use.
- Which packages and modules belong to the project.
- Which Python version is supported.
- Which dependencies are required.

### Example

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
│   └── __init__.py
│
├── brain/
│   └── __init__.py
│
├── pipeline/
│   └── __init__.py
│
└── tests_sctipts/
    └── ollama_test_script.py
```

This is an illustrative structure. Only include package directories that actually exist in your project.

---

## 2. Understanding __init__.py

`__init__.py` tells Python that a directory should be treated as a regular Python package.

For example:

```text
configs/
    __init__.py
    config.py
```

We can import variables from `config.py` like this:

```python
from configs.config import OLLAMA_MODEL
```

However, having `__init__.py` alone does not guarantee that Python can find the package.

The project must also be accessible through Python's import path. Editable installation helps solve this.

---

## 3. Understanding Editable Installation

Normally, Python packages can be installed by copying their files into the virtual environment's site-packages directory.

Editable installation works differently.

It connects the installed package to your original project directory.

For example:

```powershell
python -m pip install -e .
```

The `-e` means editable.

### Why do we need it?

Suppose we have:

```text
voice-to-voice/
    configs/
        config.py
    brain/
        llm.py
```

Inside `llm.py`, we can write:

```python
from configs.config import OLLAMA_MODEL
```

We don't need to manually add the project directory to `sys.path` every time.

Also, when we modify our Python files, we don't need to reinstall the project after every change.

---

# 4. Step-by-Step Setup Commands

Run these commands from your project root directory:

```powershell
cd C:\Users\swara\Downloads\voice-to-voice
```

### Step 1: Activate the virtual environment

```powershell
.\voice_venv\Scripts\Activate.ps1
```

**Purpose:** Activates the project's virtual environment.

The terminal should show:

```text
(voice_venv) PS C:\Users\swara\Downloads\voice-to-voice>
```

This ensures that packages are installed into the correct Python environment.

### Step 2: Verify Python interpreter

```powershell
python --version
```

**Purpose:** Checks which Python version is being used.

Example:

```text
Python 3.11.9
```

Check the actual Python executable:

```powershell
python -c "import sys; print(sys.executable)"
```

**Purpose:** Confirms which Python installation is executing your code.

The path should point to your project's `voice_venv`.

### Step 3: Upgrade packaging tools

```powershell
python -m pip install --upgrade pip setuptools wheel
```

**Purpose:** Installs or upgrades the tools required to build and install Python packages.

Definitions:

- `pip`: Installs Python packages.
- `setuptools`: Helps build and package Python projects.
- `wheel`: Provides support for building and installing wheel distributions.

### Step 4: Install wheel separately (if needed)

```powershell
python -m pip install wheel
```

**Purpose:** Installs the wheel package if it is missing.

We used this command to address our earlier packaging error.

### Step 5: Install the project in editable mode

```powershell
python -m pip install -e .
```

**Purpose:** Installs our current project in editable mode.

Important:

- `python -m pip`: Uses pip associated with the active Python interpreter.
- `install`: Installs a package.
- `-e`: Enables editable installation.
- `.`: Refers to the current directory.

Run this command from the directory containing `pyproject.toml`.

---

# 5. Our pyproject.toml Configuration

For our current root-level package structure, a basic setuptools configuration looks like this:

```toml
[build-system]
requires = ["setuptools>=64", "wheel"]
build-backend = "setuptools.build_meta"

[project]
name = "voice-to-voice"
version = "0.1.0"
description = "A local voice-to-voice AI assistant"
requires-python = ">=3.11"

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

**Important:** Adjust the package names to match your actual project directories. This configuration assumes those packages are directly inside the project root, not inside a `src` directory.

### Understanding the important sections

**[build-system]**

Defines the tools required to build the project.

**requires**

```toml
requires = ["setuptools>=64", "wheel"]
```

Specifies the build dependencies.

**build-backend**

```toml
build-backend = "setuptools.build_meta"
```

Tells Python to use setuptools as the build backend.

**[project]**

Contains project metadata.

**name**

```toml
name = "voice-to-voice"
```

Defines the distribution name.

**version**

```toml
version = "0.1.0"
```

Defines the current project version.

**[tool.setuptools.packages.find]**

Tells setuptools where to search for Python packages.

**where**

```toml
where = ["."]
```

Means search from the current project root.

**include**

Specifies which package directories should be discovered.

---

# 6. Error Handling — Which Command Should We Run?

## Error 1: invalid command 'bdist_wheel'

Example:

```text
error: invalid command 'bdist_wheel'
```

**Meaning:** The build process cannot find the wheel-building command. A missing or incorrectly installed wheel/build environment is a common cause.

**Solution:**

```powershell
python -m pip install --upgrade pip setuptools wheel
```

Then retry:

```powershell
python -m pip install -e .
```

---

## Error 2: No module named setuptools

Example:

```text
ModuleNotFoundError: No module named 'setuptools'
```

**Meaning:** Setuptools is missing from the relevant build environment.

**Solution:**

```powershell
python -m pip install setuptools
```

Then:

```powershell
python -m pip install -e .
```

---

## Error 3: No module named wheel

Example:

```text
ModuleNotFoundError: No module named 'wheel'
```

**Meaning:** Wheel is missing.

**Solution:**

```powershell
python -m pip install wheel
```

Then:

```powershell
python -m pip install -e .
```

---

## Error 4: ModuleNotFoundError while importing our own package

Example:

```text
ModuleNotFoundError: No module named 'configs'
```

**Meaning:** Python cannot locate the package.

Possible causes:

1. Editable installation has not completed.
2. Package discovery is incorrectly configured.
3. The package directory is missing.
4. The expected `__init__.py` is missing.
5. The wrong Python interpreter is being used.

**Solution:**

First, reinstall:

```powershell
python -m pip install -e .
```

Then test:

```powershell
python -c "from configs.config import OLLAMA_MODEL; print(OLLAMA_MODEL)"
```

If this still fails, inspect package discovery in `pyproject.toml` and verify the directory structure.

---

## Error 5: pyproject.toml parsing error

Example:

```text
TOMLDecodeError
```

**Meaning:** Python cannot correctly read the TOML configuration.

Common causes:

- Missing quotation marks.
- Incorrect brackets.
- Incorrect indentation or formatting.
- Invalid TOML syntax.

**Solution:**

Check the syntax and ensure that every section follows TOML formatting rules.

Then retry:

```powershell
python -m pip install -e .
```

---

## Error 6: Build backend or build dependencies missing

Example:

```text
BackendUnavailable
```

or:

```text
Failed to build
```

**Meaning:** The configured build backend or its dependencies cannot be loaded.

**Solution:**

```powershell
python -m pip install --upgrade pip setuptools wheel
```

Then retry:

```powershell
python -m pip install -e .
```

If the error continues, inspect the `[build-system]` section of `pyproject.toml` and the complete error message.

---

# 7. Commands We Used During Our Setup

This is the sequence from our troubleshooting process.

### Original installation attempt

```powershell
pip install --no-build-isolation --no-deps -e .\
```

We received:

```text
error: invalid command 'bdist_wheel'
```

### Why did it happen?

The build process could not find the `bdist_wheel` command.

We identified missing wheel/build tooling as the likely issue.

### Commands used to address it

```powershell
python -m pip install wheel
```

```powershell
python -m pip install --upgrade pip setuptools wheel
```

### Recommended installation command

```powershell
python -m pip install -e .
```

We prefer this simpler command instead of the original command with additional flags.

**Note:** The original command used:

- `--no-build-isolation`: Prevents pip from creating an isolated build environment.
- `--no-deps`: Prevents pip from installing project dependencies.
- `-e`: Requests editable installation.

We don't need those extra flags for our normal development setup.

---

# 8. Verify Editable Installation

After installation, run:

### Check installed package information

```powershell
python -m pip show voice-to-voice
```

Look for:

```text
Name: voice-to-voice
Version: 0.1.0
Editable project location: C:\Users\swara\Downloads\voice-to-voice
```

The editable project location confirms that the installed distribution points to our original project directory.

### Test an internal package import

```powershell
python -c "from configs.config import OLLAMA_MODEL; print(OLLAMA_MODEL)"
```

If the model name prints successfully, the import works.

---

# 9. Quick Reference — Commands to Remember

| Situation | Command |
|---|---|
| Activate virtual environment | `.\voice_venv\Scripts\Activate.ps1` |
| Check Python version | `python --version` |
| Check Python executable | `python -c "import sys; print(sys.executable)"` |
| Upgrade pip | `python -m pip install --upgrade pip` |
| Install setuptools | `python -m pip install setuptools` |
| Install wheel | `python -m pip install wheel` |
| Upgrade all packaging tools | `python -m pip install --upgrade pip setuptools wheel` |
| Install project in editable mode | `python -m pip install -e .` |
| Check installed project | `python -m pip show voice-to-voice` |
| Test internal imports | `python -c "from configs.config import OLLAMA_MODEL; print(OLLAMA_MODEL)"` |

---

# 10. Final Understanding

Remember these three things:

1. `__init__.py` helps Python recognize a directory as a package.
2. `pyproject.toml` tells packaging tools how to build and discover our project packages.
3. `pip install -e .` installs our project in editable mode so we can import its packages without manually modifying `sys.path`.

**Our preferred installation command is:**

```powershell
python -m pip install -e .
```

Run it from the project root, with the correct virtual environment activated.