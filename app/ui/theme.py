"""Design system — Niobe.

Tokens únicos, CSS global e componentes de layout.
Nenhum outro arquivo do site contém <style>; todo CSS mora aqui.
"""

from __future__ import annotations

import textwrap
from pathlib import Path

import streamlit as st

# ---------------------------------------------------------------------------
# Tokens (únicos permitidos)
# ---------------------------------------------------------------------------
COLORS = {
    "bg": "#0A0B0F",
    "surface": "#12141A",
    "surface-2": "#161922",
    "border": "#1F2330",
    "border-strong": "#2A2F3E",
    "text": "#E6E8EF",
    "muted": "#9AA3B2",
    "blue": "#4C8DFF",
    "violet": "#8B5CF6",
    "radius-card": "16px",
    "radius-chip": "999px",
    "max-width": "1120px",
}

# Caminho para app/assets, resolvido a partir deste arquivo, independente do CWD.
ASSETS = Path(__file__).resolve().parent.parent / "assets"


def asset(*parts: str) -> str:
    """Retorna o caminho absoluto de um asset em app/assets."""
    return str(ASSETS.joinpath(*parts).resolve())


# ---------------------------------------------------------------------------
# CSS global (string literal, nunca f-string)
# ---------------------------------------------------------------------------
_CSS = r"""\
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700&family=JetBrains+Mono:wght@400;500&display=swap" rel="stylesheet">
<style>
/* ---------- Base ---------- */
:root {
    --bg: #0A0B0F;
    --surface: #12141A;
    --surface-2: #161922;
    --border: #1F2330;
    --border-strong: #2A2F3E;
    --text: #E6E8EF;
    --muted: #9AA3B2;
    --blue: #4C8DFF;
    --violet: #8B5CF6;
    --radius-card: 16px;
    --radius-chip: 999px;
    --max-width: 1120px;
}

body, .stApp {
    background-color: var(--bg);
    color: var(--text);
}

.stApp {
    font-family: "Inter", system-ui, -apple-system, sans-serif;
}

/* ---------- Esconder UI nativa ---------- */
#MainMenu { display: none !important; }
footer { display: none !important; }
header[data-testid="stHeader"] {
    background-color: transparent !important;
    border-bottom: none !important;
}

/* ---------- Tipografia ---------- */
h1, h2, h3, h4, h5, h6 {
    font-family: "Inter", sans-serif;
    letter-spacing: -0.02em;
    line-height: 1.1;
    color: var(--text);
}

h1 { font-size: 2.75rem; font-weight: 700; }
h2 { font-size: 1.875rem; font-weight: 600; }
h3 { font-size: 1.25rem; font-weight: 600; }

p { color: var(--text); line-height: 1.6; }

/* ---------- Acento discreto em links ---------- */
a { color: var(--blue); }
a:hover { color: var(--violet); }

/* ---------- Imagens ---------- */
img { border-radius: 10px; }

/* ---------- Card (st.container(border=True)) ---------- */
div[data-testid="stVerticalBlockBorderWrapper"] {
    background-color: var(--surface);
    border: 1px solid var(--border);
    border-radius: var(--radius-card);
    padding: 20px;
    transition: border-color .2s ease;
}
div[data-testid="stVerticalBlockBorderWrapper"]:hover {
    border-color: var(--border-strong);
}

/* ---------- Sidebar ---------- */
section[data-testid="stSidebar"] {
    background-color: #0C0E13 !important;
    border-right: 1px solid var(--border);
}

/* Marca no topo da sidebar via pseudo-elemento do nav */
[data-testid="stSidebarNav"]::before {
    content: "Germano Nascimento\A Dados · IA · Backend";
    white-space: pre-line;
    display: block;
    padding: 0 1rem 1rem 1rem;
    margin-bottom: .75rem;
    border-bottom: 1px solid var(--border);
    font-family: "Inter", sans-serif;
    font-size: 1rem;
    font-weight: 600;
    line-height: 1.45;
    color: var(--text);
    letter-spacing: -0.01em;
}

/* Itens do nav da sidebar: sem emoji e item ativo com barra azul à esquerda */
section[data-testid="stSidebar"] .stPageLinkContainer a,
[data-testid="stSidebarNav"] a {
    text-decoration: none !important;
    border-left: 2px solid transparent;
    transition: background-color .15s ease, border-color .15s ease;
}

[data-testid="stSidebarNav"] a[aria-current="page"],
[data-testid="stSidebarNavLink"][aria-current="page"] {
    background-color: rgba(76, 141, 255, 0.08) !important;
    border-left: 2px solid var(--blue);
}

/* ---------- Largura máxima ---------- */
div[data-testid="stMainBlockContainer"], section.main .block-container {
    max-width: var(--max-width);
    margin: 0 auto;
    padding-top: 2.5rem;
    padding-bottom: 3rem;
}

/* ---------- Kicker (mono, barra 2px azul) ---------- */
.kicker {
    font-family: "JetBrains Mono", monospace;
    font-size: 0.75rem;
    font-weight: 500;
    text-transform: uppercase;
    letter-spacing: 0.08em;
    color: var(--muted);
    display: flex;
    align-items: center;
    gap: 0.6rem;
    margin-bottom: 0.75rem;
}
.kicker::before {
    content: "";
    display: inline-block;
    width: 24px;
    height: 2px;
    background-color: var(--blue);
}

/* ---------- Lead ---------- */
.lead {
    color: var(--muted);
    font-size: 1.05rem;
    line-height: 1.6;
    max-width: 60ch;
    margin-top: 0.5rem;
}

/* ---------- Chips ---------- */
.chips-wrap {
    display: flex;
    flex-wrap: wrap;
    gap: 0.4rem;
    margin: 0.5rem 0;
}
.chip {
    display: inline-flex;
    align-items: center;
    padding: 0.35rem 0.8rem;
    border-radius: var(--radius-chip);
    font-family: "JetBrains Mono", monospace;
    font-size: 0.78rem;
    font-weight: 500;
    background-color: var(--surface-2);
    border: 1px solid var(--border);
    color: var(--text);
}
.chip-blue   { border-color: rgba(76, 141, 255, 0.45);  color: var(--blue);  }
.chip-violet { border-color: rgba(139, 92, 246, 0.45);  color: var(--violet); }
.chip-muted  { border-color: var(--border-strong);      color: var(--muted);  }

/* ---------- Badge ---------- */
.badge {
    display: inline-flex;
    align-items: center;
    padding: 0.3rem 0.75rem;
    border-radius: var(--radius-chip);
    font-family: "JetBrains Mono", monospace;
    font-size: 0.72rem;
    font-weight: 500;
    text-transform: uppercase;
    letter-spacing: 0.04em;
}
.badge-blue {
    background-color: rgba(76, 141, 255, 0.10);
    color: var(--blue);
    border: 1px solid var(--blue);
}
.badge-green {
    background-color: rgba(34, 197, 94, 0.10);
    color: #22c55e;
    border: 1px solid #22c55e;
}
.badge-violet {
    background-color: rgba(139, 92, 246, 0.10);
    color: var(--violet);
    border: 1px solid var(--violet);
}
.badge-muted {
    background-color: var(--surface-2);
    color: var(--muted);
    border: 1px solid var(--border);
}

/* ---------- Metric row (3 colunas fixas) ---------- */
.metric-row {
    display: grid;
    grid-template-columns: repeat(3, minmax(0, 1fr));
    gap: 1.25rem;
    margin: 1.75rem 0;
}
.metric-item { text-align: left; }
.metric-value {
    font-family: "JetBrains Mono", monospace;
    font-size: 1.75rem;
    font-weight: 600;
    color: var(--text);
    line-height: 1.1;
}
.metric-label {
    font-size: 0.85rem;
    color: var(--muted);
    margin-top: 0.35rem;
}

/* ---------- Timeline ---------- */
.timeline {
    position: relative;
    padding-left: 2rem;
    margin: 1.75rem 0;
}
.timeline::before {
    content: "";
    position: absolute;
    left: 6px;
    top: 0.25rem;
    bottom: 0.25rem;
    width: 1px;
    background-color: var(--border);
}
.timeline-entry {
    position: relative;
    padding-bottom: 1.75rem;
}
.timeline-entry:last-child { padding-bottom: 0; }
.timeline-marker {
    position: absolute;
    left: -2rem;
    top: 0.4rem;
    width: 13px;
    height: 13px;
    border-radius: 50%;
    background-color: var(--bg);
    border: 2px solid var(--blue);
}
.timeline-company {
    font-size: 1.05rem;
    font-weight: 600;
    color: var(--text);
    margin-bottom: 0.2rem;
}
.timeline-role {
    font-size: 0.92rem;
    color: var(--muted);
    margin-bottom: 0.2rem;
}
.timeline-period {
    font-family: "JetBrains Mono", monospace;
    font-size: 0.72rem;
    color: var(--muted);
    margin-bottom: 0.6rem;
    letter-spacing: 0.02em;
}
.timeline-body {
    font-size: 0.95rem;
    line-height: 1.6;
    color: var(--text);
}

/* ---------- Seções ---------- */
.section-divider {
    margin: 3.5rem 0 1.5rem 0;
    padding-bottom: 0.75rem;
    border-bottom: 1px solid var(--border);
}

/* ---------- Container máx. (hero/seções principais) ---------- */
.page-wrap {
    max-width: var(--max-width);
    margin: 0 auto;
}

/* ---------- Card tracejado (EM BREVE) ---------- */
.dashed-card {
    border: 2px dashed var(--border-strong);
    border-radius: var(--radius-card);
    padding: 20px;
    background-color: var(--surface);
}

/* ---------- Footer ---------- */
.footer {
    margin-top: 4rem;
    padding: 1.75rem 0;
    border-top: 1px solid var(--border);
    text-align: center;
    font-size: 0.82rem;
    color: var(--muted);
    font-family: "JetBrains Mono", monospace;
}
.footer a { color: var(--blue); }
</style>
"""


