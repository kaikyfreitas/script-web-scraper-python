import requests
from bs4 import BeautifulSoup
import json
import logging
import argparse
from datetime import datetime

# --- Configuração do Logging ---
# Cria um log mais informativo sobre a execução do script
logging.basicConfig(level=logging.INFO, format='%(asctime)s - %(levelname)s - %(message)s')

def load_config():
    """Carrega as configurações do arquivo config.json."""
    try:
        with open('config.json', 'r') as f:
            return json.load(f)
    except FileNotFoundError:
        logging.error("Arquivo 'config.json' não encontrado.")
        return None
    except json.JSONDecodeError:
        logging.error("Erro ao decodificar o 'config.json'. Verifique o formato.")
        return None

def fetch_page(url):
    """Busca o conteúdo HTML de uma URL e retorna um objeto BeautifulSoup."""
    headers = {'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/91.0.4472.124 Safari/537.36'}
    try:
        response = requests.get(url, headers=headers, timeout=10)
        response.raise_for_status() # Lança exceção para status de erro (4xx ou 5xx)
        return BeautifulSoup(response.text, 'lxml')
    except requests.exceptions.RequestException as e:
        logging.error(f"Erro ao buscar a página {url}: {e}")
        return None

def parse_page(soup, selectors):
    """Parseia a página e extrai os dados das notícias."""
    stories = []
    # Encontra todas as linhas de história (tr com classe 'athing')
    story_rows = soup.select(selectors['story_rows'])

    for story_row in story_rows:
        # A linha de subtexto é a próxima 'irmã' no HTML
        subtext_row = story_row.find_next_sibling('tr')
        if not subtext_row:
            continue

        title_element = story_row.select_one(selectors['title_span'])
        subtext_element = subtext_row.select_one(selectors['subtext_span'])

        if title_element and subtext_element:
            title = title_element.get_text(strip=True)
            link = title_element.get('href')

            # Extrai os dados do subtexto, com verificação de existência
            score_element = subtext_element.select_one('.score')
            score = score_element.get_text(strip=True).split()[0] if score_element else '0'

            author_element = subtext_element.select_one('.hnuser')
            author = author_element.get_text(strip=True) if author_element else 'N/A'
            
            stories.append({
                'title': title,
                'link': link,
                'author': author,
                'score': int(score)
            })
    return stories

def save_data(data, filename):
    """Salva os dados extraídos em um arquivo JSON."""
    output_data = {
        'timestamp': datetime.now().isoformat(),
        'story_count': len(data),
        'stories': data
    }
    try:
        with open(filename, 'w', encoding='utf-8') as f:
            json.dump(output_data, f, ensure_ascii=False, indent=4)
        logging.info(f"Dados salvos com sucesso em '{filename}'")
    except IOError as e:
        logging.error(f"Erro ao salvar o arquivo '{filename}': {e}")

def main():
    """Função principal que orquestra o scraper."""
    # --- Configuração dos Argumentos de Linha de Comando ---
    parser = argparse.ArgumentParser(description="Web Scraper para o Hacker News.")
    parser.add_argument('--pages', type=int, default=1, help="Número de páginas para raspar.")
    parser.add_argument('--output', type=str, default='news.json', help="Nome do arquivo de saída JSON.")
    args = parser.parse_args()

    config = load_config()
    if not config:
        return

    all_stories = []
    logging.info(f"Iniciando scraping de {args.pages} página(s)...")

    for page_num in range(1, args.pages + 1):
        url = f"{config['base_url']}news?p={page_num}"
        logging.info(f"Raspando página: {url}")
        
        soup = fetch_page(url)
        if soup:
            stories = parse_page(soup, config['selectors'])
            all_stories.extend(stories)
            logging.info(f"Encontradas {len(stories)} notícias na página {page_num}.")

    if all_stories:
        save_data(all_stories, args.output)
    else:
        logging.warning("Nenhuma notícia foi extraída. O processo foi concluído sem salvar dados.")

if __name__ == '__main__':
    main()