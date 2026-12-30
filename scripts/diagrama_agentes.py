"""Gera o diagrama do card "Time de agentes autônomos" da página Projetos.

Saída padrão: app/assets/projetos/agentes.png (1600x900, PNG).
Uso:
    python scripts/diagrama_agentes.py [caminho_de_saida]

Desenha com Pillow (sem matplotlib), usando os tokens de cor de
app/ui/theme.py. Determinístico: mesmo código, mesmos bytes de saída
(sem timestamp no texto nem nos metadados do PNG).
"""

from __future__ import annotations

import sys
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

ROOT = Path(__file__).resolve().parents[1]
DEFAULT_OUT = ROOT / "app" / "assets" / "projetos" / "agentes.png"

WIDTH, HEIGHT = 1600, 900
MARGIN = 60
SCALE = 2  # supersampling para bordas e texto mais limpos

# Tokens de app/ui/theme.py :: COLORS
BG = "#0A0B0F"
SURFACE = "#12141A"
SURFACE_2 = "#161922"
BORDER = "#1F2330"
TEXT = "#E6E8EF"
MUTED = "#9AA3B2"
BLUE = "#4C8DFF"
VIOLET = "#8B5CF6"

FONT_DIR = Path("/usr/share/fonts/truetype/dejavu")
FONT_SANS = FONT_DIR / "DejaVuSans.ttf"
FONT_BOLD = FONT_DIR / "DejaVuSans-Bold.ttf"
FONT_MONO = FONT_DIR / "DejaVuSansMono.ttf"


# ---------------------------------------------------------------------------
# Primativas de desenho
# ---------------------------------------------------------------------------

def _font(family: Path, size: int) -> ImageFont.FreeTypeFont:
    return ImageFont.truetype(str(family), size * SCALE)


def _rect(draw: ImageDraw.ImageDraw, box: tuple[float, float, float, float],
           fill: str, outline: str | None = None, width: int = 0,
           radius: int = 0) -> None:
    x0, y0, x1, y1 = box
    draw.rounded_rectangle(
        [x0 * SCALE, y0 * SCALE, x1 * SCALE, y1 * SCALE],
        radius=radius * SCALE,
        fill=fill,
        outline=outline,
        width=width * SCALE if outline else 0,
    )


def _text_run(draw: ImageDraw.ImageDraw, cx: float, cy: float,
               segments: list[tuple[str, Path, int, str]]) -> None:
    """Desenha segmentos de texto lado a lado, centralizados em (cx, cy)."""
    fonts = [_font(family, size) for _, family, size, _ in segments]
    widths = [font.getlength(text) / SCALE
              for (text, _, _, _), font in zip(segments, fonts)]
    x = cx - sum(widths) / 2
    for (text, _, _, fill), font, w in zip(segments, fonts, widths):
        draw.text((x * SCALE, cy * SCALE), text, font=font, fill=fill, anchor="lm")
        x += w


def _arrow(draw: ImageDraw.ImageDraw, start: tuple[float, float],
            end: tuple[float, float], color: str,
            width: int = 4, head: int = 22) -> None:
    x0, y0 = start
    x1, y1 = end
    dx, dy = x1 - x0, y1 - y0
    length = (dx * dx + dy * dy) ** 0.5
    ux, uy = dx / length, dy / length
    bx, by = x1 - ux * head, y1 - uy * head
    draw.line([(x0 * SCALE, y0 * SCALE), (bx * SCALE, by * SCALE)],
              fill=color, width=width * SCALE)
    px, py = -uy, ux
    half = head * 0.55
    draw.polygon(
        [
            (x1 * SCALE, y1 * SCALE),
            ((bx + px * half) * SCALE, (by + py * half) * SCALE),
            ((bx - px * half) * SCALE, (by - py * half) * SCALE),
        ],
        fill=color,
    )


# ---------------------------------------------------------------------------
# Diagrama
# ---------------------------------------------------------------------------

