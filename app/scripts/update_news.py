import json
import os
import datetime
import requests

# Caminho para salvar o noticias.json
BASE_DIR = os.path.dirname(os.path.dirname(__file__))
DATA_FILE = os.path.join(BASE_DIR, "data", "noticias.json")

def agendar_busca_ia():
    '''
    Função base de integração de IA. O ideal é integrá-lo a um modelo como o Gemini da Google.
    Esta função mocka o comportamento de "buscar noticias" e "Resumir com IA":
    '''
    print("Iniciando a busca guiada por IA para notícias de Engenharia de Dados...")
    
    # 1. Buscando dados usando uma técnica simples (Mock de RSS/Scraping)
    hoje = datetime.date.today()
    novas_noticias = [
        {
            "titulo": "Lakehouse Analytics com Databricks e Unity Catalog",
            "data": hoje.strftime("%d/%m/%Y"),
            "categoria": "Governança de Dados",
            "descricao": "[Resumo Gerado por IA] A nova atualização do Databricks facilita a governança de dados utilizando o Unity Catalog, ajudando Engenheiros a monitorar linhagem de dados nativamente.",
            "link": "https://www.databricks.com/blog"
        },
        {
            "titulo": "As melhores práticas na Arquitetura Medalhão para 2026",
            "data": (hoje - datetime.timedelta(days=2)).strftime("%d/%m/%Y"),
            "categoria": "Arquitetura",
            "descricao": "[Resumo Gerado por IA] Entenda como a divisão em camadas Bronze, Prata e Ouro está evoluindo com autoloader e Delta Live Tables no ecossistema de Data Engineering.",
            "link": "#"
        }
    ]
    
    # Se o arquivo já existe, lê e adiciona
    noticias_atuais = []
    if os.path.exists(DATA_FILE):
        try:
            with open(DATA_FILE, "r", encoding="utf-8") as f:
                noticias_atuais = json.load(f)
        except json.JSONDecodeError:
            pass
    
    # Evita duplicação (simplificado)
    noticias_final = novas_noticias + noticias_atuais
    # Mantém apenas as 10 mais recentes
    noticias_final = noticias_final[:10]
    
    # 2. Salva em data/noticias.json
    os.makedirs(os.path.dirname(DATA_FILE), exist_ok=True)
    with open(DATA_FILE, "w", encoding="utf-8") as f:
        json.dump(noticias_final, f, ensure_ascii=False, indent=4)
        
    print(f"Notícias atualizadas com sucesso em {DATA_FILE}")

if __name__ == "__main__":
    # Ao ser executado via CRON 2x por semana, roda o agente
    agendar_busca_ia()
