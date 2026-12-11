"""Petit test en ligne de commande (Partie 2) : conversation avec historique."""
from config import DEFAULT_MODEL, DEFAULT_SYSTEM_PROMPT
from llm import OllamaError, chat_stream
from utils.history import add_message, new_history

history = new_history(DEFAULT_SYSTEM_PROMPT)
print(f"Modèle : {DEFAULT_MODEL} — tapez 'quit' pour quitter, 'reset' pour recommencer.")
while True:
    q = input("\nVous : ").strip()
    if q.lower() == "quit":
        break
    if q.lower() == "reset":
        history = new_history(DEFAULT_SYSTEM_PROMPT)
        print("Conversation réinitialisée.")
        continue
    if not q:
        continue
    add_message(history, "user", q)
    print("Assistant : ", end="", flush=True)
    try:
        rep = ""
        for chunk in chat_stream(DEFAULT_MODEL, history):
            print(chunk, end="", flush=True)
            rep += chunk
        add_message(history, "assistant", rep)
        print()
    except OllamaError as e:
        print(f"\n[Erreur] {e}")
        history.pop()
