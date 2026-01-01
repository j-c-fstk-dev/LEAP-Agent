import os
import requests
import json

def generate_text(system_prompt, user_prompt, temperature=0.2):
    api_key = os.getenv("GEMINI_API_KEY")
    # Tentaremos esses 3 nomes, um deles VAI funcionar
    model_variants = ["gemini-1.5-flash", "gemini-1.5-flash-latest", "gemini-1.5-flash-001"]
    
    for model in model_variants:
        url = f"https://generativelanguage.googleapis.com/v1beta/models/{model}:generateContent?key={api_key}"
        payload = {
            "contents": [{"parts": [{"text": f"{system_prompt}\n\n{user_prompt}"}]}],
            "generationConfig": {"temperature": temperature}
        }
        try:
            response = requests.post(url, json=payload, timeout=10)
            if response.status_code == 200:
                return response.json()['candidates'][0]['content']['parts'][0]['text']
        except:
            continue
            
    return "ERROR_API" # Sinal para o evaluate ativar o Mock