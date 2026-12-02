"""Certificações — Germano Nascimento."""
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

setup_page("Certificações | Germano Nascimento")


# ---------------------------------------------------------------------------
# Header
# ---------------------------------------------------------------------------
page_header(
    "CERTIFICAÇÕES",
    "Prova de base",
    "O que já está certificado e o que está em preparação.",
)


# ---------------------------------------------------------------------------
# Card 1: DP-900
# ---------------------------------------------------------------------------
col1, col2 = st.columns([1, 2])

with col1:
    st.image(asset("dp-900.JPG"), width="stretch")

with col2:
    with st.container(border=True):
        badge("CONCLUÍDA", kind="green")
        st.markdown("### Microsoft Certified: Azure Data Fundamentals (DP-900)")
        st.markdown(
            "Conceitos de dados relacionais e não relacionais, cargas analíticas e serviços "
            "de dados do Azure (SQL Database, Cosmos DB, Synapse)."
        )


# ---------------------------------------------------------------------------
# Card 2: Databricks
# ---------------------------------------------------------------------------
with st.container(border=True):
    badge("EM PREPARAÇÃO", kind="muted")
    st.markdown("### Databricks Certified Data Engineer Associate")
    st.markdown(
        "Spark (PySpark), Delta Lake, arquitetura medalhão, Databricks SQL e Unity Catalog."
    )


# ---------------------------------------------------------------------------
# Fechamento
# ---------------------------------------------------------------------------
st.markdown(
    "Novas certificações entram aqui quando a prova é feita, não quando é agendada."
)


# ---------------------------------------------------------------------------
# Rodapé
# ---------------------------------------------------------------------------
footer()
