"""Teste de integração dos exercícios de microsserviços.

Sobe de verdade: cadastro (5000), três listagens (5001-5003) e o balanceador
(8080); exercita cada exercício e derruba serviços para ver o efeito.

Executar, nesta pasta:   pip install -r requirements.txt   e depois
                         python3 -m unittest -v
(as portas 5000-5003 e 8080 precisam estar livres)
"""
import os
import socket
import subprocess
import sys
import time
import unittest
from collections import Counter

import requests

AQUI = os.path.dirname(os.path.abspath(__file__))
CADASTRO = "http://127.0.0.1:5000"
BALANCEADOR = "http://127.0.0.1:8080"
PORTAS_LISTAGEM = [5001, 5002, 5003]


def esperar_porta(porta, limite=15):
    fim = time.time() + limite
    while time.time() < fim:
        with socket.socket() as s:
            s.settimeout(0.3)
            if s.connect_ex(("127.0.0.1", porta)) == 0:
                return
        time.sleep(0.2)
    raise RuntimeError(f"porta {porta} não abriu em {limite}s")


def iniciar(*args):
    return subprocess.Popen(
        [sys.executable, *args], cwd=AQUI,
        stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL,
    )


class TestMicroservicos(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.procs = {"cadastro": iniciar("servidor_cadastro.py")}
        for porta in PORTAS_LISTAGEM:
            cls.procs[porta] = iniciar("servidor_listagem.py", "--port", str(porta))
        cls.procs["lb"] = iniciar("balanceador.py")
        for porta in [5000, *PORTAS_LISTAGEM, 8080]:
            esperar_porta(porta)

    @classmethod
    def tearDownClass(cls):
        for proc in cls.procs.values():
            proc.terminate()
        for proc in cls.procs.values():
            proc.wait(timeout=5)

    def cadastrar(self, **campos):
        return requests.post(f"{CADASTRO}/cadastrar", json=campos, timeout=5)

    # Os testes rodam em ordem alfabética: os que derrubam serviços ficam por último.

    def test_1_cadastro_com_data_de_nascimento(self):
        r = self.cadastrar(nome="Lucas", email="lucas@email.com",
                           telefone="99999-9999", data_nascimento="1990-10-10")
        self.assertEqual(r.status_code, 201)

    def test_2_cadastro_sem_data_continua_valido(self):
        r = self.cadastrar(nome="Augusto", email="augusto@email.com", telefone="99999-9991")
        self.assertEqual(r.status_code, 201)

    def test_3_validacoes_da_data(self):
        invalida = self.cadastrar(nome="X", email="x@email.com", data_nascimento="10/10/1990")
        futura = self.cadastrar(nome="Y", email="y@email.com", data_nascimento="2999-01-01")
        sem_nome = self.cadastrar(email="z@email.com")
        repetido = self.cadastrar(nome="Lucas", email="lucas@email.com")
        self.assertEqual(
            [invalida.status_code, futura.status_code, sem_nome.status_code, repetido.status_code],
            [400, 400, 400, 400],
        )
        self.assertIn("AAAA-MM-DD", invalida.json()["erro"])
        self.assertIn("futuro", futura.json()["erro"])

    def test_4_listagem_inalterada_exibe_o_novo_campo(self):
        usuarios = requests.get("http://127.0.0.1:5001/listar", timeout=5).json()
        por_email = {u["email"]: u for u in usuarios}
        self.assertEqual(por_email["lucas@email.com"]["data_nascimento"], "1990-10-10")
        self.assertEqual(por_email["augusto@email.com"]["data_nascimento"], "Não informado")

    def test_5_round_robin_distribui_entre_as_tres_instancias(self):
        respostas = [requests.get(f"{BALANCEADOR}/listar", timeout=5) for _ in range(6)]
        self.assertTrue(all(r.status_code == 200 for r in respostas))
        instancias = [r.headers["X-Instancia"] for r in respostas]
        self.assertEqual(sorted(Counter(instancias).values()), [2, 2, 2])
        # em qualquer janela de 3 pedidos seguidos, as três instâncias aparecem
        self.assertEqual(len(set(instancias[:3])), 3)
        self.assertEqual(len(set(instancias[3:])), 3)

    def test_6_failover_quando_uma_instancia_cai(self):
        self.procs[5002].terminate()
        self.procs[5002].wait(timeout=5)
        respostas = [requests.get(f"{BALANCEADOR}/listar", timeout=5) for _ in range(6)]
        self.assertTrue(all(r.status_code == 200 for r in respostas))
        usadas = {r.headers["X-Instancia"] for r in respostas}
        self.assertEqual(usadas, {"127.0.0.1:5001", "127.0.0.1:5003"})

    def test_7_listagem_depende_do_cadastro(self):
        self.procs["cadastro"].terminate()
        self.procs["cadastro"].wait(timeout=5)
        r = requests.get("http://127.0.0.1:5001/listar", timeout=5)
        self.assertEqual(r.status_code, 500)
        self.assertIn("erro", r.json())


if __name__ == "__main__":
    unittest.main()
