import streamlit as st

st.set_page_config(page_title="Formação Acadêmica | Germano Nascimento", page_icon="🎓", layout="wide")

st.title("🎓 Formação Acadêmica")
st.markdown("---")

st.markdown("""
<style>
    /* Intercepta blocos verticais que possuem a classe de borda nativa do Streamlit */
    div[data-testid="stVerticalBlock"][class*="st-emotion-cache-1ne20ew"],
    div[data-testid="stVerticalBlock"]:has(> div > div > div > h3) {
        border: 2px solid navy !important;
        border-radius: 8px !important;
    }
</style>
""", unsafe_allow_html=True)

col1, col2 = st.columns(2)

with col1:
    with st.container(border=True):
        st.subheader("Engenharia de Dados e IA")
        st.markdown("**Pós Graduação** | Anhanguera")
        st.caption("Concluído em Janeiro/2026")

    with st.container(border=True):
        st.subheader("Analista de Sistemas")
        st.markdown("**Graduação / Formação** | INFNET")
        st.caption("Concluído em Julho/2024")

with col2:
    with st.container(border=True):
        st.subheader("Engenharia Mecânica")
        st.markdown("**Bacharelado** | Universidade Federal da Paraíba (UFPB)")
        st.caption("Concluído em 2001")

    with st.container(border=True):
        st.subheader("Gestão Empresarial")
        st.markdown("**MBA** | FGV")
        st.caption("Concluído em 2005")

st.header("✈️ Experiência Internacional e Intercâmbio")
st.markdown("""
- **Engenharia de Produção** | INSA (Lyon, França) - 2000
- **Intercâmbio Cultural e Profissional** | Estados Unidos (Texas)
""")
