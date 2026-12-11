"""Communication avec Ollama via son API HTTP."""
import json
from typing import Dict, Iterator, List

import requests

from config import ENABLE_THINKING, OLLAMA_BASE_URL, REQUEST_TIMEOUT


class OllamaError(Exception):
    """Erreur de communication avec Ollama."""


def list_models() -> List[str]:
    """Retourne la liste des modèles installés localement."""
    try:
        r = requests.get(f"{OLLAMA_BASE_URL}/api/tags", timeout=10)
        r.raise_for_status()
        return [m["name"] for m in r.json().get("models", [])]
    except requests.exceptions.ConnectionError as e:
        raise OllamaError(
            "Impossible de joindre Ollama. Vérifiez qu'il est lancé (ollama serve)."
        ) from e
    except requests.exceptions.RequestException as e:
        raise OllamaError(f"Erreur lors de la récupération des modèles : {e}") from e


def chat_stream(
    model: str, messages: List[Dict[str, str]], temperature: float = 0.7
) -> Iterator[str]:
    """Envoie la conversation au modèle et renvoie la réponse morceau par morceau."""
    payload = {
        "model": model,
        "messages": messages,
        "stream": True,
        "options": {"temperature": temperature},
        "think": ENABLE_THINKING,
    }
    try:
        r = requests.post(
            f"{OLLAMA_BASE_URL}/api/chat",
            json=payload,
            stream=True,
            timeout=REQUEST_TIMEOUT,
        )
        if r.status_code == 400 and "think" in payload:
            # Certains modèles ne gèrent pas l'option "think" : on réessaie sans
            r.close()
            payload.pop("think")
            r = requests.post(
                f"{OLLAMA_BASE_URL}/api/chat",
                json=payload,
                stream=True,
                timeout=REQUEST_TIMEOUT,
            )
        with r:
            if r.status_code == 404:
                raise OllamaError(
                    f"Modèle '{model}' introuvable. Faites : ollama pull {model}"
                )
            r.raise_for_status()
            for line in r.iter_lines():
                if not line:
                    continue
                data = json.loads(line)
                if "error" in data:
                    raise OllamaError(data["error"])
                yield data.get("message", {}).get("content", "")
                if data.get("done"):
                    break
    except requests.exceptions.ConnectionError as e:
        raise OllamaError(
            "Impossible de joindre Ollama. Vérifiez qu'il est lancé (ollama serve)."
        ) from e
    except requests.exceptions.Timeout as e:
        raise OllamaError("Délai dépassé : le modèle met trop de temps à répondre.") from e
    except requests.exceptions.RequestException as e:
        raise OllamaError(f"Erreur de communication avec Ollama : {e}") from e


def chat(model: str, messages: List[Dict[str, str]], temperature: float = 0.7) -> str:
    """Version non progressive : renvoie la réponse complète."""
    return "".join(chat_stream(model, messages, temperature))
