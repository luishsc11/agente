from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser
from llm_config import llm
from token_usage import registrar_uso_estimado 


# Prompt para explicação
explicacao_prompt = ChatPromptTemplate.from_messages(
    [
        (
            "system",
            "Você explica notícias em linguagem simples, para leigos, em português do Brasil.",
        ),
        (
            "human",
            (
                "Tenho a seguinte notícia:\n\n{texto_noticia}\n\n"
                "O sentimento geral que outra análise detectou foi: {sentimento}.\n\n"
                "Explique em no máximo 4 frases por que esse cenário parece {sentimento}, "
                "sem ser muito técnico."
            ),
        ),
    ]
)

explicacao_chain = explicacao_prompt | llm | StrOutputParser()

def gerar_explicacao(texto_noticia: str, sentimento: str) -> str:
    """
    Gera um resumo explicando, em linguagem simples,
    por que a notícia parece positiva ou negativa
    e registra uma estimativa da quantidade de tokens consumidos.
    """
    texto_entrada = f"{texto_noticia}\n\nSentimento: {sentimento}"

    resposta = explicacao_chain.invoke(
        {"texto_noticia": texto_noticia, "sentimento": sentimento}
    )
    texto_saida = resposta

    registrar_uso_estimado(texto_entrada, texto_saida)

    return resposta.strip()
