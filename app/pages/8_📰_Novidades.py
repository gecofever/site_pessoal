import streamlit as st
import json
import os

st.set_page_config(page_title="Novidades | Germano Nascimento", page_icon="📰", layout="wide")

st.markdown("""
<style>
    /* Estilização personalizada para os cards de notícias */
    .news-card {
        border: 3px solid #FF0000 !important;
        border-radius: 12px !important;
        padding: 25px !important;
        margin-bottom: 25px !important;
        background-color: transparent;
        transition: all 0.3s ease;
    }
    .news-card:hover {
        transform: translateY(-5px);
        box-shadow: 0 6px 20px rgba(255, 0, 0, 0.15);
        border-color: #CC0000 !important;
    }
    .news-card h3 {
        margin-top: 0 !important;
        color: #FF0000 !important;
    }
</style>
""", unsafe_allow_html=True)

st.title("📰 Novidades & Insights")
st.markdown("---")
st.write("Aqui eu compartilho tendências, artigos atualizados da internet sobre Engenharia de Dados e atualizações semanais coletadas utilizando Agentes de Inteligência Artificial.")

# Caminho para o JSON de noticias gerado pelo script
data_path = os.path.join(os.path.dirname(__file__), "..", "data", "noticias.json")

def carregar_noticias():
    if os.path.exists(data_path):
        try:
            with open(data_path, "r", encoding="utf-8") as f:
                return json.load(f)
        except:
            return {"noticias": [], "ultima_atualizacao": None}
    return {"noticias": [], "ultima_atualizacao": None}

data = carregar_noticias()
noticias = data.get("noticias", [])
ultima_att = data.get("ultima_atualizacao")

if ultima_att:
    st.caption(f"🕒 Última atualização automática via Agente IA: {ultima_att}")

if not noticias:
    st.info("Nenhuma novidade encontrada no momento. O agente inteligente fará sua primeira busca em breve!")
    
    # Render placeholders
    st.subheader("💡 Exemplo de Notícia Gerada por IA")
    card_exemplo = """
    <div class="news-card">
        <h3 style="color: #FF0000; margin-bottom: 5px;">Novas Funcionalidades no Databricks Unity Catalog</h3>
        <p style="font-size: 0.85rem; color: #666; margin-bottom: 10px;">
            📅 Data: Hoje | 📌 Fonte: AI News Fetcher | 🏷️ Categoria: Engenharia de Dados
        </p>
        <p style="color: #333; line-height: 1.5;">A governança de dados fica ainda mais robusta com novas integrações...</p>
        <p style="margin-top: 10px;"><a href="#" style="color: #FF0000; font-weight: bold; text-decoration: none;">Ler mais no site original →</a></p>
    </div>
    """
    st.markdown(card_exemplo, unsafe_allow_html=True)

else:
    for n in noticias:
        titulo = n.get('titulo')
        data_n = n.get('data')
        fonte = n.get('fonte', 'Desconhecida')
        categoria = n.get('categoria', 'Engenharia de Dados')
        descricao = n.get('descricao')
        link = n.get('link')
        
        link_html = f'<p style="margin-top: 10px;"><a href="{link}" target="_blank" style="color: #FF0000; font-weight: bold; text-decoration: none;">Ver artigo completo →</a></p>' if link else ""
        
        card_html = f"""
        <div class="news-card">
            <h3 style="color: #FF0000; margin-bottom: 5px;">{titulo}</h3>
            <p style="font-size: 0.85rem; color: #666; margin-bottom: 10px;">
                📅 Data: {data_n} | 📌 Fonte: {fonte} | 🏷️ Categoria: {categoria}
            </p>
            <p style="color: #333; line-height: 1.5;">{descricao}</p>
            {link_html}
        </div>
        """
        st.markdown(card_html, unsafe_allow_html=True)
