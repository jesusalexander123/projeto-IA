import google.generativeai as genai
import sys

try:
    api_key = "AIzaSyAC4QEWpbE2yCZ7_7Mm91K9GSQPo5R2iZQ"
    genai.configure(api_key=api_key)
except Exception as e:
    print(f"Erro ao configurar o SKD do GEMINI: {e}")
    sys.exit(1)

# inicializando o MODELO

print("inicializando o modelo...")
try:
    model = genai.GenerativeModel(model_name='gemini-2.5-flash')
except Exception as e:
    print(f"Erro ao configurar o modelo: {e}")
    sys.exit(1)

# Gerar Conteúdo 
print("Gerando Conteúdo...")
response = model.generate_content(input("qual é a sua pergunta"))

# Exibir as respostas
print ("\n Resposta do Gemini ---")
print(response.text)
print("--------------------")

