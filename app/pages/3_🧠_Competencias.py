import streamlit as st

st.set_page_config(page_title="Competências | Germano Nascimento", page_icon="🧠", layout="wide")

st.title("🧠 Competências")
st.markdown("---")

st.markdown("""
<style>
    .category-card {
        background: linear-gradient(145deg, #131720, #0d1117);
        border: 1px solid #2d3b5e;
        border-radius: 12px;
        padding: 25px;
        box-shadow: 0 6px 16px rgba(0,0,0,0.4);
        height: 100%;
        margin-bottom: 20px;
    }
    .category-header {
        font-size: 1.4rem;
        font-weight: 700;
        margin-bottom: 20px;
        color: #ffffff;
        border-bottom: 1px solid rgba(255, 255, 255, 0.1);
        padding-bottom: 10px;
    }
    .skill-tag {
        display: inline-flex;
        align-items: center;
        padding: 8px 14px;
        margin: 5px 5px 10px 0;
        border-radius: 6px;
        font-size: 0.9rem;
        font-weight: 600;
        background-color: #1a1e2f;
        border: 1px solid #30363d;
        color: #e0e0e0;
        transition: all 0.3s ease;
    }
    .skill-tag:hover {
        transform: translateY(-2px);
        box-shadow: 0 4px 8px rgba(0,0,0,0.5);
        filter: brightness(1.1);
    }
    .skill-tag.lang { border-left: 4px solid #4A90E2; }
    .skill-tag.tool { border-left: 4px solid #8E44AD; }
    .skill-tag.concept { border-left: 4px solid #27AE60; }
</style>
""", unsafe_allow_html=True)

col1, col2, col3 = st.columns(3)

with col1:
    st.markdown("""
    <div class="category-card">
        <div class="category-header">💻 Linguagens</div>
        <div class="skill-tag lang">Python</div>
        <div class="skill-tag lang">SQL</div>
    </div>
    """, unsafe_allow_html=True)
    
with col2:
    st.markdown("""
    <div class="category-card">
        <div class="category-header">🛠️ Ferramentas</div>
        <div class="skill-tag tool">Databricks</div>
        <div class="skill-tag tool">Airflow</div>
        <div class="skill-tag tool">Docker</div>
        <div class="skill-tag tool">Streamlit</div>
        <div class="skill-tag tool">Git</div>
        <div class="skill-tag tool">Pandas</div>
        <div class="skill-tag tool">N8N</div>
        <div class="skill-tag tool">Excel</div>
    </div>
    """, unsafe_allow_html=True)

with col3:
    st.markdown("""
    <div class="category-card">
        <div class="category-header">🧠 Conceitos</div>
        <div class="skill-tag concept">ETL / ELT</div>
        <div class="skill-tag concept">Arquitetura Medalhão</div>
        <div class="skill-tag concept">Modelagem de Dados</div>
        <div class="skill-tag concept">KPIs e Analytics</div>
        <div class="skill-tag concept">Gestão de Projetos</div>
    </div>
    """, unsafe_allow_html=True)

st.write("")
st.write("")
st.subheader("Proficiência de Idiomas")
st.progress(90, text="Inglês (Avançado)")
st.progress(40, text="Francês (Intermediário)")

