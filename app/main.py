"""Home — Germano Nascimento.

Fase 1: design system, tema global e home.
Execução 2: as 8 páginas internas.
"""

from pathlib import Path

import streamlit as st

# Garante que `from ui.theme import ...` funcione quando o CWD não é `app/`.
import sys

_app_dir = Path(__file__).resolve().parent
if str(_app_dir) not in sys.path:
    sys.path.insert(0, str(_app_dir))

from ui.theme import (  # noqa: E402
    asset,
    badge,
    chips,
    footer,
    metric_row,
    section,
    setup_page,
)


# ---------------------------------------------------------------------------
# Setup
# ---------------------------------------------------------------------------
setup_page("Germano Nascimento | Dados, IA e Backend")


# ---------------------------------------------------------------------------
# 1. Hero
# ---------------------------------------------------------------------------
st.markdown(
    """
    <div class="kicker">ANALISTA DE DADOS · AI ENGINEER</div>
    <h1>Germano Nascimento</h1>
    <div class="lead">Transformo dados complexos em decisões: pipelines, analytics e IA aplicada — do dado bruto ao produto em produção.</div>
    """,
    unsafe_allow_html=True,
)

badge("ABERTO A OPORTUNIDADES EM IA E ENGENHARIA DE DADOS", kind="green")


# ---------------------------------------------------------------------------
# 2. Botões em linha
# ---------------------------------------------------------------------------
col_projects, col_cv, col_contact = st.columns(3)

with col_projects:
    st.page_link("pages/6_Projetos.py", label="Ver projetos", width="stretch")

with col_cv:
    _cv_path = Path(asset("cv", "germano-nascimento-cv.pdf"))
    if _cv_path.is_file():
        st.download_button(
            label="Baixar CV",
            data=_cv_path.read_bytes(),
            file_name="Germano-Nascimento-CV.pdf",
            mime="application/pdf",
            width="stretch",
        )
    # Se o PDF não existir, omitir o botão (sem exceção).

with col_contact:
    st.page_link("pages/9_Contato.py", label="Falar comigo", width="stretch")


# ---------------------------------------------------------------------------
# 3. Métricas
# ---------------------------------------------------------------------------
metric_row([
    ("3+", "anos em dados"),
    ("70%", "menos tempo de análise de estoque"),
    ("6", "projetos no portfólio"),
])


# ---------------------------------------------------------------------------
# 4. O QUE EU FAÇO — 3 cards
# ---------------------------------------------------------------------------
section("O QUE EU FAÇO")

_card_eng, _card_bi, _card_ia = st.columns(3)

with _card_eng:
    with st.container(border=True):
        st.markdown("### Engenharia de dados")
        st.markdown(
            "Pipelines ETL/ELT em Python e SQL, modelagem e arquitetura medalhão. "
            "Dado confiável, do SAP e de arquivos legados até a camada analítica."
        )

with _card_bi:
    with st.container(border=True):
        st.markdown("### Análise e BI")
        st.markdown(
            "Indicadores, dashboards e automação de rotina para decisão: "
            "KPIs de produção e estoque, Looker Studio e Streamlit."
        )

with _card_ia:
    with st.container(border=True):
        st.markdown("### IA aplicada")
        st.markdown(
            "LLMs em produto: agentes, RAG e function calling com regras determinísticas "
            "e avaliação — IA que responde dentro do domínio."
        )


# ---------------------------------------------------------------------------
# 5. EM DESTAQUE — card CORA
# ---------------------------------------------------------------------------
section("EM DESTAQUE")

_col_img, _col_text = st.columns([1.1, 1])

with _col_img:
    st.image(asset("projetos", "cora.png"), width="stretch")

with _col_text:
    badge("EM PRODUÇÃO", kind="green")
    st.markdown("### CORA Finanças")
    st.markdown(
        "SaaS de análise de investimentos em renda fixa, em produção, "
        "com assinatura, pagamento e análise assistida por IA."
    )
    st.link_button(
        "Conhecer o CORA",
        "https://corafinancas.com.br",
        type="primary",
        width="stretch",
    )
    st.page_link("pages/6_Projetos.py", label="Ver todos os projetos", width="stretch")


# ---------------------------------------------------------------------------
# 6. STACK — chips
# ---------------------------------------------------------------------------
section("STACK")

chips([
    "Python",
    "SQL",
    "PySpark",
    "Databricks",
    "Airflow",
    "dbt",
    "PostgreSQL",
    "Docker",
    "Streamlit",
    "Looker Studio",
    "Django",
    "React",
    "LLMs",
])


# ---------------------------------------------------------------------------
# 7. Rodapé (última instrução da página)
# ---------------------------------------------------------------------------
footer()
