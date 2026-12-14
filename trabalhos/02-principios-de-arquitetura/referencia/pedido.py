from menu import ItemMenu


class Pedido:
    """Responsável apenas por reunir itens e calcular o total."""

    def __init__(self):
        self.itens = []

    def adicionar_item(self, item: ItemMenu):
        self.itens.append(item)

    def calcular_total(self):
        return sum(item.preco for item in self.itens)
