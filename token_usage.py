import math
from dataclasses import dataclass

@dataclass
class TokenUsage:
    total_input_tokens: int = 0
    total_output_tokens: int = 0
    total_tokens: int = 0
    total_calls: int = 0


# Instância global 
usage_global = TokenUsage()


def estimar_tokens(texto: str) -> int:
    """
    Estima a quantidade de tokens com base no tamanho do texto.

    Regra simples:
      ~ 1 token ≈ 4 caracteres (média aproximada comum em modelos de linguagem).
    Isso NÃO é um valor exato, mas serve como boa estimativa.
    """
    if not texto:
        return 0
    texto_limpo = texto.strip()
    return max(1, math.ceil(len(texto_limpo) / 4))


def registrar_uso_estimado(texto_entrada: str, texto_saida: str) -> dict:
    """
    Calcula a estimativa de tokens de entrada e saída com base nos textos,
    atualiza o contador global e retorna um dicionário com os valores desta chamada.
    """
    input_tokens = estimar_tokens(texto_entrada)
    output_tokens = estimar_tokens(texto_saida)
    total_tokens = input_tokens + output_tokens

    usage_global.total_input_tokens += input_tokens
    usage_global.total_output_tokens += output_tokens
    usage_global.total_tokens += total_tokens
    usage_global.total_calls += 1

    return {
        "input_tokens": input_tokens,
        "output_tokens": output_tokens,
        "total_tokens": total_tokens,
    }


def resumo_atual() -> str:
    """
    Retorna uma string resumindo o uso atual de tokens estimados.
    """
    return (
        "Uso acumulado de tokens (estimado):\n"
        f"  - Chamadas ao LLM: {usage_global.total_calls}\n"
        f"  - Tokens de entrada: {usage_global.total_input_tokens}\n"
        f"  - Tokens de saída: {usage_global.total_output_tokens}\n"
        f"  - Total de tokens: {usage_global.total_tokens}"
    )
