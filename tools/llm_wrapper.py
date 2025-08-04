import requests
from config import BASE_CONFIG

def query_llm(prompt: str):
    payload = {
        "model": BASE_CONFIG["llm_model"],
        "prompt": prompt,
        "stream": False
    }
    response = requests.post(BASE_CONFIG["llm_url"], json=payload)
    return response.json()
