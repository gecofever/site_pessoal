"""Testes de contrato para o CSS global.

Verifica que _CSS é um único bloco <style>...</style> sem <link> antes,
para evitar que o CommonMark quebre o bloco HTML em linhas em branco.
"""
from __future__ import annotations

import sys
from pathlib import Path

# Garante que app/ esteja no sys.path para importar ui.theme
APP_DIR = str(Path(__file__).resolve().parent.parent / "app")
if APP_DIR not in sys.path:
    sys.path.insert(0, APP_DIR)

import ui.theme as theme


def test_css_starts_with_style():
    assert theme._CSS.strip().startswith("<style>")


def test_css_ends_with_style():
    assert theme._CSS.strip().endswith("</style>")


def test_css_no_link_tag():
    assert "<link" not in theme._CSS


def test_css_has_import():
    assert "@import" in theme._CSS
