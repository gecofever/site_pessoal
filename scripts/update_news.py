"""Coleta semanal das Novidades do site pessoal.

Lê os feeds RSS das fontes acompanhadas, filtra por recência, pontua por
relevância (engenharia de dados, IA e plataforma), garante diversidade de
fontes e grava exatamente 3 itens em `app/data/noticias.json`.

Sem IA e sem scraping de HTML: só RSS, `requests` e stdlib. Isso mantém o
script determinístico, testável e executável no GitHub Actions sem segredo.

Uso:
    python scripts/update_news.py            # coleta e grava
    python scripts/update_news.py --dry-run  # mostra o resultado sem gravar
"""

from __future__ import annotations

import argparse
import json
import os
import re
import sys
import unicodedata
import xml.etree.ElementTree as ET
from datetime import datetime, timedelta, timezone
from email.utils import parsedate_to_datetime
from html import unescape
from pathlib import Path
from typing import Any, Iterable

import requests

# ---------------------------------------------------------------------------
# Fontes
# ---------------------------------------------------------------------------
# `peso` ajusta a preferência editorial da fonte na pontuação.
# InfoQ Brasil foi retirado: o feed oficial responde 200 com RSS vazio e o
# conteúdo do site está parado em 2020. O feed global de AI/ML & Data
# Engineering entra no lugar, com a mesma linha editorial.
FEEDS: list[dict[str, Any]] = [
    {
        "nome": "Databricks",
        "url": "https://www.databricks.com/feed",
        "peso": 1.0,
    },
    {
        "nome": "AWS Big Data",
        "url": "https://aws.amazon.com/blogs/big-data/feed/",
        "peso": 1.0,
    },
    {
        "nome": "AWS Machine Learning",
        "url": "https://aws.amazon.com/blogs/machine-learning/feed/",
        "peso": 0.9,
    },
    {
        "nome": "dbt Labs",
        "url": "https://www.getdbt.com/blog/feed.xml",
        "peso": 1.0,
    },
    {
        "nome": "InfoQ AI/ML",
        "url": "https://feed.infoq.com/ai-ml-data-eng/",
        "peso": 0.9,
    },
    {
        "nome": "Alura",
        "url": "https://blog.alura.com.br/feed/",
        "peso": 0.9,
    },
    {
        "nome": "Towards Data Science",
        "url": "https://towardsdatascience.com/feed",
        "peso": 0.8,
    },
]

ITENS_POR_RODADA = 3
IDADE_MAXIMA_DIAS = 21
TIMEOUT = 25
MODELO_IA = os.environ.get("NVIDIA_MODEL", "poolside/laguna-xs-2.1")
USER_AGENT = (
    "Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 "
    "(KHTML, like Gecko) Chrome/126.0 Safari/537.36"
)

# ---------------------------------------------------------------------------
# Relevância
# ---------------------------------------------------------------------------
# peso 3 = assunto central da página; peso 2 = contexto útil.
KEYWORDS: dict[str, int] = {
    # Engenharia de dados
    "engenharia de dados": 3,
    "data engineering": 3,
    "data engineer": 3,
    "lakehouse": 3,
    "delta lake": 3,
    "apache spark": 3,
    "spark": 3,
    "dbt": 3,
    "airflow": 3,
    "kafka": 3,
    "etl": 3,
    "elt": 3,
    "pipeline": 2,
    "pipeline de dados": 3,
    "data pipeline": 3,
    "iceberg": 3,
    "streaming": 2,
    "data quality": 3,
    "qualidade de dados": 3,
    "governança de dados": 3,
    "data governance": 3,
    "plataforma de dados": 3,
    "data platform": 3,
    "big data": 2,
    "medalhão": 3,
    "medallion": 3,
    "arquitetura de dados": 3,
    "data architecture": 3,
    # IA aplicada
    "ia generativa": 3,
    "generative ai": 3,
    "genai": 3,
    "llm": 3,
    "large language model": 3,
    "rag": 3,
    "agente": 2,
    "agentic": 3,
    "agentes de ia": 3,
    "embedding": 2,
    "vetorial": 2,
    "vector database": 3,
    "machine learning": 2,
    "aprendizado de máquina": 2,
    "mlops": 3,
    "modelo de linguagem": 2,
    # Plataforma / nuvem / BI
    "databricks": 3,
    "snowflake": 3,
    "aws": 1,
    "glue": 2,
    "athena": 2,
    "redshift": 2,
    "emr": 2,
    "s3": 1,
    "azure": 1,
    "fabric": 1,
    "power bi": 2,
    "looker": 2,
    "analytics": 1,
    "python": 1,
    "sql": 1,
    "backend": 1,
    "api": 1,
}

