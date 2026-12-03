"""Testes do coletor de Novidades — sem rede."""

import json
import sys
import xml.etree.ElementTree as ET
from datetime import datetime, timedelta, timezone
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "scripts"))

import update_news as un  # noqa: E402

RSS_FIXTURE = """<?xml version="1.0" encoding="UTF-8"?>
<rss version="2.0">
  <channel>
    <title>Blog de teste</title>
    <item>
      <title>Lakehouse com Delta Lake na prática</title>
      <link>https://exemplo.com/lakehouse?utm_source=rss</link>
      <pubDate>{recente}</pubDate>
      <description>Como estruturar um pipeline de dados com Delta Lake.</description>
    </item>
    <item>
      <title>Apache Spark 5 anunciado</title>
      <link>https://exemplo.com/spark</link>
      <pubDate>{recente}</pubDate>
      <description>Lakehouse com Spark e Delta Lake em produção.</description>
    </item>
    <item>
      <title>Notícia velha sobre Spark</title>
      <link>https://exemplo.com/velha</link>
      <pubDate>Mon, 01 Jan 2024 10:00:00 GMT</pubDate>
      <description>Fora da janela de recência.</description>
    </item>
    <item>
      <title>Webinar: Spark na prática</title>
      <link>https://exemplo.com/webinar</link>
      <pubDate>{recente}</pubDate>
      <description>Registre-se agora.</description>
    </item>
  </channel>
</rss>
"""


def _rss(recente: str) -> bytes:
    return RSS_FIXTURE.format(recente=recente).encode("utf-8")


class _Resposta:
    def __init__(self, conteudo: bytes):
        self.content = conteudo

    def raise_for_status(self) -> None:
        return None


def test_normalizar_remove_acento_e_pontuacao():
    assert un._normalizar("Governança de Dados: guia!") == "governanca de dados guia"


def test_resumir_respeita_limite():
    texto = "Frase curta. " * 40
    resumo = un._resumir(texto, 60)
    assert len(resumo) <= 61
    assert resumo.endswith(".")


def test_data_item_aceita_rss_dc_e_atom():
    bruto = (
        "<item><pubDate>Tue, 02 Dec 2026 12:00:00 GMT</pubDate></item>"
        '<item xmlns:dc="http://purl.org/dc/elements/1.1/">'
        "<dc:date>2026-12-01T10:00:00Z</dc:date></item>"
        '<entry xmlns="http://www.w3.org/2005/Atom">'
        "<updated>2026-11-30T08:00:00Z</updated></entry>"
    )
    raiz = ET.fromstring(f"<raiz>{bruto}</raiz>")
    datas = [un._data_item(el) for el in raiz]
    assert [d.strftime("%Y-%m-%d") for d in datas] == ["2026-12-02", "2026-12-01", "2026-11-30"]
    assert all(d.tzinfo is not None for d in datas)


def test_coletar_feed_filtra_antigos_e_ruido(monkeypatch):
    agora = datetime(2026, 12, 3, 12, tzinfo=timezone.utc)
    feed = {"nome": "Teste", "url": "https://exemplo.com/feed", "peso": 1.0}
    monkeypatch.setattr(
        un.requests,
        "get",
        lambda *a, **k: _Resposta(_rss("Wed, 02 Dec 2026 09:00:00 GMT")),
    )
    itens = un.coletar_feed(feed, agora)

    titulos = [i["titulo"] for i in itens]
    assert "Lakehouse com Delta Lake na prática" in titulos
    assert "Notícia velha sobre Spark" not in titulos  # 2024, fora da janela
    assert "Webinar: Spark na prática" not in titulos  # ruído
    assert all(i["link"].startswith("https://exemplo.com/") for i in itens)
    assert "?utm_" not in itens[0]["link"]


def test_coletar_feed_nao_quebra_com_feed_fora_do_ar(monkeypatch):
    def explodir(*a, **k):
        raise un.requests.ConnectionError("sem rede")

    monkeypatch.setattr(un.requests, "get", explodir)
    assert un.coletar_feed({"nome": "X", "url": "https://x/feed", "peso": 1}, datetime.now(timezone.utc)) == []


