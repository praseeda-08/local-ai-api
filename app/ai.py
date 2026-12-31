import requests

OLLAMA_URL = "http://127.0.0.1:11434/api/generate"
MODEL_NAME = "llama3.2:1b"


def ask_ai(question: str):
    payload = {
        "model": MODEL_NAME,
        "prompt": question,
        "stream": False
    }

    try:
        response = requests.post(
            OLLAMA_URL,
            json=payload,
            timeout=120
        )

        response.raise_for_status()

        result = response.json()
        return result["response"]

    except requests.RequestException as e:
        raise RuntimeError(f"Ollama connection failed: {e}")

