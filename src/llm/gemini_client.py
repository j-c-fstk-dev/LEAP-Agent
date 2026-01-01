import os
import requests
import json

def generate_text(system_prompt: str, user_prompt: str, temperature: float = 0.2):
    api_key = os.getenv("GEMINI_API_KEY")
    model = os.getenv("GEMINI_MODEL", "gemini-2.5-flash")
    
    # URL direta da API v1 (Estável)
    url = f"https://generativelanguage.googleapis.com/v1/models/{model}:generateContent?key={api_key}"
    
    headers = {'Content-Type': 'application/json'}
    
    payload = {
        "contents": [
            {
                "role": "user", # Na API v1, instruções de sistema podem ir aqui ou no campo system_instruction
                "parts": [{"text": f"INSTRUCTIONS:\n{system_prompt}\n\nINPUT:\n{user_prompt}"}]
            }
        ],
        "generationConfig": {
            "temperature": temperature
        }
    }

    try:
        response = requests.post(url, headers=headers, json=payload, timeout=60)
        res_data = response.json()
        
        if response.status_code == 200:
            return res_data['candidates'][0]['content']['parts'][0]['text']
        else:
            error_msg = res_data.get('error', {}).get('message', 'Erro desconhecido')
            return f"Erro na API ({response.status_code}): {error_msg}"
            
    except Exception as e:
        return f"Falha de conexão: {str(e)}"