import requests
import json
from configs.config import OLLAMA_BASE_URL, OLLAMA_MODEL, OLLAMA_TIMEOUT

OLLAMA_ENDPOINT = "/api/generate"
OLLAMA_URL = OLLAMA_BASE_URL+OLLAMA_ENDPOINT

print(OLLAMA_URL)