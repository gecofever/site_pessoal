"""Testes do card "Time de agentes autônomos" na página Projetos e do diagrama.

Garante:
- o diagrama é gerado em 1600x900, determinístico, com a paleta do tema;
- o card renderiza no AppTest, com a copy aprovada e sem links externos;
- a métrica da home mostra "7" projetos no portfólio;
- nenhum nome interno de agente aparece em material público.
"""
from __future__ import annotations

import hashlib
import sys
from pathlib import Path

from streamlit.testing.v1 import AppTest

ROOT = Path(__file__).resolve().parent.parent
APP_DIR = ROOT / "app"
SCRIPTS_DIR = ROOT / "scripts"

for _p in (str(APP_DIR), str(SCRIPTS_DIR)):
    if _p not in sys.path:
        sys.path.insert(0, _p)

import diagrama_agentes as da  # noqa: E402

PROJETOS = APP_DIR / "pages" / "6_Projetos.py"
HOME = APP_DIR / "main.py"
PNG = APP_DIR / "assets" / "projetos" / "agentes.png"

TITULO = "### Time de agentes autônomos"
LINHA_1 = (
    "Sistema multiagente em operação: um hub delega, três especialistas executam e reportam"
)
BULLETS = [
    "Quatro agentes com perfil próprio — memória, skills, rotinas e credenciais isoladas",
    "Orquestração hub-and-fan-out: só o hub abre frente e distribui; especialista não decide escopo",
    "Estado fora da conversa: cada entrega mora num card de Kanban, com dono, prazo e bloqueio declarados",
]
ARQUITETURA = [
    "Protocolo de fala fixo (dono / entrega / bloqueio / próximo passo), uma thread por tarefa",
    "Rotinas agendadas: fechamento diário, standup, varredura técnica e revisão semanal",
    "Gateway único multiplexado servindo os quatro perfis; aprovação humana por etapa (plano, escopo, execução)",
    "Stack: Hermes como runtime de agentes, Slack e Telegram como canais, Notion e Kanban em SQLite como estado, cron e systemd na operação",
]
CHIPS = ["Hermes", "Python", "LLM", "Multiagente", "Slack", "Telegram", "Notion", "Kanban", "Cron"]
NOMES_INTERNOS = ["Trinity", "Morpheus", "Neo", "Niobe"]


def _run(path: Path) -> AppTest:
    at = AppTest.from_file(str(path), default_timeout=60)
    at.run()
    return at


# ---------------------------------------------------------------------------
# Diagrama
# ---------------------------------------------------------------------------

def test_diagrama_png_existe_1600x900():
    from PIL import Image

    assert PNG.is_file()
    with Image.open(PNG) as im:
        assert im.size == (1600, 900)
        assert im.format == "PNG"


def test_diagrama_deterministico(tmp_path):
    a = tmp_path / "a.png"
    b = tmp_path / "b.png"
    da.render(a)
    da.render(b)
    assert hashlib.sha256(a.read_bytes()).hexdigest() == hashlib.sha256(b.read_bytes()).hexdigest()
    # o PNG versionado é o mesmo que o script gera
    assert hashlib.sha256(a.read_bytes()).hexdigest() == hashlib.sha256(PNG.read_bytes()).hexdigest()


def test_diagrama_usa_paleta_do_tema():
    import ui.theme as theme

    assert da.BG == theme.COLORS["bg"]
    assert da.SURFACE == theme.COLORS["surface"]
    assert da.SURFACE_2 == theme.COLORS["surface-2"]
    assert da.BORDER == theme.COLORS["border"]
    assert da.TEXT == theme.COLORS["text"]
    assert da.MUTED == theme.COLORS["muted"]
    assert da.BLUE == theme.COLORS["blue"]
    assert da.VIOLET == theme.COLORS["violet"]


def test_script_sem_nomes_internos():
    fonte = (SCRIPTS_DIR / "diagrama_agentes.py").read_text(encoding="utf-8")
    for nome in NOMES_INTERNOS:
        assert nome not in fonte


# ---------------------------------------------------------------------------
# Card na página Projetos
# ---------------------------------------------------------------------------

def test_projetos_renderiza_sem_excecao():
    at = _run(PROJETOS)
    assert not at.exception


def test_projetos_tem_copy_aprovada():
    at = _run(PROJETOS)
    markdown = [m.value for m in at.markdown]
    html = [h.value for h in at.get("html")]
    assert TITULO in markdown
    assert LINHA_1 in markdown
    for bullet in BULLETS:
        assert any(bullet in m for m in markdown), bullet
    for item in ARQUITETURA:
        assert any(item in m for m in markdown), item
    assert any('badge badge-green">EM PRODUÇÃO<' in h for h in html)
    for chip in CHIPS:
        assert any(f'>{chip}</span>' in h for h in html), chip


def test_expander_ver_arquitetura_existe():
    at = _run(PROJETOS)
    labels = [e.label for e in at.expander]
    assert labels.count("Ver arquitetura") == 2  # pipeline medalhão + time de agentes


def test_card_agentes_vem_antes_de_analista_b3():
    at = _run(PROJETOS)
    markdown = [m.value for m in at.markdown]
    assert markdown.index(TITULO) < markdown.index("### Analista B3")
    assert markdown.index(TITULO) < markdown.index("### InteliNutri")


def test_card_agentes_sem_link_externo():
    fonte = PROJETOS.read_text(encoding="utf-8")
    trecho = fonte.split("### Time de agentes autônomos")[1].split("col5, col6")[0]
    assert "link_button" not in trecho
    assert "http" not in trecho


def test_projetos_sem_nomes_internos():
    fonte = PROJETOS.read_text(encoding="utf-8")
    for nome in NOMES_INTERNOS:
        assert nome not in fonte


# ---------------------------------------------------------------------------
# Métrica da home
# ---------------------------------------------------------------------------

def test_home_renderiza_sem_excecao_e_mostra_7_projetos():
    at = _run(HOME)
    assert not at.exception
    html = [h.value for h in at.get("html")]
    assert any('<div class="metric-value">7</div>' in h for h in html)
    assert any("projetos no portfólio" in h for h in html)
    assert not any('<div class="metric-value">6</div>' in h for h in html)
