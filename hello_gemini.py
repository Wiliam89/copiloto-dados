
from dotenv import load_dotenv
from google import genai

# 1. Lê a chave que está no .env
load_dotenv()

# 2. Conecta ao Gemini (ele acha a GEMINI_API_KEY sozinho)
client = genai.Client()

# 3. Manda a pergunta
pergunta = "Oque está gerando os atrasos nas entregas"
resposta = client.interactions.create(
       model="gemini-3.8-flash",
       input=pergunta,
)

# 4. Mostra a resposta e os tokens
print(resposta.output_text)
print("Tokens de entrada:", resposta.usage.total_input_tokens)
print("Tokens de saída:", resposta.usage.total_output_tokens)