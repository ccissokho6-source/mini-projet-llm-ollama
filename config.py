"""Configuration centrale de l'application."""

OLLAMA_BASE_URL = "http://localhost:11434"
DEFAULT_MODEL = "qwen3.5:2b"
REQUEST_TIMEOUT = 120  # secondes

DEFAULT_SYSTEM_PROMPT = (
    "Tu es un assistant conversationnel intelligent, clair et poli. "
    "Tu réponds en français sauf si l'utilisateur utilise une autre langue. "
    "Tes réponses sont précises et structurées."
)

DEFAULT_TEMPERATURE = 0.7

# Désactive le mode "réflexion" des modèles Qwen3 pour des réponses plus rapides
ENABLE_THINKING = False
