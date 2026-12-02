"""Sobre Mim — Germano Nascimento."""
from pathlib import Path
import sys

import streamlit as st

_app_dir = Path(__file__).resolve().parents[1]
if str(_app_dir) not in sys.path:
    sys.path.insert(0, str(_app_dir))

from ui.theme import (  # noqa: E402
    asset,
    badge,
    chips,
    footer,
    metric_row,
    page_header,
    section,
    setup_page,
    timeline,
)

setup_page("Sobre Mim | Germano Nascimento")


# ---------------------------------------------------------------------------
# Header
# ---------------------------------------------------------------------------
page_header(
    "SOBRE",
    "Do chão de fábrica ao dado em produção",
    "Comecei em gestão e engenharia mecânica; hoje construo os sistemas que transformam dado operacional em decisão.",
)


# ---------------------------------------------------------------------------
# Corpo: retrato + texto
# ---------------------------------------------------------------------------
col_img, col_text = st.columns([1, 2])

with col_img:
    st.image(asset("profile.jpg"), width=320)
    st.caption("Campina Grande, Paraíba")

with col_text:
    st.markdown(
        "Sou analista de dados com mais de 3 anos de experiência em indicadores, "
        "controle de estoque e automação de processos. Vim da gestão empresarial e da "
        "engenharia mecânica, e encontrei na tecnologia o lugar de transformar informação "
        "dispersa em sistema."
    )
    st.markdown(
        "No dia a dia trabalho com Python, SQL e Streamlit sobre dados de produção e de SAP: "
        "extrair, tratar, medir, automatizar. Foi assim que um controle de pedidos versus "
        "estoque reduziu em 70% o tempo de análise."
    )
    st.markdown(
        "Hoje o foco é IA aplicada: agentes, RAG e function calling, além de pipelines em "
        "Databricks com arquitetura medalhão. Fora do trabalho, mantenho o CORA Finanças — "
        "um SaaS de renda fixa em produção — como laboratório de produto, backend e deploy."
    )


# ---------------------------------------------------------------------------
# COMO EU TRABALHO — 3 cards
# ---------------------------------------------------------------------------
section("COMO EU TRABALHO")

c1, c2, c3 = st.columns(3)

with c1:
    with st.container(border=True):
        st.markdown("### Problema antes da ferramenta")
        st.markdown("Entendo a decisão que o número precisa sustentar antes de escolher stack.")

with c2:
    with st.container(border=True):
        st.markdown("### Medido, não estimado")
        st.markdown("Se não dá para provar com número ou teste, não está pronto.")

with c3:
    with st.container(border=True):
        st.markdown("### Do dado ao produto")
        st.markdown("Pipeline, dashboard, API ou agente: o entregável é o que roda em produção.")


# ---------------------------------------------------------------------------
# AGORA
# ---------------------------------------------------------------------------
section("AGORA")
st.markdown(
    "Foco em AI Engineer: LLMs em produto, avaliação de agentes e engenharia de dados "
    "em cloud (Databricks, Delta Lake)."
)


# ---------------------------------------------------------------------------
# Rodapé
# ---------------------------------------------------------------------------
footer()
