class ItemMenu:
    """Abstração de um item do cardápio: só nome e preço."""

    def __init__(self, nome: str, preco: float):
        self.nome = nome
        self.preco = preco

    def __str__(self):
        return f"{self.nome} - R$ {self.preco:.2f}"


class Menu:
    def __init__(self):
        self.itens = []

    def adicionar_item(self, item: ItemMenu):
        self.itens.append(item)

    def listar_itens(self):
        return [str(item) for item in self.itens]
