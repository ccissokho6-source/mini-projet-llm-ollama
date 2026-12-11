"""Gestion de l'historique des conversations."""
from datetime import datetime
from typing import Dict, List


def new_history(system_prompt: str) -> List[Dict[str, str]]:
    """Crée un historique contenant uniquement le prompt système."""
    return [{"role": "system", "content": system_prompt}]


def add_message(history: List[Dict[str, str]], role: str, content: str) -> None:
    history.append({"role": role, "content": content})


def visible_messages(history: List[Dict[str, str]]) -> List[Dict[str, str]]:
    """Messages à afficher (sans le prompt système)."""
    return [m for m in history if m["role"] != "system"]


def export_txt(history: List[Dict[str, str]]) -> str:
    """Exporte la conversation au format texte."""
    lines = [f"Conversation exportée le {datetime.now():%d/%m/%Y %H:%M}", "=" * 50]
    for m in visible_messages(history):
        who = "Utilisateur" if m["role"] == "user" else "Assistant"
        lines.append(f"\n[{who}]\n{m['content']}")
    return "\n".join(lines)
