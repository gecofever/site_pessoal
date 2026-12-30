"""Projetos — Germano Nascimento."""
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
    page_header,
    section,
    setup_page,
)

setup_page("Projetos | Germano Nascimento")


# ---------------------------------------------------------------------------
# Header
# ---------------------------------------------------------------------------
page_header(
    "PROJETOS",
    "O que eu construí e o que está em produção",
    "Projeto aqui significa sistema rodando: com usuário, dado real e deploy.",
)


# ---------------------------------------------------------------------------
# CORA — destaque principal
# ---------------------------------------------------------------------------
with st.container(border=True):
    col_img, col_text = st.columns([1.15, 1])

    with col_img:
        st.image(asset("projetos", "cora.png"), width="stretch")

    with col_text:
        badge("EM PRODUÇÃO", kind="green")
        st.markdown("### CORA Finanças")
        st.markdown(
            "SaaS de análise de investimentos em renda fixa: do relatório da corretora "
            "à recomendação assistida por IA."
        )
        st.markdown(
            """
            - Assinaturas com Mercado Pago: checkout, webhook idempotente e liberação de acesso
            - Análise assistida por IA com fallback entre provedores (NVIDIA NIM, Groq, Anthropic, OpenAI)
            - Django REST + React/Tailwind em VPS com Docker, Nginx e PostgreSQL
            """
        )
        chips(["Django REST", "React", "Tailwind", "PostgreSQL", "Docker", "Nginx", "Mercado Pago", "NVIDIA NIM"])
        st.link_button("Abrir corafinancas.com.br", "https://corafinancas.com.br", type="primary")


# ---------------------------------------------------------------------------
# ENGENHARIA DE DADOS
# ---------------------------------------------------------------------------
section("ENGENHARIA DE DADOS")

col1, col2 = st.columns(2)

with col1:
    with st.container(border=True):
        st.image(asset("projetos", "sgi.jpg"), width="stretch")
        badge("PROJETO INTERNO")
        st.markdown("### SGI — Sistema de Gestão de Insumos")
        st.markdown(
            "Sistema interno para registrar, consultar e centralizar os insumos do acabamento "
            "fabril, no lugar de planilhas dispersas."
        )
        st.markdown("**Impacto:** Rastreabilidade e base confiável para análise de consumo.")
        chips(["Python", "Streamlit", "PostgreSQL", "SQL"])

with col2:
    with st.container(border=True):
        st.image(asset("projetos", "pipeline-medalhao.jpg"), width="stretch")
        badge("ESTUDO")
        st.markdown("### Pipeline End-to-End — Arquitetura Medalhão")
        st.markdown(
            "Fluxo automatizado para o mercado imobiliário de São Paulo: ingestão, tratamento "
            "e camada analítica."
        )
        with st.expander("Ver arquitetura"):
            st.markdown(
                """
                - **Bronze:** ingestão de CSVs via Airflow para o PostgreSQL
                - **Silver:** limpeza, padronização e tratamento de datas
                - **Gold:** OBT via joins para analytics
                - **Analytics:** dashboard em Streamlit
                - **Desafios:** VPS Linux, conflitos de Docker, SQLAlchemy 1.4/2.0 e Python 3.12
                """
            )
        chips(["Airflow", "PostgreSQL", "Pandas", "SQLAlchemy", "Streamlit", "Plotly", "Docker"])


# ---------------------------------------------------------------------------
# Mais projetos de engenharia
# ---------------------------------------------------------------------------
col3, col4 = st.columns(2)

