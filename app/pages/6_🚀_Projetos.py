import streamlit as st

st.set_page_config(page_title="Projetos | Germano Nascimento", page_icon="🚀", layout="wide")

st.title("🚀 Projetos em Destaque")
st.markdown("---")

st.markdown("""
<style>
    .tech-tag {
        display: inline-block;
        padding: 2px 8px;
        border-radius: 4px;
        font-size: 0.75rem;
        background-color: #2c3e50;
        color: #ecf0f1;
        margin-right: 4px;
        margin-bottom: 4px;
    }
</style>
""", unsafe_allow_html=True)

st.header("⚙️ Data Engineer")
de_col1, de_col2 = st.columns(2)

with de_col1:
    with st.container(border=True):
        st.image(".llm/sgi.jpg", width=120)
        st.subheader("Sistema SGI (Gerenciamento de Insumos)")
        st.markdown("**Problema:** Baixa rastreabilidade e falta de informações sobre os insumos no setor de acabamento fabril.")
        st.markdown("**Solução:** Desenvolvimento completo de um sistema interno inteligente (SGI), permitindo registros detalhados, consultas rápidas e centralização da informação.")
        st.markdown("**Impacto:** Melhoria na rastreabilidade, prevenção de desperdícios e criação de um ambiente controlado para análises.")
        st.markdown("**Tecnologias:**")
        st.markdown('<span class="tech-tag">Python</span><span class="tech-tag">SQL</span><span class="tech-tag">Streamlit</span><span class="tech-tag">PostgreSQL</span>', unsafe_allow_html=True)

    with st.container(border=True):
        st.image(".llm/airflow_vps.jpg", width=120)
        st.subheader("Pipeline End-to-End: Arquitetura Medalhão")
        st.markdown(
            "Ecossistema completo de Engenharia de Dados para análise do mercado imobiliário de SP. "
            "Criação de um fluxo automatizado, resiliente e escalável."
        )
        st.markdown("""
        **🛠️ Stack:**
        - Apache Airflow, Python, PostgreSQL, Pandas & SQLAlchemy, Streamlit & Plotly
        """)
        with st.expander("Ver Mais Detalhes"):
            st.markdown("""
            **🏗️ O Fluxo (Arquitetura Medalhão):**
            - **Bronze:** Ingestão de CSVs via Airflow DAG para o Postgres.
            - **Silver:** Data Cleaning, padronização e tratamento de datas.
            - **Gold:** Criação de OBT (One Big Table) via Joins para Analytics.
            - **Analytics:** Dashboard interativo no Streamlit.
            
            **💡 Principais desafios superados:**
            - Configuração em VPS Linux e resolução de conflitos Docker.
            - Gestão de dependências (SQLAlchemy 1.4/2.0 e Python 3.12).
            - Autenticação local segura (PG_HBA).
            """)

with de_col2:
    with st.container(border=True):
        st.image(".llm/desafio_etl.jpg", width=120)
        st.subheader("Desafio de Performance em ETL")
        st.markdown("**Quem processa mais rápido 100 milhões de linhas?**")
        st.markdown(
            "Experimento comparando performance de pipelines de dados. "
            "Processamento de um file com 100M de linhas."
        )
        st.markdown("""
        **🏁 Resultados (100 Milhões):**
        - 🥇 **DuckDB** — 45.83 s
        - 🥈 **Pandas** — 111.64 s
        - 🥉 **Python** — 265.57 s
        """)
        with st.expander("Ver Mais Detalhes"):
            st.markdown("""
            ⚠️ Databricks (Spark – Free Edition) não completou as 100M de linhas, reduzido para 30M (~7 min).
            
            **Teste Extremo no DuckDB (1 BILHÃO de linhas):**
            ⏱️ **Resultado:** 453.73 segundos (~7,5 minutos).
            """)

st.markdown("---")
st.header("🧠 IA Engineer")
ia_col1, ia_col2 = st.columns(2)

with ia_col1:
    with st.container(border=True):
        st.image(".llm/analista_b3.png", width=120)
        st.subheader("Analista B3")
        st.markdown(
            "Agente capaz de analisar ativos e gerar relatórios estruturados para operações de Swing Trade."
        )
        st.markdown("""
        **Capacidades:**
        - ✔ Analisar múltiplos ativos simultaneamente
        - ✔ Identificar tendências e pontos de entrada/alvo/stop
        - ✔ Processar + de 100 sinais por semana
        """)
        with st.expander("Ver Mais Detalhes"):
            st.markdown("""
            O agente consolida sinais semanais e entrega um relatório direto ao ponto, facilitando a decisão como um “analista digital”.
            
            Projeto envolveu fortemente:
            - Engenharia de dados e regras de negócio
            - Automação de análises
            - Transformação de dados em produto
            """)

with ia_col2:
    with st.container(border=True):
        st.image(".llm/intelinutri.jpg", width=120)
        st.subheader("InteliNutri")
        st.markdown(
            "Agente de IA capaz de armazenar refeições, interagir e auxiliar eficientemente."
        )
        st.markdown("""
        Foco total em testes, refinamentos e análise comportamental. A cada ciclo o agente interpreta melhor o usuário.
        
        A meta é transformar a forma como entregamos suporte e orientação personalizada com IA avançada.
        """)

    with st.container(border=True):
        st.image(".llm/cora_pessoal.png", width=120)
        st.subheader("CORA - Assistente Financeiro Pessoal")
        st.markdown(
            "Assistente financeiro inteligente com IA para controle financeiro pessoal completo."
        )
        st.markdown("""
        **Funcionalidades:**
        - ✔ Controle de gastos pessoais
        - ✔ Lembrete de pagamentos agendados
        - ✔ Análise de investimentos em renda fixa
        - ✔ Alerta de gastos pessoais
        - ✔ Acompanhamento de aplicações
        - ✔ Análise assistida por inteligência artificial
        """)
        st.markdown("""
        **🛠️ Stack:**
        - Python, Django, React, Tailwind, PostgreSQL, API REST
        """)
