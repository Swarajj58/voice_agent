import os
import requests
from pathlib import Path
from dotenv import load_dotenv


"""
# understand this carefully:

__file__ identifies the current Python file.
resolve() gets its absolute path.
parents[1] gets the project root.
/ ".env" locates the environment file.


"""

ENV_PATH = Path(__file__).resolve().parents[1]/".env"
load_dotenv(dotenv_path = ENV_PATH)

# OLLAMA settings

OLLAMA_BASE_URL=os.getenv("OLLAMA_BASE_URL")
OLLAMA_MODEL=os.getenv("OLLAMA_MODEL")
OLLAMA_TIMEOUT=os.getenv("OLLAMA_TIMEOUT")


# Prompt loading configs
PROMPT_PROVIDER = os.getenv("PROMPT_PROVIDER")
PROMPT_NAME = os.getenv("PROMPT_NAME")
PROMPT_VERSION = os.getenv("PROMPT_VERSION")
