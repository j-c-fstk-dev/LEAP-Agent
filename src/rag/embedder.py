import os
import requests
import numpy as np

def embed_texts(texts):
    """
    Função principal que o app.py está tentando importar.
    Usa a API do Gemini para gerar embeddings sem pesar no hardware.
    """
    api_key = os.getenv("GEMINI_API_KEY")
    # Modelo de embedding oficial do Google
    url = f"https://generativelanguage.googleapis.com/v1/models/text-embedding-004:embedContent?key={api_key}"
    
    all_embeddings = []
    
    for text in texts:
        try:
            payload = {
                "content": {
                    "parts": [{"text": text}]
                }
            }
            response = requests.post(url, json=payload, timeout=10)
            
            if response.status_code == 200:
                embedding_values = response.json()['embedding']['values']
                all_embeddings.append(embedding_values)
            else:
                print(f"Erro na API de Embedding: {response.text}")
                # Fallback: embedding de zeros para não travar o app
                all_embeddings.append([0.0] * 768) 
        except Exception as e:
            print(f"Falha na conexão de embedding: {e}")
            all_embeddings.append([0.0] * 768)

    return all_embeddings

def get_embedder():
    """Retorna um objeto com método encode para compatibilidade com o pipeline."""
    class Wrapper:
        def encode(self, texts, normalize_embeddings=True):
            return np.array(embed_texts(texts))
    return Wrapper()