from pathlib import Path
import streamlit as st
from rag import ask, format_source

st.set_page_config(page_title="Assistant d'audit", layout="wide")

css = (Path(__file__).parent / "style.css").read_text(encoding="utf-8")
st.markdown(f"<style>{css}</style>", unsafe_allow_html=True)
st.markdown('<div class="shellbar">Assistant d\'audit<span>Rapports publics de la Cour des comptes</span></div>',
            unsafe_allow_html=True)

# ---- Header + KPI tiles (from evaluate.py, k=4) ----
st.subheader("Interroger les rapports")
st.caption("5 rapports · 2 224 extraits indexés · Mistral 7B + bge-m3 en local (Ollama)")

c1, c2, c3 = st.columns(3)
c1.metric("Bonne page retrouvée", "15/15")
c2.metric("Réponses exactes", "11/15")
c3.metric("Hors sujet refusées", "3/3")

# ---- Search form ----
with st.form("search"):
    col_q, col_k = st.columns([5, 1])
    question = col_q.text_input("Question", placeholder="Ex. : Quel montant le programme CaRE prévoit-il ?")
    k = col_k.selectbox("Extraits (k)", [3, 4, 6], index=1)
    submitted = st.form_submit_button("Rechercher")

# ---- Answer + sources ----
if submitted and question.strip():
    with st.spinner("Analyse des documents…"):
        answer, hits = ask(question, k=k)

    with st.container(border=True):
        st.markdown("**Réponse**")
        st.write(answer)

    st.markdown("**Sources**")
    for h in hits:
        with st.expander(format_source(h)):
            st.write(h.page_content)