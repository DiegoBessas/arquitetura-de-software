class Pagamento:
    def __init__(self, valor: float):
        self.valor = valor

    def processar(self, metodo: str):
        if metodo == "dinheiro":
            return f"Pagamento de R$ {self.valor:.2f} em dinheiro confirmado."
        elif metodo == "cartao":
            return f"Pagamento de R$ {self.valor:.2f} no cartão confirmado."
        else:
            return "Método de pagamento inválido."
