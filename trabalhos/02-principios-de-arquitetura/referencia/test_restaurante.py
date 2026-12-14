"""Testes da referência. Executar nesta pasta:  python3 -m unittest -v"""
import unittest

from menu import ItemMenu, Menu
from pagamento import Pagamento, Dinheiro, Cartao, Pix, MetodoPagamento
from pedido import Pedido


class TestRestaurante(unittest.TestCase):
    def test_menu_lista_itens_formatados(self):
        menu = Menu()
        menu.adicionar_item(ItemMenu("Suco", 8.0))
        self.assertEqual(menu.listar_itens(), ["Suco - R$ 8.00"])

    def test_total_do_pedido(self):
        pedido = Pedido()
        pedido.adicionar_item(ItemMenu("Pizza", 40.0))
        pedido.adicionar_item(ItemMenu("Suco", 8.0))
        self.assertEqual(pedido.calcular_total(), 48.0)

    def test_metodos_de_pagamento(self):
        pagamento = Pagamento(48.0)
        self.assertEqual(pagamento.processar(Dinheiro()), "Pagamento de R$ 48.00 em dinheiro confirmado.")
        self.assertEqual(pagamento.processar(Cartao()), "Pagamento de R$ 48.00 no cartão confirmado.")
        self.assertEqual(pagamento.processar(Pix()), "Pagamento de R$ 48.00 via PIX confirmado.")

    def test_pix_cumpre_o_contrato(self):
        self.assertIsInstance(Pix(), MetodoPagamento)

    def test_contrato_nao_pode_ser_instanciado(self):
        with self.assertRaises(TypeError):
            MetodoPagamento()


if __name__ == "__main__":
    unittest.main()
