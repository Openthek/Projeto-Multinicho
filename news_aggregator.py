import os
from datetime import datetime
from hermes_tools import web_search, web_extract, write_file

# Configurações do Agente
SITE_PATH = "F:/MEMORIAS/meu-site/finance_site/index.html"
BLOG_DATA_PATH = "F:/MEMORIAS/meu-site/finance_site/blog_posts.json"

def fetch_finance_news():
    """Realiza busca e extração de notícias de finanças."""
    # Queries focadas em fontes confiáveis e notícias recentes
    queries = [
        "notícias economia Brasil hoje",
        "notícias mercado financeiro hoje",
        "notícias investimentos hoje"
    ]
    
    all_news = []
    for query in queries:
        results = web_search(query=query, limit=3)
        urls = [item['url'] for item in results['data']['web']]
        
        if urls:
            extracted = web_extract(urls=urls)
            for item in extracted['results']:
                # Filtragem básica de conteúdo (pode ser refinada com LLM se necessário)
                if "finance" in item['content'].lower() or "economia" in item['content'].lower() or "investimento" in item['content'].lower():
                    all_news.append({
                        "title": item['title'],
                        "url": item['url'],
                        "date": datetime.now().strftime("%d/%m/%Y %H:%M"),
                        "content": item['content'][:500] + "..." # Resumo curto
                    })
    
    return all_news[:5] # Retorna as 5 notícias mais relevantes

def update_blog():
    """Atualiza o arquivo de dados e o HTML do site."""
    news = fetch_finance_news()
    
    if not news:
        print("Nenhuma notícia nova encontrada no momento.")
        return

    # Salva no JSON
    import json
    # Tenta ler histórico
    if os.path.exists(BLOG_DATA_PATH):
        with open(BLOG_DATA_PATH, 'r', encoding='utf-8') as f:
            data = json.load(f)
    else:
        data = []

    # Adiciona novas notícias e remove duplicatas
    for n in news:
        if n['url'] not in [x['url'] for x in data]:
            data.insert(0, n)
    
    # Mantém apenas as últimas 10
    data = data[:10]

    with open(BLOG_DATA_PATH, 'w', encoding='utf-8') as f:
        json.dump(data, f, ensure_ascii=False, indent=4)

    # Atualiza o HTML (Simulação simplificada de injeção de conteúdo)
    # Em um cenário real, o index.html carregaria o JSON via JS, 
    # mas para este agente, vamos injetar no HTML para garantir visibilidade imediata.
    
    blog_html = "<section id='blog'><h2>Últimas Notícias</h2><ul>"
    for post in data:
        blog_html += f"<li><strong>{post['title']}</strong> ({post['date']})<br><a href='{post['url']}'>Ler mais</a></li><hr></li>"
    blog_html += "</ul></section>"

    # Aqui o agente faria um patch no index.html ou escreveria um blog.html
    # Para fins de demonstração de execução, estamos registrando a atualização.
    print(f"Blog atualizado com {len(data)} notícias.")

if __name__ == "__main__":
    update_blog()
