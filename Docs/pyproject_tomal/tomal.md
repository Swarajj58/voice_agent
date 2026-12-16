Think of pyproject.toml as the central configuration file for your Python project.

It can manage:
1. Project metadata.
2. Build system.
3. Package discovery.
4. Dependencies.
5. Development dependencies.
6. Command-line entry points.
7. Configuration for tools such as Ruff, Black and pytest.
We won't configure everything immediately. We'll build it progressively.

There are three important sections to understand first.

A. [build-system]
This section tells Python packaging tools how to build and install your project.

For our project, we'll use setuptools.

Understand these two fields:

requires

Specifies which packages are required to execute the build process.

build-backend

Specifies which backend performs the build operation.

The configuration will eventually look like:

[build-system]
requires = ["setuptools>=68"]
build-backend = "setuptools.build_meta"

B. [project]
This section describes your actual Python project.

Let's understand the fields:
Field	Description
name	Distribution/package name
version	Project version
description	Short project description
requires-python	Minimum supported Python version
dependencies	Runtime dependencies
readme	Project documentation file
authors	Project author information
license	Project license


For example, when we eventually add dependencies, the syntax will look like:

[project]
dependencies = [
    "python-dotenv",
    "requests",
]

These are runtime dependencies. They are automatically considered when someone installs your project.

Don't add every library you might use in the future. Add dependencies when your application actually requires them.

C. [tool.setuptools.packages.find]
This is particularly important for solving your import problem.

Remember your current structure:

voice-to-voice/
│
├── pyproject.toml
│
├── CONFIGS/
│   ├── __init__.py
│   └── config.py
│
└── tests_sctipts/
    ├── __init__.py
    └── test_config.py

Setuptools needs to know where your Python packages are located.

For your current structure, the relevant configuration is:

[tool.setuptools.packages.find]
where = ["."]
include = ["CONFIGS*"]

Let's break it down:
- where = ["."]: Search from the project root.
- include = ["CONFIGS*"]: Include packages whose names start with CONFIGS.

This is package discovery.

Later, when we introduce the proper src/ architecture, we'll change this configuration.

3. Your learning exercise
I want you to build the file yourself.

Open pyproject.toml and create these three sections:

Section 1:

[build-system]

Your task: Add the two fields that specify setuptools as our build backend.


Section 2: 
[project]


Step 1. Understand [project]
It defines information about your voice assistant, such as:
Field	Purpose	Example
name	Project name	voice-to-voice
version	Current version	0.0.1
description	Project description	Voice-to-voice AI assistant
requires-python	Minimum Python version	>=3.10
authors	Project author	Your name
dependencies	Runtime dependencies	python-dotenv, requests
readme	Project documentation	README.md


Step 2. Understand dependencies
For example:
dependencies = [
    "python-dotenv",
    "requests",
]

These are the libraries your application requires to run.

We'll add more as we implement audio processing, speech recognition, LLM integration and TTS.

Don't add future dependencies prematurely.
Step 3. Your exercise
Create the [project] section yourself.

Start with these five fields:
1. name
2. version
3. description
4. requires-python
5. authors
Use the information we've already discussed.

Don't worry about dependencies yet. We'll add them after reviewing the metadata.

One additional concept to remember: [project] describes your application, whereas [build-system] describes how Python should build and install it.


Section 2: 

[tool.setuptools.packages.find]

Next: Package discovery
Now we need to tell setuptools where your Python packages are located.

Add a new section below [project]:
[tool.setuptools.packages.find]

Before adding configuration, understand these two concepts:
- where: The directory where setuptools should search for packages.
- include: Which package names setuptools should include.
For your current folder structure:
voice-to-voice/
├── CONFIGS/
│   ├── __init__.py
│   └── config.py
├── tests_sctipts/
│   ├── __init__.py
│   └── test_config.py
├── README.md
├── .env
└── pyproject.toml

Your task: Add where and include under the new section.

Hint: You want setuptools to discover CONFIGS, but you don't want your test directory installed as an application package.

Write those two settings yourself and share your result. I'll review it before we install the project using pip install -e



# addtional notes:

Let's understand this with your voice assistant project as an example.

1. Difference between build dependencies and application dependencies
Think of these as two different stages.
A. Build dependencies
Build dependencies are the tools required to prepare, package, and install your Python project.

They are needed during the packaging/build process.

For example:

Imagine someone downloads your voice assistant project and wants to install it.

Python needs to understand:
- Where are your Python packages?
- How should they be packaged?
- How should the installation be performed?
setuptools helps perform these operations.

Therefore:

[build-system]
requires = ["setuptools>=68"]

Here, setuptools is a build dependency.

Important: Build dependencies are not necessarily required when your application is running.

B. Application dependencies (runtime dependencies)
These are the libraries your actual application needs to perform its work.

