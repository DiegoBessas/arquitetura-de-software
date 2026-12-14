from menu_diego import ItemMenu, Menu
from pedido_diego import Pedido
from pagamento_diego import Pagamento

def main():
    # Criando o cardápio
    menu = Menu()
    menu.adicionar_item(ItemMenu("Pizza", 40.0))
    menu.adicionar_item(ItemMenu("Hambúrguer", 25.0))
    menu.adicionar_item(ItemMenu("Suco", 8.0))

    print("=== CARDÁPIO ===")
    for item in menu.listar_itens():
        print(item)

    # Criando um pedido
    pedido = Pedido()
    pedido.adicionar_item(ItemMenu("Pizza", 40.0))
    pedido.adicionar_item(ItemMenu("Suco", 8.0))

    print("\n=== PEDIDO ===")
    print(f"Total: R$ {pedido.calcular_total():.2f}")

    # Processando pagamento
    pagamento = Pagamento(pedido.calcular_total())
    print(pagamento.processar("cartao"))

if __name__ == "__main__":
    main()
