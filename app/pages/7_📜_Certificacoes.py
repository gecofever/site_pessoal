import streamlit as st

st.set_page_config(page_title="Certificações | Germano Nascimento", page_icon="📜", layout="wide")

st.title("📜 Certificações")
st.markdown("---")

col1, col2 = st.columns([1, 2])

with col1:
    # A generic Databricks badge placeholder
    st.markdown("""
    <div style="background: white; border-radius: 10px; padding: 20px; text-align: center;">
        <img src="https://upload.wikimedia.org/wikipedia/commons/6/63/Databricks_Logo.png" width="100%">
    </div>
    """, unsafe_allow_html=True)

with col2:
    st.subheader("Databricks Certified Data Engineer Associate")
    st.info("🎯 Status: Em Planejamento / Preparação (Previsão Novembro/2026)")
    st.write("""
    Focado na construção de arquiteturas modernas de dados, governança corporativa e construção de pipelines otimizados utilizando:
    - **Apache Spark** (PySpark)
    - **Delta Lake** e Arquitetura Medalhão
    - **Databricks SQL** e Unity Catalog
    """)

st.divider()

col1, col2 = st.columns([1, 2])

with col1:
    st.markdown("""
    <div style="background: white; border-radius: 10px; padding: 20px; text-align: center;">
        <img src="app/assets/dp-900.JPG" width="100%">
    </div>
    """, unsafe_allow_html=True)

with col2:
    st.subheader("Microsoft Certified: Azure Data Fundamentals (DP-900)")
    st.success("✅ Status: Concluída")
    st.write("""
    Certificação que valida os conhecimentos fundamentais em conceitos de dados e como eles são implementados usando os serviços de dados da Microsoft Azure, incluindo:
    - **Conceitos de dados** relacionais e não relacionais
    - **Trabalho com dados** analíticos e de transações
    - **Serviços de dados** do Azure (SQL Database, Cosmos DB, Synapse Analytics)
    """)

st.divider()
st.caption("Novas certificações e conquistas serão adicionadas aqui.")