Let's look at your voice assistant.
Library	Purpose
python-dotenv	Read configuration from .env
requests	Communicate with Ollama API
faster-whisper	Speech-to-text
sounddevice	Microphone audio capture
pyttsx3	Text-to-speech


These are application dependencies because your application uses them.

You declare them inside:

[project]
dependencies = [
    "python-dotenv",
    "requests",
]

The key difference
Imagine you install your application.
1. Build dependencies help prepare and install the application.
2. Application dependencies provide the functionality needed when the application runs.
One important detail: build dependencies can be installed temporarily in an isolated build environment, while runtime dependencies are installed into the application's environment.

2. What is a build backend? (Simple explanation)
Let's use a real-world example.

Imagine you're ordering a customized laptop.

You provide:
- Processor requirements.
- RAM requirements.
- Storage requirements.
- Operating system requirements.
But you don't assemble the laptop yourself.

The manufacturer takes your requirements and builds the laptop.

In Python packaging:
Laptop example	Python packaging
Your requirements	pyproject.toml
Manufacturer	Build backend
Manufacturing instructions	Build process
Finished laptop	Installable Python package

Your pyproject.toml tells the packaging system what you want.

The build backend is the software that actually performs the packaging work.

For our project, that software is setuptools.

[build-system]
requires = ["setuptools>=68"]
build-backend = "setuptools.build_meta"

Let's understand the two lines.

First:

requires = ["setuptools>=68"]

Meaning:

"Before building my project, make sure setuptools version 68 or newer is available."

Second:

build-backend = "setuptools.build_meta"

Meaning:

"Use setuptools' build backend to perform the packaging operations."

That's it.

You don't write the packaging engine yourself. Setuptools already provides it.

3. What happens when you execute pip install -e .?
Let's follow the process.

Suppose your project looks like this:

voice-to-voice/
│
├── pyproject.toml
├── .env
│
├── CONFIGS/
│   ├── __init__.py
│   └── config.py
│
└── tests_sctipts/
    ├── __init__.py
    └── test_config.py

You execute:

pip install -e .

Conceptually, the process is:
1. Pip reads pyproject.toml.
2. Pip identifies the build system.
3. Pip ensures the required build dependencies are available.
4. Pip invokes the setuptools backend.
5. Setuptools discovers your configured packages.
6. The project is installed in editable mode.
Editable mode means Python can import your installed project while using the source files in your development directory.

You don't need to reinstall after every Python source-code change.

4. Remember these three concepts
Concept	Simple meaning
Build dependency	Tools needed to prepare/install your project
Application dependency	Libraries needed by your application
Build backend	Software that performs the packaging work

But setuptools is not the only possible build dependency.
1. Examples of other build dependencies
Here are some commonly used tools:
Package	Purpose
setuptools	Package discovery and building
wheel	Creates wheel distributions (.whl)
hatchling	Alternative Python build backend
flit_core	Lightweight Python build backend
poetry-core	Build backend used by Poetry
Cython	Compiles Python-like code into C extensions
meson-python	Builds Python packages using Meson


You don't need all of these. They are alternatives or specialized tools.
2. Why do we need different build dependencies?
Consider two scenarios.

Scenario A: Normal Python project

Your project contains ordinary .py files.

You can use:
[build-system]
requires = ["setuptools>=68"]
build-backend = "setuptools.build_meta"

Scenario B: Project containing Cython extensions

Suppose a Python project contains .pyx files that need compilation.

It may need additional build dependencies, such as:
[build-system]
requires = ["setuptools>=68", "Cython"]
build-backend = "setuptools.build_meta"

Cython is required during the build because it helps compile the extensions.
3. What should we use for your voice assistant?
For now, keep it simple:
[build-system]
requires = ["setuptools>=68"]
build-backend = "setuptools.build_meta"

Your voice assistant currently uses normal Python modules, so we don't need additional build tools just for that.

One important lesson: Don't confuse a library's importance with its dependency category. A library belongs in the build requirements only when the packaging/build process needs it. Otherwise, if your application needs it at runtime, put it in application dependencies.


1. Development installation

pip install -e .

Suppose your project is installed from:

voice-to-voice/
    CONFIGS/
        config.py

If you modify config.py, Python uses the updated source directly. You don't need to reinstall the project after every code change.

2. Production installation
For production, normally use a regular installation:
pip install .

Or build a distributable package and install it:
pip install .

The regular installation doesn't use editable source mapping.
3. Difference
Feature	pip install -e .	pip install .
Purpose	Development	Deployment
Editable source	Yes	No
Reflects source changes	Yes	Requires reinstall/rebuild
Suitable for production	Generally not recommended	Yes


4. My recommendation for your voice assistant
We'll use:

Development:
pip install -e .

Production:
pip install .

Eventually, we'll also learn how to build a wheel (.whl) and deploy that artifact.

