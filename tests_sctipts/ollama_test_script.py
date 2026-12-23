import requests
import json
from configs.config import OLLAMA_BASE_URL, OLLAMA_MODEL, OLLAMA_TIMEOUT
import time


from prompts.prompt_config import load_prompt
from configs.config import (PROMPT_PROVIDER,
            PROMPT_NAME,
            PROMPT_VERSION)



OLLAMA_ENDPOINT = "/api/chat"
OLLAMA_URL = OLLAMA_BASE_URL+OLLAMA_ENDPOINT




def intialize_ollama():
    """
    Create and load the ollama clinet with congifs

    """
    pass

def generate_ollama_response(messages: list):
    start_time = time.perf_counter()

    payload = {
        "model": OLLAMA_MODEL,               # e.g. "qwen2.5:1.5b" or "qwen2.5:3b"
        "messages": messages,
        "stream": False,
        "options": {
            "num_ctx": 2048,                 # Keep context small
            "num_predict": 150,              # Limit max tokens (important for voice)
            "temperature": 0.6,
            "top_p": 0.9,
            "num_thread": 8,                 # Use more CPU cores
            "repeat_penalty": 1.1
        }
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

    return {
        "reply": reply,
        "processing_time_ms": round((end_time - start_time) * 1000, 2)
    }

# messages = [
#     {"role": "system", "content": load_prompt(PROMPT_PROVIDER,PROMPT_NAME,PROMPT_VERSION)}
# ]

# messages = [
#     {"role": "user", "content": load_prompt(PROMPT_PROVIDER,PROMPT_NAME,PROMPT_VERSION)}
# ]


# prompt = load_prompt(PROMPT_PROVIDER,PROMPT_NAME,PROMPT_VERSION)

# # final_prompt=prompt.format(user="Swaraj",question="can you explain java")
# system_prompt = prompt.format(user="Swaraj", question="")


# messages = [
#     {
#         "role": "user",
#         "content": final_prompt
#     }
# ]


# result = generate_ollama_response(messages)
# print(result)



# from test_conversation import Conversation

# # Initialize conversation with your loaded system prompt.
# conversation = Conversation(system_prompt)

# while True:
#     user_input = input("You: ")

#     if user_input.lower() == "exit":
#         break

#     conversation.add_user_message(user_input)

#     result = generate_ollama_response(
#         conversation.get_history()
#     )

#     assistant_reply = result["reply"]

#     conversation.add_assistant_response(assistant_reply)

#     print("Assistant:", assistant_reply)