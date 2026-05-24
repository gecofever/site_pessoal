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
    st.info("🎯 Status: Em Planejamento / Preparação (Previsão Agosto/2026)")
    st.write("""
    Focado na construção de arquiteturas modernas de dados, governança corporativa e construção de pipelines otimizados utilizando:
    - **Apache Spark** (PySpark)
    - **Delta Lake** e Arquitetura Medalhão
    - **Databricks SQL** e Unity Catalog
    """)

st.divider()
st.caption("Novas certificações e conquistas serão adicionadas aqui.")