# Títulos que só existem para vender evento/curso não são leitura.
RUIDO = (
    "webinar",
    "register now",
    "join us",
    "office hours",
    "recap:",
    "podcast",
    "presentation:",
    "evento gratuito",
    "inscreva-se",
    "assista",
)

CATEGORIAS: dict[str, tuple[str, ...]] = {
    "Engenharia de Dados": (
        "engenharia de dados",
        "data engineering",
        "spark",
        "lakehouse",
        "delta lake",
        "dbt",
        "airflow",
        "kafka",
        "etl",
        "elt",
        "pipeline",
        "iceberg",
        "streaming",
        "data quality",
        "qualidade de dados",
        "governança",
        "governance",
        "medallion",
        "medalhão",
    ),
    "IA Aplicada": (
        "ia generativa",
        "generative ai",
        "genai",
        "llm",
        "rag",
        "agente",
        "agent",
        "agentic",
        "embedding",
        "vetorial",
        "vector",
        "machine learning",
        "aprendizado de máquina",
        "mlops",
        "modelo",
        "model",
    ),
    "Plataforma": (
        "aws",
        "azure",
        "databricks",
        "snowflake",
        "glue",
        "athena",
        "redshift",
        "emr",
        "s3",
        "cloud",
        "nuvem",
        "kubernetes",
        "docker",
    ),
    "Analytics": (
        "analytics",
        "power bi",
        "looker",
        "bi ",
        "dashboard",
        "métricas",
        "metrics",
    ),
}


# ---------------------------------------------------------------------------
# Helpers
# ---------------------------------------------------------------------------
def _normalizar(texto: str) -> str:
    """Minúsculas, sem acento e sem pontuação — para dedupe e casamento."""
    sem_acento = unicodedata.normalize("NFKD", texto)
    sem_acento = "".join(c for c in sem_acento if not unicodedata.combining(c))
    limpo = re.sub(r"[^a-z0-9 ]+", " ", sem_acento.lower())
    return re.sub(r"\s+", " ", limpo).strip()


def _limpar_html(texto: str) -> str:
    """Remove tags, entidades e espaços repetidos de um resumo RSS."""
    texto = re.sub(r"<[^>]+>", " ", texto or "")
    texto = unescape(texto)
    texto = re.sub(r"\s+", " ", texto).strip()
    return texto


def _resumir(texto: str, limite: int = 240) -> str:
    """Corta o resumo no fim de uma frase próxima do limite."""
    texto = texto.strip()
    if not texto:
        return ""
    if len(texto) <= limite:
        return texto
    corte = texto[:limite]
    fim = max(corte.rfind(". "), corte.rfind("! "), corte.rfind("? "))
    if fim > limite * 0.5:
        return corte[: fim + 1].strip()
    return corte.rsplit(" ", 1)[0].strip() + "…"


