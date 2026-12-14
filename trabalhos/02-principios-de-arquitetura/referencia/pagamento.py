"""Pagamento com métodos intercambiáveis (padrão Strategy).

Resolução de referência escrita pelo Claude. Cada forma de pagar é uma classe
que cumpre o mesmo contrato (MetodoPagamento). Para criar o PIX bastou
acrescentar a classe Pix: Pagamento, Dinheiro e Cartao não foram alterados,
e Pedido e Menu nem sabem que a mudança aconteceu.
"""
from abc import ABC, abstractmethod


class MetodoPagamento(ABC):
    """Contrato (interface) que todo método de pagamento deve cumprir."""

    @abstractmethod
    def confirmar(self, valor: float) -> str:
        ...


class Dinheiro(MetodoPagamento):
    def confirmar(self, valor):
        return f"Pagamento de R$ {valor:.2f} em dinheiro confirmado."


class Cartao(MetodoPagamento):
    def confirmar(self, valor):
        return f"Pagamento de R$ {valor:.2f} no cartão confirmado."


class Pix(MetodoPagamento):  # <- a única coisa acrescentada para suportar PIX
    def confirmar(self, valor):
        return f"Pagamento de R$ {valor:.2f} via PIX confirmado."


class Pagamento:
    def __init__(self, valor: float):
        self.valor = valor

    def processar(self, metodo: MetodoPagamento):
        return metodo.confirmar(self.valor)
