# 🤖 Assistant conversationnel intelligent (LLM local avec Ollama)

Mini-projet Python : un assistant conversationnel qui utilise un **Large Language Model exécuté localement** grâce à [Ollama](https://ollama.com), avec une interface **Streamlit**.

## Fonctionnalités

- Envoi de questions et réponses du modèle **affichées en streaming** (progressivement)
- Conversation à plusieurs tours avec **historique conservé**
- **Choix du modèle** parmi ceux installés dans Ollama
- **Prompt système** modifiable (comportement de l'assistant)
- **Nouvelle conversation** (réinitialisation)
- Gestion des erreurs (Ollama éteint, modèle introuvable, timeout)
- Bonus : réglage de la **température**, **export TXT**, **statistiques** d'utilisation

## Structure du projet

```
mini-projet-llm-ollama/
├── app.py            # Interface Streamlit
├── llm.py            # Communication avec l'API HTTP d'Ollama
├── config.py         # Paramètres (URL, modèle par défaut, prompt système)
├── cli_test.py       # Version terminal (test de la Partie 2)
├── requirements.txt
├── utils/
│   └── history.py    # Gestion de l'historique et export
└── screenshots/      # Captures d'écran
```

## Installation

### 1. Installer Ollama
Télécharger depuis https://ollama.com/download puis vérifier :
```bash
ollama --version
```

### 2. Télécharger un modèle
```bash
ollama pull qwen3.5:2b
```
Test dans le terminal : `ollama run qwen3.5:2b`

### 3. Installer les dépendances Python
```bash
git clone https://github.com/<votre-nom>/mini-projet-llm-ollama.git
cd mini-projet-llm-ollama
python -m venv .venv
# Windows : .venv\Scripts\activate    |   Linux/Mac : source .venv/bin/activate
pip install -r requirements.txt
```

## Exécution

Ollama doit tourner (il démarre automatiquement après installation, sinon `ollama serve`).

```bash
streamlit run app.py
```
Ouvrir ensuite http://localhost:8501.

Version terminal : `python cli_test.py`

## Captures d'écran

![Interface](screenshots/Capture d'écran 2026-12-10 225139.png)

## Présentation du modèle LLM utilisé

**Modèle : Qwen 3.5 (2B)** — famille de modèles open source développée par Alibaba Cloud (Qwen).

| Caractéristique | Valeur |
|---|---|
| Architecture | Transformer (décodeur uniquement) |
| Paramètres | ~2 milliards |
| Taille sur disque (quantifié) | 2,7 Go |
| Identifiant Ollama | `qwen3.5:2b` |
| Langues | Multilingue (dont le français) |
| Usage | Dialogue, questions-réponses, raisonnement, code |

> ⚠️ Compléter/vérifier ce tableau avec la sortie de `ollama show qwen3.5:2b` (contexte, quantification, capacités).

### Mes essais
![alt text](<Capture d'écran 2026-12-10 230410.png>)

## Technologies

Python · Ollama (API HTTP `/api/chat`, `/api/tags`) · Streamlit · requests · Git/GitHub

## Auteur
*(Coumba Cissokho)* — Mini-projet LLM & Ollama





C:\Users\user>ollama show qwen3.5:2b
  Model
    architecture        qwen35
    parameters          2.3B
    context length      262144
    embedding length    2048
    quantization        Q8_0
    requires            0.17.1
    renderer            qwen3.5
    parser              qwen3.5
    template source     renderer_parser

  Capabilities
    completion
    vision
    tools
    thinking
        levels     false, true
        default    true

  Parameters
    presence_penalty    1.5
    temperature         1
    top_k               20
    top_p               0.95

  License
    Apache License
    Version 2.0, January 2004
    ...


C:\Users\user>