def _data_item(item: ET.Element) -> datetime | None:
    """Extrai a data de publicação aceitando RSS, Dublin Core e Atom."""
    candidatos = [
        "pubDate",
        "pubdate",
        "{http://purl.org/dc/elements/1.1/}date",
        "{http://www.w3.org/2005/Atom}published",
        "{http://www.w3.org/2005/Atom}updated",
    ]
    for tag in candidatos:
        valor = (item.findtext(tag) or "").strip()
        if not valor:
            continue
        try:
            dt = parsedate_to_datetime(valor)
        except (TypeError, ValueError):
            try:
                dt = datetime.fromisoformat(valor.replace("Z", "+00:00"))
            except ValueError:
                continue
        if dt.tzinfo is None:
            dt = dt.replace(tzinfo=timezone.utc)
        return dt.astimezone(timezone.utc)
    return None


def _texto_item(item: ET.Element, tags: Iterable[str]) -> str:
    for tag in tags:
        valor = item.findtext(tag)
        if valor and valor.strip():
            return valor
    return ""


def _link_item(item: ET.Element) -> str:
    link = (item.findtext("link") or "").strip()
    if link:
        return link
    atom = item.find("{http://www.w3.org/2005/Atom}link")
    if atom is not None:
        return (atom.get("href") or "").strip()
    guid = (item.findtext("guid") or "").strip()
    return guid if guid.startswith("http") else ""


def _score(titulo: str, resumo: str, peso_fonte: float, idade_dias: float) -> int:
    alvo = _normalizar(f"{titulo} {resumo}")
    pontos = 0
    for termo, peso in KEYWORDS.items():
        if termo in alvo:
            pontos += peso
    pontos = int(pontos * peso_fonte)
    # Até 14 dias de bônus, decaindo 0.5 por dia de idade.
    pontos += int(max(0.0, 14 - idade_dias) * 0.5)
    return pontos


def _categoria(titulo: str, resumo: str, padrao: str) -> str:
    alvo = _normalizar(f"{titulo} {resumo}")
    melhor, melhor_hits = padrao, 0
    for nome, termos in CATEGORIAS.items():
        hits = sum(1 for termo in termos if termo in alvo)
        if hits > melhor_hits:
            melhor, melhor_hits = nome, hits
    return melhor


# ---------------------------------------------------------------------------
# Coleta
# ---------------------------------------------------------------------------
def coletar_feed(feed: dict[str, Any], agora: datetime) -> list[dict[str, Any]]:
    """Baixa e normaliza um feed. Falha de rede não interrompe a rodada."""
    try:
        resposta = requests.get(
            feed["url"],
            headers={"User-Agent": USER_AGENT, "Accept": "application/rss+xml, application/xml"},
            timeout=TIMEOUT,
        )
        resposta.raise_for_status()
        raiz = ET.fromstring(resposta.content)
    except (requests.RequestException, ET.ParseError) as erro:
        print(f"[aviso] {feed['nome']}: {type(erro).__name__}: {erro}", file=sys.stderr)
        return []

    itens: list[dict[str, Any]] = []
    for item in raiz.findall(".//item") or raiz.findall(".//{http://www.w3.org/2005/Atom}entry"):
        titulo = _limpar_html(_texto_item(item, ("title", "{http://www.w3.org/2005/Atom}title")))
        link = _link_item(item)
        if not titulo or not link:
            continue
        if any(ruido in titulo.lower() for ruido in RUIDO):
            continue

        publicado = _data_item(item)
        if publicado is None:
            # Sem data não há como provar recência; fica fora.
            continue
        idade = (agora - publicado).total_seconds() / 86400
        if idade < -1 or idade > IDADE_MAXIMA_DIAS:
            continue

        resumo = _limpar_html(
            _texto_item(
                item,
                (
                    "description",
                    "{http://www.w3.org/2005/Atom}summary",
                    "{http://purl.org/rss/1.0/modules/content/}encoded",
                ),
            )
        )
        # Muitos feeds repetem o título no começo da descrição.
        if resumo.lower().startswith(titulo.lower()):
            resumo = resumo[len(titulo) :].lstrip(" .:-—")

        item_normalizado = {
            "titulo": titulo,
            "link": link.split("?utm_")[0],
            "descricao": _resumir(resumo),
            "data": publicado.strftime("%d/%m/%Y"),
            "categoria": _categoria(titulo, resumo, "Engenharia de Dados"),
            "fonte": feed["nome"],
            "_publicado": publicado,
            "_score": _score(titulo, resumo, feed["peso"], idade),
        }
        itens.append(item_normalizado)

    print(f"[ok] {feed['nome']}: {len(itens)} itens recentes")
    return itens


