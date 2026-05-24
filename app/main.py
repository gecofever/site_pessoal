import streamlit as st
import base64

# Configuração global do app
st.set_page_config(
    page_title="Germano Nascimento | Engenheiro de Dados",
    page_icon="🏠",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Estilo global Customizado
st.markdown("""
    <style>
        /* Cores globais inspiradas em tech/fintech (Azul, Roxo, Preto) */
        :root {
            --primary-color: #4A90E2; /* Azul */
            --secondary-color: #8E44AD; /* Roxo */
            --bg-color: #0c0d11; /* Quase preto */
            --text-color: #e0e0e0;
        }

        /* Títulos */
        h1, h2, h3 {
            color: #ffffff !important;
            font-family: 'Space Grotesk', 'Inter', sans-serif !important;
        }

        /* Sidebar Styling removido para usar o padrão da cor clara */
        
        .stButton>button {
            border-radius: 8px;
            font-weight: bold;
            transition: 0.3s;
        }
    </style>
""", unsafe_allow_html=True)


# Banner Principal
try:
    #st.image("app/assets/banner.png", use_container_width=True)
    col1, col2, col3 = st.columns([1,7,1])

    with col2:
        st.image(
            "app/assets/banner.png",
            use_container_width=True
        )
except:
    st.image(".llm/banner.png", use_container_width=True)

st.markdown(
    "<h5 style='text-align: center; color: #000000; margin-bottom: 30px; line-height: 1.6;'>"
    "Transformo dados complexos em decisões estratégicas com eficiência, automação e escalabilidade.<br>"
    "Especialista em pipelines de dados, analytics e Inteligência Artificial para tomada de decisão."
    "</h5>",
    unsafe_allow_html=True
)

col1, col2, col3, col4 = st.columns(4)
with col2:
    st.page_link("pages/6_🚀_Projetos.py", label="Ver Projetos", icon="🚀", use_container_width=True)
with col3:
    st.page_link("pages/9_📞_Contato.py", label="Entrar em Contato", icon="📩", use_container_width=True)

