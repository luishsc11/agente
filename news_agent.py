from textwrap import shorten
from news_search import buscar_noticias
from sentiment_analyzer import classificar_sentimento
from explanation import gerar_explicacao
from token_usage import usage_global, resumo_atual

def main():
    print("Assistente Avaliador de Notícias (LangChain + Groq + Tavily)")
    print("Digite um tema para analisar (ou 'sair' para encerrar).\n")

    while True:
        tema = input("Tema / pergunta: ").strip()
        if tema.lower() in ["sair", "exit", "quit"]:
            print("Encerrando agente...")
            break

        if not tema:
            print("Digite algum tema, por exemplo: Real Madrid\n")
            continue

        print("\nBuscando notícias na web...")
        texto_noticias = buscar_noticias(tema)

        if not texto_noticias:
            print("Não encontrei notícias para esse tema.\n")
            continue
        preview = shorten(texto_noticias, width=600, placeholder=" [...]")
        print("\nTrecho de notícias encontradas ")
        print(preview)
        print("--------------------------------------\n")

        tokens_antes = usage_global.total_tokens

        print("Analisando sentimento...")
        sentimento = classificar_sentimento(texto_noticias)
        sentimento_label = sentimento.upper()

        print(f"\n>>> Sentimento geral detectado: {sentimento_label}\n")

        explicacao = gerar_explicacao(texto_noticias, sentimento)
        print("Explicação resumida:")
        print(explicacao)
        print("\n" + "-" * 60)

        tokens_depois = usage_global.total_tokens
        tokens_rodada = tokens_depois - tokens_antes

        print(f"Tokens usados nesta pergunta (estimado): {tokens_rodada}")
        print(resumo_atual())
        print("\n" + "=" * 60 + "\n")


if __name__ == "__main__":
    main()
