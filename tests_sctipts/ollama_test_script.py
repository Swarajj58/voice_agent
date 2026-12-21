import requests
import json
from configs.config import OLLAMA_BASE_URL, OLLAMA_MODEL, OLLAMA_TIMEOUT
import time
OLLAMA_ENDPOINT = "/api/chat"
OLLAMA_URL = OLLAMA_BASE_URL+OLLAMA_ENDPOINT




def intialize_ollama():
    """
    Create and load the ollama clinet with congifs

    """
    pass

def generate_ollama_response(messages: list):
    """

    Send conversation messages to Ollama and return
    the assistant's reply and processing time.
   
    """
    start_time = time.perf_counter()
    payload = {
        "model": OLLAMA_MODEL,
        "messages": messages,
        "stream": False

        }
    response = requests.post(

    OLLAMA_URL,
    json=payload,
    timeout=int(OLLAMA_TIMEOUT)

    )   

    response.raise_for_status() 
    result = response.json()
    reply = result["message"]["content"]

    end_time = time.perf_counter()

    processing_time_ms = (end_time - start_time)
    return {
    "reply": reply,
    "processing_time_ms": round(processing_time_ms, 2)
}


messages = [
    {"role": "user", "content": "Explain Python in two sentences."}
]

result = generate_ollama_response(messages)
print(result)