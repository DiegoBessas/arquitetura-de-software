# Funções da calculadora, separadas do servidor (requisito 4 do enunciado).
# Correção em relação à versão entregue: este módulo não abre socket nenhum,
# então pode ser importado (pelos testes, por exemplo) sem iniciar o servidor.

def soma(a, b):
    return a + b

def subtracao(a, b):
    # Correção do erro proposital
    return a - b

def multiplicacao(a, b):
    return a * b
