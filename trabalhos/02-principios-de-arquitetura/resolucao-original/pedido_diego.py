from menu_diego import ItemMenu

class Pedido:
    def __init__(self):
        self.itens = []

    def adicionar_item(self, item: ItemMenu):
        self.itens.append(item)

    def calcular_total(self):
        return sum(item.preco for item in self.itens)

