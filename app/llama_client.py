import requests
from app.config import OLLAMA_URL, MODEL

def query_llama(prompt):
    response = requests.post(
        f"{OLLAMA_URL}/api/generate",
        json={
            "model": MODEL,
            "prompt": prompt,
            "stream": False
        }
    )
    return response.json().get("response", "")