def _item(fonte: str, titulo: str, score: int, dia: int) -> dict:
    return {
        "titulo": titulo,
        "link": f"https://exemplo.com/{titulo}",
        "descricao": "",
        "data": f"{dia:02d}/12/2026",
        "categoria": "Engenharia de Dados",
        "fonte": fonte,
        "_publicado": datetime(2026, 12, dia, tzinfo=timezone.utc),
        "_score": score,
    }


def test_selecionar_limita_um_item_por_fonte():
    itens = [
        _item("A", "a1", 20, 3),
        _item("A", "a2", 19, 2),
        _item("B", "b1", 10, 3),
        _item("C", "c1", 9, 2),
    ]
    escolhidos = un.selecionar(itens, limite=3)
    assert [i["titulo"] for i in escolhidos] == ["a1", "b1", "c1"]


def test_selecionar_dedupe_titulo_repetido():
    itens = [
        _item("A", "Mesma Notícia", 20, 3),
        _item("B", "mesma noticia!", 15, 3),
        _item("C", "Outra", 5, 3),
    ]
    escolhidos = un.selecionar(itens, limite=2)
    assert len(escolhidos) == 2
    assert {i["fonte"] for i in escolhidos} == {"A", "C"}


def test_selecionar_penaliza_fontes_da_rodada_anterior():
    itens = [_item("A", "a1", 12, 3), _item("B", "b1", 10, 3)]
    assert [i["fonte"] for i in un.selecionar(itens, limite=1, fontes_anteriores={"A"})] == ["B"]


def test_selecionar_completa_quando_falta_diversidade():
    itens = [_item("A", "a1", 20, 3), _item("A", "a2", 19, 2)]
    assert len(un.selecionar(itens, limite=2)) == 2


def test_traduzir_sem_chave_preserva_texto(monkeypatch):
    monkeypatch.delenv("NVIDIA_API_KEY", raising=False)
    noticias = [{"titulo": "Original", "descricao": "Resumo original"}]
    un.traduzir(noticias)
    assert noticias[0]["titulo"] == "Original"


def test_traduzir_aplica_json_do_modelo(monkeypatch):
    monkeypatch.setenv("NVIDIA_API_KEY", "fake")
    resposta = {
        "choices": [
            {
                "message": {
                    "content": json.dumps(
                        [{"i": 0, "titulo": "Título em português", "resumo": "Resumo em português."}]
                    )
                }
            }
        ]
    }

    class _Post:
        def raise_for_status(self):
            return None

        def json(self):
            return resposta

    monkeypatch.setattr(un.requests, "post", lambda *a, **k: _Post())
    noticias = [{"titulo": "English title", "descricao": "English summary"}]
    un.traduzir(noticias)
    assert noticias[0]["titulo"] == "Título em português"
    assert noticias[0]["descricao"] == "Resumo em português."
    assert noticias[0]["titulo_original"] == "English title"


def test_traduzir_ignora_resposta_invalida(monkeypatch):
    monkeypatch.setenv("NVIDIA_API_KEY", "fake")

    class _Post:
        def raise_for_status(self):
            return None

        def json(self):
            return {"choices": [{"message": {"content": "não é json"}}]}

    monkeypatch.setattr(un.requests, "post", lambda *a, **k: _Post())
    noticias = [{"titulo": "English title", "descricao": "English summary"}]
    un.traduzir(noticias)
    assert noticias[0]["titulo"] == "English title"


def test_fontes_anteriores_ignoradas_se_rodada_e_recente(tmp_path):
    destino = tmp_path / "noticias.json"
    recente = datetime.now(timezone.utc).astimezone(timezone(timedelta(hours=-3)))
    destino.write_text(
        json.dumps(
            {
                "ultima_atualizacao": recente.strftime("%Y-%m-%d %H:%M:%S"),
                "noticias": [{"fonte": "Databricks"}],
            }
        ),
        encoding="utf-8",
    )
    assert un._fontes_da_rodada_anterior(destino) == set()
    antigo = recente - timedelta(days=8)
    destino.write_text(
        json.dumps(
            {
                "ultima_atualizacao": antigo.strftime("%Y-%m-%d %H:%M:%S"),
                "noticias": [{"fonte": "Databricks"}],
            }
        ),
        encoding="utf-8",
    )
    assert un._fontes_da_rodada_anterior(destino) == {"Databricks"}