with col3:
    with st.container(border=True):
        st.image(asset("projetos", "desafio-etl.jpg"), width="stretch")
        badge("ESTUDO")
        st.markdown("### Desafio de performance — 100 milhões de linhas")
        st.markdown(
            "Comparação de motores de processamento sobre o mesmo arquivo de 100 milhões de linhas."
        )
        st.markdown(
            """
            **Resultados:**
            - DuckDB: 45,83 s
            - Pandas: 111,64 s
            - Python: 265,57 s
            """
        )
        with st.expander("Ver detalhes"):
            st.markdown(
                """
                - Databricks (Spark, Free Edition) não concluiu as 100M; reduzido a 30M (~7 min)
                - Teste extremo: DuckDB processou 1 bilhão de linhas em 453,73 s (~7,5 min)
                """
            )
        chips(["DuckDB", "Pandas", "PySpark", "Databricks"])


# ---------------------------------------------------------------------------
# IA APLICADA
# ---------------------------------------------------------------------------
section("IA APLICADA")

# Time de agentes autônomos — destaque da seção (layout largo, como o CORA)
with st.container(border=True):
    col_agentes_img, col_agentes_text = st.columns([1.15, 1])

    with col_agentes_img:
        st.image(asset("projetos", "agentes.png"), width="stretch")

    with col_agentes_text:
        badge("EM PRODUÇÃO", kind="green")
        st.markdown("### Time de agentes autônomos")
        st.markdown(
            "Sistema multiagente em operação: um hub delega, três especialistas executam e reportam"
        )
        st.markdown(
            """
            - Quatro agentes com perfil próprio — memória, skills, rotinas e credenciais isoladas
            - Orquestração hub-and-fan-out: só o hub abre frente e distribui; especialista não decide escopo
            - Estado fora da conversa: cada entrega mora num card de Kanban, com dono, prazo e bloqueio declarados
            """
        )
        with st.expander("Ver arquitetura"):
            st.markdown(
                """
                - Protocolo de fala fixo (dono / entrega / bloqueio / próximo passo), uma thread por tarefa
                - Rotinas agendadas: fechamento diário, standup, varredura técnica e revisão semanal
                - Gateway único multiplexado servindo os quatro perfis; aprovação humana por etapa (plano, escopo, execução)
                - Stack: Hermes como runtime de agentes, Slack e Telegram como canais, Notion e Kanban em SQLite como estado, cron e systemd na operação
                """
            )
        chips(["Hermes", "Python", "LLM", "Multiagente", "Slack", "Telegram", "Notion", "Kanban", "Cron"])


col5, col6 = st.columns(2)

with col5:
    with st.container(border=True):
        st.image(asset("projetos", "analista-b3.png"), width="stretch")
        badge("ESTUDO")
        st.markdown("### Analista B3")
        st.markdown(
            "Agente que consolida sinais semanais de múltiplos ativos e entrega relatório com "
            "entrada, alvo e stop para swing trade."
        )
        chips(["Python", "LLM", "APIs de mercado", "Automação"])

with col6:
    with st.container(border=True):
        st.image(asset("projetos", "intelinutri.jpg"), width="stretch")
        badge("EM DESENVOLVIMENTO", kind="violet")
        st.markdown("### InteliNutri")
        st.markdown(
            "Agente conversacional que registra refeições, acompanha comportamento e ajusta "
            "a orientação a cada ciclo."
        )
        chips(["Python", "LLM", "Agente conversacional"])


# ---------------------------------------------------------------------------
# EM BREVE
# ---------------------------------------------------------------------------
section("EM BREVE")

col7, col8 = st.columns(2)

with col7:
    st.markdown(
        """
        <div class="dashed-card">
            <h3>Próximo projeto</h3>
            <p>Espaço reservado para os projetos em construção — IA aplicada e engenharia de dados.</p>
        </div>
        """,
        unsafe_allow_html=True,
    )

with col8:
    st.markdown(
        """
        <div class="dashed-card">
            <h3>Próximo projeto</h3>
            <p>Espaço reservado para os projetos em construção — IA aplicada e engenharia de dados.</p>
        </div>
        """,
        unsafe_allow_html=True,
    )


# ---------------------------------------------------------------------------
# Rodapé
# ---------------------------------------------------------------------------
footer()