# ---------------------------------------------------------------------------
# API pública
# ---------------------------------------------------------------------------

def setup_page(page_title: str) -> None:
    """Configura a página e injeta CSS global.

    NÃO renderiza rodapé — cada página chama footer() como última instrução.
    """
    # PRIMEIRO comando Streamlit — antes de qualquer st.markdown / st.write.
    st.set_page_config(
        layout="wide",
        initial_sidebar_state="expanded",
        page_title=page_title,
    )

    # CSS global — injetado em toda execução (sem guard) para persistir entre navegações.
    st.markdown(_CSS, unsafe_allow_html=True)


def page_header(kicker: str, title: str, lead: str | None = None) -> None:
    """Cabeçalho de página: kicker mono, título e lead opcional."""
    st.markdown(
        textwrap.dedent("""
        <div class="kicker">{kicker}</div>
        <h1>{title}</h1>
        """).format(kicker=kicker, title=title),
        unsafe_allow_html=True,
    )
    if lead:
        st.markdown(
            textwrap.dedent("""
            <div class="lead">{lead}</div>
            """).format(lead=lead),
            unsafe_allow_html=True,
        )


def section(kicker: str, title: str | None = None, lead: str | None = None) -> None:
    """Abre seção com divisor, kicker e (opcionalmente) título e lead."""
    st.markdown('<div class="section-divider"></div>', unsafe_allow_html=True)
    st.markdown(
        textwrap.dedent("""
        <div class="kicker">{kicker}</div>
        """).format(kicker=kicker),
        unsafe_allow_html=True,
    )
    if title:
        st.markdown(
            textwrap.dedent("""
            <h2>{title}</h2>
            """).format(title=title),
            unsafe_allow_html=True,
        )
    if lead:
        st.markdown(
            textwrap.dedent("""
            <div class="lead">{lead}</div>
            """).format(lead=lead),
            unsafe_allow_html=True,
        )


