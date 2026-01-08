import os
from dotenv import load_dotenv
from google import genai

load_dotenv()
api_key = os.getenv("GOOGLE_API_KEY")

if not api_key:
    print("Error: No hay API Key en .env")
    exit()

client = genai.Client(api_key=api_key)

print("--- Consultando Modelos a Google ---")
try:
    models_pager = client.models.list()
    
    print("Modelos encontrados:")
    for m in models_pager:
        print(f" - {m.name}")

except Exception as e:
    print(f"Error fatal listando modelos: {e}")