Remember: pyproject.toml defines how your project is packaged. It can support both development and production installations.


1. where
where specifies a directory path, not your project name.

Since your pyproject.toml is already inside the project root, use:
where = ["."]

. means the current directory.
2. include
include specifies Python package names that setuptools should discover. It does not specify arbitrary folders or files.

For example:
- CONFIGS* → discovers your CONFIGS package and subpackages.
- src* → discovers packages beginning with src.
- .env → not a Python package, so it doesn't belong here.
- prompts and sounds → only include them if they contain Python packages you intend to install.
3. Case sensitivity
Your actual directory is named CONFIGS, not configs. Use the matching name for consistency.
Your next task
Based on your current project structure, configure:
[tool.setuptools.packages.find]

You need:
- where: search from the project root.
- include: discover only CONFIGS and its subpackages.
Important: Package discovery is different from including non-Python resources such as .env, audio files, or prompt text files. We'll handle those separately if your application needs them installed.

Setuptools should include folders containing Python code that you want to import into your application. It should not include every folder in your project.
1. Which folders should you include?
Folder	Include?	Reason
src/	❌ No	It holds your application code; it isn't the actual application package.
voice_assistant/	✅ Yes	This is your main Python application package.
configs/	✅ Yes, if inside voice_assistant/	Contains configuration Python modules.
prompts/	✅ Yes, if it contains Python modules	Only if you want to import Python code from it.
sounds/	❌ Usually no	Usually stores audio files, not Python packages.
.env	❌ No	Stores environment variables.
tests/	❌ No	Contains testing code, not application code.
2. Understand the recommended structure
Imagine your project looks like this:
voice-to-voice/
│
├── src/
│   └── voice_assistant/
│       ├── __init__.py
│       ├── main.py
│       │
│       ├── configs/
│       │   ├── __init__.py
│       │   └── config.py
│       │
│       ├── prompts/
│       │   └── __init__.py
│       │
│       ├── audio/
│       │   └── __init__.py
│       │
│       ├── stt/
│       │   └── __init__.py
│       │
│       ├── llm/
│       │   └── __init__.py
│       │
│       └── tts/
│           └── __init__.py
│
├── sounds/
│   └── test_audio.wav
│
├── tests/
├── .env
├── README.md
└── pyproject.toml
Here:
- src/ is a container for your application.
- voice_assistant/ is the actual Python package.
- configs/, audio/, stt/, llm/, and tts/ are subpackages.
- sounds/ stores audio files.
- tests/ stores test files.
3. What should setuptools discover?
For this structure, your configuration will eventually look like:
[tool.setuptools.packages.find]
where = ["src"]
include = ["voice_assistant*"]
Notice:
- where = ["src"] tells setuptools to search inside src/.
- include = ["voice_assistant*"] tells it to install voice_assistant and all its subpackages.
You don't need to list configs, audio, stt, llm, or tts separately because they are inside voice_assistant.

My recommendation: Keep this architecture in mind, but don't change your current folders yet. We'll migrate them into this structure once your initial configuration testing is complete.

Yes, the syntax is correct, provided your current project root contains Python packages named configs and prompts.

However, based on your earlier folder structure, your configuration folder is named CONFIGS (uppercase).

So, if that is still its actual name, use:
[tool.setuptools.packages.find]
where = ["."]
include = ["CONFIGS*", "prompts*"]

A few points:
- where = ["."] — search from your project root.
- CONFIGS* — discover the CONFIGS package and its subpackages.
- prompts* — discover the prompts package and its subpackages.
- Both folders should contain __init__.py to be regular Python packages.
One important note: Only include prompts* if you actually have a prompts folder containing Python modules you intend to import.

For your current stage, this is sufficient. You can add more package patterns as your architecture grows.

Yes. You're ready to test an editable installation.
Step 1. Verify your project structure
Make sure you have:
voice-to-voice/
├── CONFIGS/
│   ├── __init__.py
│   └── config.py
├── tests_sctipts/
├── .env
├── README.md
└── pyproject.toml

If you don't currently have a prompts/ folder, remove "prompts*" from include.
Step 2. Activate your virtual environment
In PowerShell:
.\voice_venv\Scripts\Activate.ps1

Step 3. Install your project in editable mode
From your project root:
python -m pip install -e .

What does -e mean?

Editable installation means Python installs your project as a package but continues using the source files in your project directory.

For example, if you modify CONFIGS/config.py, you don't need to reinstall the project after every change.
Step 4. Verify the installation
Run:
python -m pip show voice-to-voice

Then test your import:
python -c "from CONFIGS.config import OLLAMA_MODEL; print(OLLAMA_MODEL)"

Expected output:
qwen2.5:3b

If both commands succeed, your editable installation and package import are working.

One thing: Share the installation output if you encounter an error. We should resolve any packaging issues before moving to the Ollama client.