def chips(items: list[str], kind: str = "blue") -> str:
    """Renderiza uma linha de chips. kind: blue | violet | muted."""
    kind_cls = f"chip-{kind}" if kind in ("blue", "violet", "muted") else ""
    inner = "".join(
        textwrap.dedent("""
        <span class="chip {kind_cls}">{item}</span>
        """).format(kind_cls=kind_cls, item=item)
        for item in items
    )
    html = textwrap.dedent("""
    <div class="chips-wrap">{inner}</div>
    """).format(inner=inner)
    st.markdown(html, unsafe_allow_html=True)
    return html


def badge(text: str, kind: str = "blue") -> str:
    """Renderiza badge. kind: blue | green | violet | muted."""
    html = textwrap.dedent("""
    <span class="badge badge-{kind}">{text}</span>
    """).format(kind=kind, text=text)
    st.markdown(html, unsafe_allow_html=True)
    return html


def metric_row(items: list[tuple[str, str]]) -> None:
    """Linha de métricas em 3 colunas (valor mono, label muted)."""
    html = '<div class="metric-row">'
    for value, label in items:
        html += textwrap.dedent("""
        <div class="metric-item">
            <div class="metric-value">{value}</div>
            <div class="metric-label">{label}</div>
        </div>
        """).format(value=value, label=label)
    html += "</div>"
    st.markdown(html, unsafe_allow_html=True)


def timeline(entries: list[dict]) -> None:
    """Timeline vertical — chaves aceitas: company, role, period, body."""
    html = '<div class="timeline">'
    for entry in entries:
        html += textwrap.dedent("""
        <div class="timeline-entry">
            <div class="timeline-marker"></div>
            <div class="timeline-company">{company}</div>
            <div class="timeline-role">{role}</div>
            <div class="timeline-period">{period}</div>
            <div class="timeline-body">{body}</div>
        </div>
        """).format(
            company=entry.get("company", ""),
            role=entry.get("role", ""),
            period=entry.get("period", ""),
            body=entry.get("body", ""),
        )
    html += "</div>"
    st.markdown(html, unsafe_allow_html=True)


def footer() -> None:
    """Rodapé global."""
    st.markdown(
        textwrap.dedent("""
        <div class="footer">
            Germano Nascimento · Campina Grande, PB ·
            <a href="mailto:nascimento.germano@gmail.com">nascimento.germano@gmail.com</a>
        </div>
        """),
        unsafe_allow_html=True,
    )
