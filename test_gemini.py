import os
import google.generativeai as genai
from dotenv import load_dotenv

load_dotenv()
genai.configure(api_key=os.getenv("GEMINI_API_KEY"))

# TESTE COM NOME CURTO
try:
    model = genai.GenerativeModel('gemini-1.5-flash')
    response = model.generate_content("Oi, responda apenas 'OK'.")
    print(f"✅ Sucesso com nome curto: {response.text}")
except Exception as e:
    print(f"❌ Falha com nome curto: {e}")

# TESTE COM NOME LONGO
try:
    model = genai.GenerativeModel('models/gemini-1.5-flash')
    response = model.generate_content("Oi, responda apenas 'OK'.")
    print(f"✅ Sucesso com nome longo: {response.text}")
except Exception as e:
    print(f"❌ Falha com nome longo: {e}")