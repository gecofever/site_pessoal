"""Experiência — Germano Nascimento."""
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

setup_page("Experiência | Germano Nascimento")


# ---------------------------------------------------------------------------
# Header
# ---------------------------------------------------------------------------
page_header(
    "TRAJETÓRIA",
    "Onde isso foi construído",
    "Quatro ambientes, um fio condutor: processo, número e automação.",
)


# ---------------------------------------------------------------------------
# Timeline
# ---------------------------------------------------------------------------
timeline([
    {
        "company": "Alpargatas S/A",
        "role": "Analista de Dados (PCP)",
        "period": "Out 2023 — Atual",
        "body": """
        <ul>
            <li>Automação de rotinas com Python e SQL</li>
            <li>Extração e análise de SAP, Excel, CSV e PostgreSQL</li>
            <li>Banco e soluções analíticas em SQL, Python e Streamlit</li>
            <li>Relatórios gerenciais e dashboards de produção</li>
            <li>KPIs do Pilar de Planejamento e Controle</li>
            <li>Análise e controle de estoque com curva ABC</li>
        </ul>
        <p><strong>Destaque: redução de 70% no tempo de análise de estoque de matéria-prima</strong></p>
        """,
    },
    {
        "company": "Grau Técnico",
        "role": "Instrutor de Informática e Gestão de TI",
        "period": "Mai 2023 — Out 2023",
        "body": """
        <ul>
            <li>Informática básica e gestão de TI (COBIT, ITIL)</li>
        </ul>
        """,
    },
    {
        "company": "Agropecuária Miranda",
        "role": "Supervisor Administrativo",
        "period": "Ago 2022 — Abr 2023",
        "body": """
        <ul>
            <li>Custos gerais da fábrica</li>
            <li>Rotas de entrega</li>
            <li>Sistema de produção e manutenção veicular</li>
            <li>Métricas de produção e dashboards em Looker Studio</li>
        </ul>
        """,
    },
    {
        "company": "Distribuidora Top",
        "role": "Especialista Comercial e Administrativo",
        "period": "Fev 2012 — Fev 2021",
        "body": """
        <ul>
            <li>Plano de vendas e distribuição</li>
            <li>Planejamento de estoque e compras</li>
            <li>Expansão de portfólio B2B</li>
        </ul>
        """,
    },
])


# ---------------------------------------------------------------------------
# EM PARALELO
# ---------------------------------------------------------------------------
section("EM PARALELO")

with st.container(border=True):
    st.markdown("### CORA Finanças")
    st.markdown("Fundador e desenvolvedor")
    st.markdown("SaaS de análise de investimentos em renda fixa, em produção com assinatura, pagamento e IA.")
    st.markdown("[Ver o projeto →](6_Projetos)")


# ---------------------------------------------------------------------------
# Rodapé
# ---------------------------------------------------------------------------
footer()