def selecionar(
    itens: list[dict[str, Any]],
    limite: int = ITENS_POR_RODADA,
    fontes_anteriores: set[str] | None = None,
) -> list[dict[str, Any]]:
    """Top N por score, com no máximo um item por fonte e sem título repetido.

    Fontes que já ocuparam a rodada anterior recebem uma penalidade pequena,
    para o mesmo blog não dominar todas as semanas.
    """
    fontes_anteriores = fontes_anteriores or set()
    for item in itens:
        if item["fonte"] in fontes_anteriores:
            item["_score"] -= 4

    ordenados = sorted(itens, key=lambda i: (i["_score"], i["_publicado"]), reverse=True)
    escolhidos: list[dict[str, Any]] = []
    fontes: set[str] = set()
    titulos: set[str] = set()

    for item in ordenados:
        chave = _normalizar(item["titulo"])
        if item["fonte"] in fontes or chave in titulos:
            continue
        escolhidos.append(item)
        fontes.add(item["fonte"])
        titulos.add(chave)
        if len(escolhidos) == limite:
            break

    # Rodada magra: completa com o melhor que sobrou, ignorando diversidade.
    if len(escolhidos) < limite:
        for item in ordenados:
            chave = _normalizar(item["titulo"])
            if chave in titulos:
                continue
            escolhidos.append(item)
            titulos.add(chave)
            if len(escolhidos) == limite:
                break

    return escolhidos


def traduzir(noticias: list[dict[str, Any]]) -> None:
    """Reescreve títulos e resumos em pt-BR com NVIDIA NIM.

    Sem `NVIDIA_API_KEY` (ou em caso de falha), mantém o texto original do
    feed: a página continua correta, só que em inglês. É curadoria, não
    tradução literal — o modelo condensa em uma frase de até 200 caracteres.
    """
    chave = os.environ.get("NVIDIA_API_KEY", "").strip()
    if not chave:
        print("[info] NVIDIA_API_KEY ausente: textos originais mantidos")
        return
    if not noticias:
        return

    entrada = [
        {"i": idx, "titulo": n["titulo"], "resumo": n["descricao"]}
        for idx, n in enumerate(noticias)
    ]
    instrucao = (
        "Você é editor de um portfólio brasileiro de engenharia de dados. "
        "Reescreva cada item em português do Brasil. O título NUNCA pode ficar "
        "em inglês: traduza tudo, mantendo apenas nomes próprios de produtos e "
        "siglas (Apache Spark, Amazon EMR Serverless, AWS Glue ETL, Databricks, "
        "RAG, LLM). O resumo deve ter no máximo 200 caracteres, ser factual e "
        "não repetir o título. Responda SOMENTE JSON no formato "
        '[{"i":0,"titulo":"...","resumo":"..."}], na mesma ordem da entrada.'
    )
    try:
        resposta = requests.post(
            "https://integrate.api.nvidia.com/v1/chat/completions",
            headers={"Authorization": f"Bearer {chave}", "Accept": "application/json"},
            json={
                "model": MODELO_IA,
                "messages": [
                    {"role": "system", "content": instrucao},
                    {"role": "user", "content": json.dumps(entrada, ensure_ascii=False)},
                ],
                "temperature": 0.0,
                "max_tokens": 800,
            },
            timeout=60,
        )
        resposta.raise_for_status()
        conteudo = resposta.json()["choices"][0]["message"].get("content") or ""
        bloco = re.search(r"\[.*\]", conteudo, re.S)
        if not bloco:
            raise ValueError("resposta sem array JSON")
        traducoes = json.loads(bloco.group(0))
    except (requests.RequestException, KeyError, IndexError, ValueError) as erro:
        print(f"[aviso] tradução indisponível ({type(erro).__name__}): {erro}", file=sys.stderr)
        return

    for traducao in traducoes:
        try:
            item = noticias[int(traducao["i"])]
        except (KeyError, IndexError, TypeError, ValueError):
            continue
        titulo = (traducao.get("titulo") or "").strip()
        resumo = (traducao.get("resumo") or "").strip()
        if not titulo or not resumo:
            continue
        item["titulo_original"] = item["titulo"]
        item["titulo"] = _resumir(titulo, 120)
        item["descricao"] = _resumir(resumo, 240)
    print(f"[ok] textos traduzidos com {MODELO_IA}")


