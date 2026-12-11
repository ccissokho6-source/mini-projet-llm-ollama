"""Interface Streamlit de l'assistant conversationnel (LLM local via Ollama)."""
import time

import streamlit as st

from config import DEFAULT_MODEL, DEFAULT_SYSTEM_PROMPT, DEFAULT_TEMPERATURE
from llm import OllamaError, chat_stream, list_models
from utils.history import add_message, export_txt, new_history, visible_messages

st.set_page_config(page_title="Assistant LLM local", page_icon="🤖")
st.title("🤖 Assistant conversationnel intelligent")
st.caption("Propulsé par un LLM local exécuté avec Ollama")

# ---------- État de session ----------
if "system_prompt" not in st.session_state:
    st.session_state.system_prompt = DEFAULT_SYSTEM_PROMPT
if "history" not in st.session_state:
    st.session_state.history = new_history(st.session_state.system_prompt)
if "stats" not in st.session_state:
    st.session_state.stats = {"questions": 0, "temps_total": 0.0}

# ---------- Barre latérale ----------
with st.sidebar:
    st.header("⚙️ Paramètres")

    try:
        models = list_models()
    except OllamaError as e:
        models = []
        st.error(str(e))

    if models:
        index = models.index(DEFAULT_MODEL) if DEFAULT_MODEL in models else 0
        model = st.selectbox("Modèle LLM", models, index=index)
    else:
        model = st.text_input("Modèle LLM", value=DEFAULT_MODEL)
        st.warning("Aucun modèle détecté. Installez-en un : ollama pull llama3.2")

    temperature = st.slider("Température", 0.0, 1.5, DEFAULT_TEMPERATURE, 0.1)

    system_prompt = st.text_area(
        "Prompt système", value=st.session_state.system_prompt, height=150
    )
    if system_prompt != st.session_state.system_prompt:
        st.session_state.system_prompt = system_prompt
        st.session_state.history[0] = {"role": "system", "content": system_prompt}

    if st.button("🗑️ Nouvelle conversation", use_container_width=True):
        st.session_state.history = new_history(st.session_state.system_prompt)
        st.session_state.stats = {"questions": 0, "temps_total": 0.0}
        st.rerun()

    if visible_messages(st.session_state.history):
        st.download_button(
            "📥 Exporter (TXT)",
            export_txt(st.session_state.history),
            file_name="conversation.txt",
            use_container_width=True,
        )

    s = st.session_state.stats
    st.subheader("📊 Statistiques")
    st.write(f"Questions posées : **{s['questions']}**")
    if s["questions"]:
        st.write(f"Temps moyen de réponse : **{s['temps_total'] / s['questions']:.1f} s**")

# ---------- Affichage de l'historique ----------
for msg in visible_messages(st.session_state.history):
    with st.chat_message(msg["role"]):
        st.markdown(msg["content"])

# ---------- Saisie utilisateur ----------
if question := st.chat_input("Posez votre question..."):
    add_message(st.session_state.history, "user", question)
    with st.chat_message("user"):
        st.markdown(question)

    with st.chat_message("assistant"):
        start = time.time()
        try:
            answer = st.write_stream(
                chat_stream(model, st.session_state.history, temperature)
            )
            add_message(st.session_state.history, "assistant", answer)
            st.session_state.stats["questions"] += 1
            st.session_state.stats["temps_total"] += time.time() - start
            succes = True
        except OllamaError as e:
            st.error(f"❌ {e}")
            st.session_state.history.pop()  # retire la question restée sans réponse
            succes = False

    if succes:
        # Redessine la page pour mettre à jour la barre latérale
        # (statistiques et bouton d'export)
        st.rerun()
