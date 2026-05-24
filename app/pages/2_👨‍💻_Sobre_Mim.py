import streamlit as st

st.set_page_config(page_title="Sobre Mim | Germano Nascimento", page_icon="👨‍💻", layout="wide")

st.title("👨‍💻 Sobre Mim")
st.markdown("---")

col1, col2 = st.columns([1, 2])

with col1:
    try:
        st.image("app/assets/profile.jpg", use_container_width=True)
    except:
        # Fallback caso a imagem tenha problema
        st.info("Avatar indisponível")

with col2:
    st.subheader("Resumo Profissional")
    st.markdown("""
    Sou um profissional com **mais de 3 anos de experiência na área de Dados**, atuando na criação de indicadores, 
    controle de estoque e automação de processos. Comecei minha carreira com bases sólidas em gestão empresarial e mecânica,
    e encontrei na tecnologia minha verdadeira paixão, transformando informações soltas em sistemas analíticos robustos.
    
    ### Principais Destaques:
    - **Automatização de Processos:** Aplicação intensa de Engenharia de Dados (ETL/ELT) utilizando Python, SQL e Pandas.
    - **Impacto em Negócios:** Desenvolvimento de um sistema de controle de pedidos vs. estoque que reduziu em **70% o tempo de análise**.
    - **Criação de Dashboards Analíticos:** Construção de soluções em Streamlit e Looker Studio para monitoramento de KPIs.
    
    ### Foco Atual 🎯
    Venho me especializando e aprofundando meus conhecimentos em **Engenharia de Dados em Cloud**, 
    com o desenvolvimento de pipelines em **Databricks** e a utilização de **Agentes Autônomos**.
    
    Implemento ativamente princípios de dados modernos, como a **Arquitetura Medalhão**, para garantir 
    confiabilidade, qualidade e escalabilidade dos pipelines.
    """)
