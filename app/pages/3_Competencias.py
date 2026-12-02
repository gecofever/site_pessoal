"""Competências — Germano Nascimento."""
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

setup_page("Competências | Germano Nascimento")


# ---------------------------------------------------------------------------
# Header
# ---------------------------------------------------------------------------
page_header(
    "COMPETÊNCIAS",
    "Ferramentas a serviço da decisão",
    "O que eu uso hoje, agrupado por onde entra no fluxo — não por moda.",
)


# ---------------------------------------------------------------------------
# Grupos de competência
# ---------------------------------------------------------------------------
with st.container(border=True):
    st.markdown("### Linguagens e Dados")
    chips(["Python", "SQL", "Pandas", "PySpark"])
    st.caption("Tratamento, modelagem e consulta em volume.")

with st.container(border=True):
    st.markdown("### Engenharia")
    chips(["Airflow", "Databricks", "Delta Lake", "dbt", "PostgreSQL", "Docker", "Git"])
    st.caption("Pipeline, orquestração e deploy.")

with st.container(border=True):
    st.markdown("### BI e Visualização")
    chips(["Looker Studio", "Streamlit", "Plotly", "Excel"])
    st.caption("Do painel gerencial ao app interno.")

with st.container(border=True):
    st.markdown("### IA Aplicada")
    chips(["LLMs", "RAG", "Function calling", "Agentes", "Avaliação por golden set"])
    st.caption("IA com regra de negócio e teste.")

with st.container(border=True):
    st.markdown("### Gestão")
    chips(["KPIs", "Gestão de projetos", "Controle de estoque", "Curva ABC"])
    st.caption("Da operação de fábrica à leitura executiva.")


# ---------------------------------------------------------------------------
# IDIOMAS
# ---------------------------------------------------------------------------
section("IDIOMAS")

col1, col2, col3 = st.columns(3)

with col1:
    st.markdown("**Português**")
    st.progress(100)
    st.caption("Nativo")

with col2:
    st.markdown("**Inglês**")
    st.progress(90)
    st.caption("Avançado")

with col3:
    st.markdown("**Francês**")
    st.progress(40)
    st.caption("Intermediário")


# ---------------------------------------------------------------------------
# Rodapé
# ---------------------------------------------------------------------------
footer()
