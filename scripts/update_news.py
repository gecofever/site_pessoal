import requests
from bs4 import BeautifulSoup
import json
import os
from datetime import datetime

def scrape_datacamp():
    url = "https://www.datacamp.com/blog/category/data-engineering"
    headers = {
        "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36"
    }
    
    try:
        response = requests.get(url, headers=headers, timeout=10)
        response.raise_for_status()
        soup = BeautifulSoup(response.text, 'html.parser')
        
        articles = []
        # Baseado na análise do browser subagent
        # Títulos e links estão em tags 'a' com classes específicas
        # Vamos tentar capturar os blocos de artigos
        for item in soup.select('div:has(> a[class*="css-"])'):
            title_tag = item.select_one('a[class*="css-"]')
            desc_tag = item.select_one('div[class*="css-aa366q"]')
            
            if title_tag and title_tag.text:
                title = title_tag.text.strip()
                link = "https://www.datacamp.com" + title_tag['href'] if title_tag['href'].startswith('/') else title_tag['href']
                desc = desc_tag.text.strip() if desc_tag else "Sem descrição disponível."
                
                articles.append({
                    "titulo": title,
                    "link": link,
                    "descricao": desc,
                    "data": datetime.now().strftime("%d/%m/%Y"), # Simplificado
                    "categoria": "Data Engineering",
                    "fonte": "DataCamp"
                })
                
                if len(articles) >= 5: break # Pegar os 5 primeiros
        return articles
    except Exception as e:
        print(f"Erro ao raspar DataCamp: {e}")
        return []

def scrape_cetax():
    url = "https://cetax.com.br/blog/"
    headers = {
        "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36"
    }
    
    try:
        response = requests.get(url, headers=headers, timeout=10)
        response.raise_for_status()
        soup = BeautifulSoup(response.text, 'html.parser')
        
        articles = []
        for item in soup.select('.elementor-post'):
            title_tag = item.select_one('.elementor-post__title a')
            desc_tag = item.select_one('.elementor-post__excerpt')
            date_tag = item.select_one('.elementor-post-date')
            
            if title_tag:
                title = title_tag.text.strip()
                link = title_tag['href']
                desc = desc_tag.text.strip() if desc_tag else "Sem descrição disponível."
                date = date_tag.text.strip() if date_tag else datetime.now().strftime("%d/%m/%Y")
                
                articles.append({
                    "titulo": title,
                    "link": link,
                    "descricao": desc,
                    "data": date,
                    "categoria": "Engenharia de Dados",
                    "fonte": "Cetax"
                })
                
                if len(articles) >= 5: break
        return articles
    except Exception as e:
        print(f"Erro ao raspar Cetax: {e}")
        return []

def main():
    print("Iniciando varredura de notícias...")
    
    datacamp_news = scrape_datacamp()
    cetax_news = scrape_cetax()
    
    all_news = datacamp_news + cetax_news
    
    # Simulação de "IA" - Ordenação por relevância (aqui apenas por data ou fonte)
    # No futuro, aqui poderia entrar uma chamada de API para resumir ou filtrar
    
    output_dir = os.path.join(os.path.dirname(__file__), "..", "app", "data")
    os.makedirs(output_dir, exist_ok=True)
    
    output_path = os.path.join(output_dir, "noticias.json")
    
    data_to_save = {
        "ultima_atualizacao": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
        "noticias": all_news
    }
    
    with open(output_path, "w", encoding="utf-8") as f:
        json.dump(data_to_save, f, ensure_ascii=False, indent=4)
    
    print(f"Sucesso! {len(all_news)} notícias salvas em {output_path}")

if __name__ == "__main__":
    main()
