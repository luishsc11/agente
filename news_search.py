import os
from dotenv import load_dotenv
from tavily import TavilyClient


load_dotenv()
tavily_key = os.getenv("TAVILY_API_KEY")

if not tavily_key:
    raise ValueError(
        "TAVILY_API_KEY não encontrada. Defina no arquivo .env na raiz do projeto.\n"
        "Exemplo de .env:\n\nTAVILY_API_KEY=coloque_sua_chave_aqui"
    )


tavily_client = TavilyClient(api_key=tavily_key)


def buscar_noticias(tema: str) -> str:
    """
    Usa a Tavily Search API para buscar notícias recentes sobre o tema.
    Retorna um texto único com os resumos das principais notícias.
    """
    query = f"notícias mais recentes sobre {tema} hoje, em português"


    resposta = tavily_client.search(
        query=query,
        search_type="news",
        max_results=5,          
        include_answer=True,    # Gera um resumo geral
        include_raw_content=False,
    )


    partes = []


    if "answer" in resposta and resposta["answer"]:
        partes.append("Resumo geral:\n" + resposta["answer"])

 
    resultados = resposta.get("results", [])
    if resultados:
        partes.append("\nPrincipais notícias:\n")
        for i, item in enumerate(resultados, start=1):
            titulo = item.get("title", "Sem título")
            snip = item.get("content", "") or item.get("snippet", "")
            link = item.get("url", "")

            bloco = f"{i}) {titulo}\n{snip}\nFonte: {link}\n"
            partes.append(bloco)

    if not partes:
        return "Não foi possível obter notícias relevantes no momento."

    return "\n".join(partes)
