import json
import datetime
import requests
from bs4 import BeautifulSoup
import os

BLOG_POSTS_FILE = "blog_posts.json"

def fetch_news():
    if not os.path.exists(BLOG_POSTS_FILE):
        print(f"Erro: Arquivo {BLOG_POSTS_FILE} não encontrado.")
        return

    with open(BLOG_POSTS_FILE, 'r', encoding='utf-8') as f:
        posts = json.load(f)

    updated_posts = []
    for post in posts:
        url = post.get("url")
        print(f"Atualizando: {url}")
        try:
            response = requests.get(url, timeout=15)
            response.raise_for_status()
            
            # Simplesmente atualizamos a data e tentamos pegar um resumo
            # Para não quebrar a estrutura atual, mantemos o conteúdo original 
            # mas atualizamos a data e verificamos se a página ainda existe.
            
            soup = BeautifulSoup(response.text, 'html.parser')
            
            # Tentamos extrair um pequeno resumo do corpo do texto
            body = soup.find('body')
            if body:
                # Limpar tags de script e estilo
                for script in body(["script", "style"]):
                    script.decompose()
                
                # Pegar os primeiros 500 caracteres do texto
                text = body.get_text(separator=' ', strip=True)
                summary = text[:500].replace('\n', ' ') + "..."
                
                post["content"] = summary
                print(f"Sucesso: Conteúdo atualizado para {url}")
            else:
                print(f"Aviso: Não foi possível encontrar o corpo da página para {url}")

        except Exception as e:
            print(f"Erro ao atualizar {url}: {e}")
            # Mantemos o post original em caso de erro
        
        # Atualizar a data para o momento atual
        post["date"] = datetime.datetime.now().strftime("%d/%m/%Y %H:%M:%S")
        updated_posts.append(post)

    with open(BLOG_POSTS_FILE, 'w', encoding='utf-8') as f:
        json.dump(updated_posts, f, ensure_ascii=False, indent=4)
    
    print("Atualização concluída.")

if __name__ == "__main__":
    fetch_news()
