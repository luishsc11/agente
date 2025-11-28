import os
from dotenv import load_dotenv
from langchain_groq import ChatGroq


load_dotenv()
groq_key = os.getenv("GROQ_API_KEY")

if not groq_key:
    raise ValueError(
        "GROQ_API_KEY não encontrada. Defina no arquivo .env na raiz do projeto.\n"
        "Exemplo de .env:\n\nGROQ_API_KEY=coloque_sua_chave_aqui"
    )


llm = ChatGroq(
    model="llama-3.1-8b-instant",  # modelo atual da Groq
    api_key=groq_key,
    temperature=0,
)
