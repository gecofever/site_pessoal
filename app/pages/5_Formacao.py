"""Formação — Germano Nascimento."""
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

setup_page("Formação | Germano Nascimento")


# ---------------------------------------------------------------------------
# Header
# ---------------------------------------------------------------------------
page_header(
    "FORMAÇÃO",
    "Base técnica, depois especialização",
    "Engenharia mecânica e gestão primeiro; dados e IA agora.",
)


# ---------------------------------------------------------------------------
# Formação acadêmica
# ---------------------------------------------------------------------------
col1, col2 = st.columns(2)

with col1:
    with st.container(border=True):
        st.markdown("### Pós-graduação em Engenharia de Dados e IA")
        st.markdown("**Anhanguera**")
        st.caption("Concluído em jan/2026")

    with st.container(border=True):
        st.markdown("### Analista de Sistemas")
        st.markdown("**INFNET**")
        st.caption("Concluído em jul/2024")

with col2:
    with st.container(border=True):
        st.markdown("### Engenharia Mecânica")
        st.markdown("**UFPB**")
        st.caption("Concluído em 2001")

    with st.container(border=True):
        st.markdown("### MBA em Gestão Empresarial")
        st.markdown("**FGV**")
        st.caption("Concluído em 2005")


# ---------------------------------------------------------------------------
# INTERCÂMBIO
# ---------------------------------------------------------------------------
section("INTERCÂMBIO")

with st.container(border=True):
    st.markdown("### Engenharia de Produção")
    st.markdown("**INSA, Lyon (França)**")
    st.caption("2000")

with st.container(border=True):
    st.markdown("### Intercâmbio cultural e profissional")
    st.markdown("**Estados Unidos (Texas)**")


# ---------------------------------------------------------------------------
# Rodapé
# ---------------------------------------------------------------------------
footer()
