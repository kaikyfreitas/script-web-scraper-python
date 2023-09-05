# Web Scraper Robusto com Python

![Python](https://img.shields.io/badge/Python-3.9%2B-blue?logo=python)
![Requests](https://img.shields.io/badge/Requests-2.31-brightgreen)
![Beautiful Soup](https://img.shields.io/badge/Beautiful%20Soup-4.12-orange)

Um serviço de extração de dados robusto, configurável e resiliente, construído em Python. O script realiza web scraping no site **Hacker News**, extrai manchetes, links, autores e pontos, e salva os dados em um arquivo JSON estruturado.

## ✨ Features de Nível Profissional

-   **Saída em JSON:** Gera um arquivo JSON limpo e bem formatado, ideal para importação em bancos de dados ou consumo por outras APIs.
-   **Configuração Externa:** Os seletores CSS são definidos em um arquivo `config.json`, tornando o scraper adaptável a mudanças no layout do site sem precisar alterar o código Python.
-   **Argumentos de Linha de Comando:** O script é controlado via terminal com `argparse`, permitindo definir o número de páginas a serem raspadas e o nome do arquivo de saída.
-   **Extração de Múltiplos Dados:** Captura não apenas o título, mas também o autor e a pontuação de cada postagem.
-   **Logging Detalhado:** Fornece feedback claro sobre cada etapa do processo (buscando, parseando, salvando).
-   **Tratamento de Erros:** Mais resiliente a falhas de rede e a posts que não contêm todos os dados esperados.

## 📦 Instalação e Configuração

1.  **Clone, crie e ative o ambiente virtual:**
    ```bash
    git clone <URL_DO_SEU_REPOSITORIO>
    cd script-web-scraper-python
    python -m venv venv
    .\venv\Scripts\Activate
    ```
2.  **Instale as dependências:**
    ```bash
    pip install -r requirements.txt
    ```
3.  **(Opcional) Edite `config.json`** para alterar os seletores caso o site mude.

## ▶️ Como Executar

Use o terminal para rodar o script com diferentes opções.

### Uso Básico
Raspa a primeira página e salva em `news.json`.
```bash
python scraper.py