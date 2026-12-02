"""Novidades — Germano Nascimento."""
import json
from datetime import datetime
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

setup_page("Novidades | Germano Nascimento")


# ---------------------------------------------------------------------------
# Header
# ---------------------------------------------------------------------------
page_header(
    "NOVIDADES",
    "Três leituras por semana",
    "Seleção de engenharia de dados e IA — no máximo três itens, sem ruído.",
)


# ---------------------------------------------------------------------------
# Carregar notícias
# ---------------------------------------------------------------------------
noticias_path = _app_dir / "data" / "noticias.json"

try:
    with open(noticias_path, "r", encoding="utf-8") as f:
        data = json.load(f)
    noticias = data.get("noticias", [])
    ultima_att = data.get("ultima_atualizacao")
except (FileNotFoundError, json.JSONDecodeError, KeyError):
    noticias = []
    ultima_att = None


# ---------------------------------------------------------------------------
# Cabeçalho: última coleta
# ---------------------------------------------------------------------------
if ultima_att:
    try:
        dt = datetime.strptime(ultima_att, "%Y-%m-%d %H:%M:%S")
        data_fmt = dt.strftime("%d/%m/%Y")
    except ValueError:
        data_fmt = "data desconhecida"
else:
    data_fmt = "data desconhecida"

st.markdown(f"**Última coleta:** {data_fmt}")


# ---------------------------------------------------------------------------
# Renderizar no máximo 3 itens
# ---------------------------------------------------------------------------
if not noticias:
    with st.container(border=True):
        st.markdown("A próxima seleção entra na atualização semanal.")
else:
    for item in noticias[:3]:
        with st.container(border=True):
            titulo = item.get("titulo", "")
            link = item.get("link", "")
            descricao = item.get("descricao", "")
            fonte = item.get("fonte", "")
            data_item = item.get("data", "")
            categoria = item.get("categoria", "Geral")

            # Badge de categoria
            badge(categoria.upper())

            # Título como link
            if link:
                st.markdown(
                    f"### [{titulo}]({link})"
                )
            else:
                st.markdown(f"### {titulo}")

            # Linha mono: fonte · data
            if fonte or data_item:
                linha_meta = " · ".join(filter(None, [fonte, data_item]))
                st.caption(linha_meta)

            # Descrição truncada em 240 caracteres
            if descricao:
                if len(descricao) > 240:
                    descricao_trunc = descricao[:240] + "…"
                else:
                    descricao_trunc = descricao
                st.markdown(descricao_trunc)

            # Link "Ler no original"
            if link:
                st.markdown(f"[Ler no original →]({link})")


# ---------------------------------------------------------------------------
# Nota de rodapé
# ---------------------------------------------------------------------------
st.markdown("---")
st.caption("Coleta automática semanal; a curadoria é assistida por IA.")


# ---------------------------------------------------------------------------
# Rodapé
# ---------------------------------------------------------------------------
footer()
