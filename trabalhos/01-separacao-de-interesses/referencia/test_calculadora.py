"""Testes automatizados da calculadora (unittest).

Executar, dentro desta pasta:   python3 -m unittest -v
"""
import socket
import threading
import unittest

import servidor
from operacoes import soma, subtracao, multiplicacao, converter


class TestOperacoes(unittest.TestCase):
    def test_soma(self):
        self.assertEqual(soma(2, 3), 5)
        self.assertEqual(soma(-1, 1), 0)

    def test_subtracao(self):
        # O erro proposital do enunciado fazia subtracao(5, 3) devolver 8
        self.assertEqual(subtracao(5, 3), 2)
        self.assertEqual(subtracao(0, 1), -1)

    def test_multiplicacao(self):
        self.assertEqual(multiplicacao(2, 3), 6)
        self.assertEqual(multiplicacao(-2, 3), -6)

    def test_converter(self):
        self.assertEqual(converter("7"), 7)
        self.assertEqual(converter("2.5"), 2.5)
        with self.assertRaises(ValueError):
            converter("abc")


class TestProtocolo(unittest.TestCase):
    def test_operacoes_validas(self):
        self.assertEqual(servidor.processar_mensagem("soma 2 3"), "5")
        self.assertEqual(servidor.processar_mensagem("subtracao 5 3"), "2")
        self.assertEqual(servidor.processar_mensagem("multiplicacao 6 7"), "42")

    def test_decimais(self):
        self.assertEqual(servidor.processar_mensagem("soma 2.5 1"), "3.5")

    def test_operacao_invalida(self):
        self.assertEqual(servidor.processar_mensagem("divisao 4 2"), "Operação inválida!")

    def test_mensagem_malformada(self):
        self.assertTrue(servidor.processar_mensagem("soma 1").startswith("Erro:"))
        self.assertTrue(servidor.processar_mensagem("soma a b").startswith("Erro:"))


class TestClienteServidor(unittest.TestCase):
    """Sobe o servidor de verdade (porta livre escolhida pelo sistema)."""

    def test_ida_e_volta_pela_rede(self):
        pedidos = ["soma 2 3", "subtracao 5 3", "multiplicacao 6 7"]
        esperado = ["5", "2", "42"]
        with servidor.criar_servidor("127.0.0.1", 0) as srv:
            porta = srv.getsockname()[1]
            fio = threading.Thread(
                target=servidor.servir, args=(srv, len(pedidos)), daemon=True
            )
            fio.start()
            recebido = []
            for mensagem in pedidos:
                with socket.create_connection(("127.0.0.1", porta), timeout=5) as s:
                    s.send(mensagem.encode())
                    recebido.append(s.recv(1024).decode())
            fio.join(timeout=5)
        self.assertEqual(recebido, esperado)


if __name__ == "__main__":
    unittest.main()