def _fontes_da_rodada_anterior(destino: Path, idade_minima_dias: float = 6.0) -> set[str]:
    """Fontes da rodada anterior, só se ela já tem uma semana.

    Evita que duas execuções seguidas no mesmo dia fiquem trocando a seleção.
    """
    try:
        anterior = json.loads(destino.read_text(encoding="utf-8"))
    except (FileNotFoundError, json.JSONDecodeError):
        return set()
    try:
        quando = datetime.strptime(anterior["ultima_atualizacao"], "%Y-%m-%d %H:%M:%S")
        quando = quando.replace(tzinfo=timezone(timedelta(hours=-3)))
    except (KeyError, ValueError):
        return set()
    if (datetime.now(timezone.utc) - quando).total_seconds() / 86400 < idade_minima_dias:
        return set()
    return {n.get("fonte", "") for n in anterior.get("noticias", []) if n.get("fonte")}


def coletar(agora: datetime | None = None, fontes_anteriores: set[str] | None = None) -> dict[str, Any]:
    agora = agora or datetime.now(timezone.utc)
    itens: list[dict[str, Any]] = []
    for feed in FEEDS:
        itens.extend(coletar_feed(feed, agora))

    escolhidos = selecionar(itens, fontes_anteriores=fontes_anteriores)
    noticias = [
        {k: v for k, v in item.items() if not k.startswith("_")} for item in escolhidos
    ]
    traduzir(noticias)
    return {
        "ultima_atualizacao": agora.astimezone(timezone(timedelta(hours=-3))).strftime(
            "%Y-%m-%d %H:%M:%S"
        ),
        "noticias": noticias,
    }


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Coleta semanal das Novidades.")
    parser.add_argument("--dry-run", action="store_true", help="não grava o JSON")
    args = parser.parse_args(argv)

    destino = Path(__file__).resolve().parents[1] / "app" / "data" / "noticias.json"
    resultado = coletar(fontes_anteriores=_fontes_da_rodada_anterior(destino))

    if not resultado["noticias"]:
        print("[erro] nenhuma notícia recente encontrada; JSON preservado.", file=sys.stderr)
        return 1

    if args.dry_run:
        print(json.dumps(resultado, ensure_ascii=False, indent=2))
        return 0

    anteriores = _fontes_da_rodada_anterior(destino)
    anterior_json = {}
    try:
        anterior_json = json.loads(destino.read_text(encoding="utf-8"))
    except (FileNotFoundError, json.JSONDecodeError):
        pass
    if [n.get("link") for n in anterior_json.get("noticias", [])] == [
        n["link"] for n in resultado["noticias"]
    ]:
        print("[info] mesmas notícias da rodada anterior; JSON preservado")
        return 0

    destino.write_text(json.dumps(resultado, ensure_ascii=False, indent=4) + "\n", encoding="utf-8")
    print(f"[ok] {len(resultado['noticias'])} notícias gravadas em {destino}")
    for noticia in resultado["noticias"]:
        print(f"  - [{noticia['fonte']}] {noticia['titulo']}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