def render(out_path: Path = DEFAULT_OUT) -> Path:
    out_path = Path(out_path)
    out_path.parent.mkdir(parents=True, exist_ok=True)

    img = Image.new("RGB", (WIDTH * SCALE, HEIGHT * SCALE), BG)
    draw = ImageDraw.Draw(img)

    # ---- Hub orquestrador (topo, azul) ----
    hub_w, hub_h = 560, 120
    hub_x0 = (WIDTH - hub_w) // 2
    hub_y0 = MARGIN
    hub_x1 = hub_x0 + hub_w
    hub_y1 = hub_y0 + hub_h
    _rect(draw, (hub_x0, hub_y0, hub_x1, hub_y1),
          fill=SURFACE, outline=BLUE, width=3, radius=20)
    _text_run(draw, WIDTH / 2, hub_y0 + 44,
               [("Hub orquestrador", FONT_BOLD, 46, TEXT)])
    _text_run(draw, WIDTH / 2, hub_y0 + 92,
               [("abre frente, distribui e revisa", FONT_SANS, 26, MUTED)])

    # ---- Especialistas (três blocos, violeta) ----
    spec_w, spec_h, spec_gap = 460, 200, 50
    spec_y0 = 360
    spec_y1 = spec_y0 + spec_h
    spec_xs = [MARGIN + i * (spec_w + spec_gap) for i in range(3)]
    especialistas = ["Backend e IA", "Board e processo", "Frontend e UX"]

    # Setas hub -> especialistas (atrás do rótulo e dos blocos)
    for sx, nome in zip(spec_xs, especialistas):
        cx = sx + spec_w / 2
        _arrow(draw, (WIDTH / 2 + (cx - WIDTH / 2) * 0.25, hub_y1),
               (cx, spec_y0), color=BLUE, width=4, head=22)

    # Rótulo das setas
    label = "card com dono, prazo e bloqueio"
    label_font = _font(FONT_SANS, 26)
    label_w = label_font.getlength(label) / SCALE
    pill_w, pill_h = label_w + 48, 52
    pill_cx, pill_cy = WIDTH / 2, 270
    _rect(draw,
          (pill_cx - pill_w / 2, pill_cy - pill_h / 2,
           pill_cx + pill_w / 2, pill_cy + pill_h / 2),
          fill=BG, outline=BORDER, width=2, radius=26)
    _text_run(draw, pill_cx, pill_cy, [(label, FONT_SANS, 26, TEXT)])

    # Blocos dos especialistas
    for sx, nome in zip(spec_xs, especialistas):
        _rect(draw, (sx, spec_y0, sx + spec_w, spec_y1),
              fill=SURFACE_2, outline=VIOLET, width=3, radius=18)
        cx = sx + spec_w / 2
        _text_run(draw, cx, spec_y0 + 68, [("Especialista", FONT_MONO, 26, VIOLET)])
        _text_run(draw, cx, spec_y0 + 128, [(nome, FONT_BOLD, 36, TEXT)])

    # ---- Faixas: Estado e Canais ----
    band_y0, band_y1 = 600, 690
    band_w = (WIDTH - 2 * MARGIN - 40) // 2
    band_xs = [MARGIN, MARGIN + band_w + 40]
    bandas = [
        [("Estado:", FONT_SANS, 30, MUTED), (" board Kanban", FONT_BOLD, 30, TEXT)],
        [("Canais:", FONT_SANS, 30, MUTED), (" Slack · Telegram", FONT_BOLD, 30, TEXT)],
    ]
    for bx, segments in zip(band_xs, bandas):
        _rect(draw, (bx, band_y0, bx + band_w, band_y1),
              fill=SURFACE, outline=BORDER, width=2, radius=16)
        _text_run(draw, bx + band_w / 2, (band_y0 + band_y1) / 2, segments)

    # ---- Faixa de rodapé: rotinas agendadas ----
    rot_y0, rot_y1 = 720, 830
    _rect(draw, (MARGIN, rot_y0, WIDTH - MARGIN, rot_y1),
          fill=SURFACE, outline=BORDER, width=2, radius=16)
    _text_run(draw,
               WIDTH / 2, (rot_y0 + rot_y1) / 2,
               [
                   ("Rotinas agendadas:", FONT_SANS, 28, MUTED),
                   (" fechamento diário · standup · varredura técnica · revisão semanal",
                    FONT_SANS, 28, TEXT),
               ])

    # Reduz para o tamanho final (antialiasing) e grava sem metadados variáveis
    final = img.resize((WIDTH, HEIGHT), Image.LANCZOS)
    final.save(out_path, format="PNG", optimize=True)
    return out_path


def main(argv: list[str]) -> int:
    out = Path(argv[1]).resolve() if len(argv) > 1 else DEFAULT_OUT
    path = render(out)
    print(path)
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv))
