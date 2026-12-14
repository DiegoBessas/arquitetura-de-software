"""Operações da calculadora (lógica pura, sem rede).

Resolução de referência escrita pelo Claude: separa as funções de cálculo
do servidor, para que possam ser testadas sem abrir um socket.
"""


def soma(a, b):
    return a + b


def subtracao(a, b):
    return a - b


def multiplicacao(a, b):
    return a * b


# Nome da operação (como o cliente envia) -> função que a executa
OPERACOES = {
    "soma": soma,
    "subtracao": subtracao,
    "multiplicacao": multiplicacao,
}


def converter(texto):
    """Converte o texto em número: inteiro quando possível, senão decimal."""
    try:
        return int(texto)
    except ValueError:
        return float(texto)
