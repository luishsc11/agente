from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser
from llm_config import llm
from token_usage import registrar_uso_estimado 


# Prompt para analise de sentimento
sentiment_prompt = ChatPromptTemplate.from_messages(
    [
        (
            "system",
            (
                "Você é um analisador de sentimento de notícias. "
                "Dado o conteúdo de uma notícia, responda APENAS com uma palavra: "
                "\"positivo\" ou \"negativo\".\n"
                "Considere o tom geral da notícia, impactos, contexto econômico e social."
            ),
        ),
        (
            "human",
            "Notícia:\n\n{texto_noticia}\n\n"
            "Classifique como \"positivo\" ou \"negativo\"."
        ),
    ]
)

sentiment_chain = sentiment_prompt | llm | StrOutputParser()

def classificar_sentimento(texto_noticia: str) -> str:
    """
    Usa o LLM via LangChain para classificar o texto como positivo ou negativo
    e registra uma estimativa da quantidade de tokens consumidos.
    """
    # Entrada logica
    texto_entrada = texto_noticia

    resposta = sentiment_chain.invoke({"texto_noticia": texto_noticia})
    texto_saida = resposta

    registrar_uso_estimado(texto_entrada, texto_saida)

    resposta = resposta.strip().lower()

    if "negativ" in resposta:
        return "negativo"
    if "positiv" in resposta:
        return "positivo"
    # Se tiver nada haver = negativo
    return "negativo"
