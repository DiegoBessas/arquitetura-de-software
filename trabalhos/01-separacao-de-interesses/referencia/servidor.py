"""Servidor da calculadora cliente-servidor (sockets TCP).

Resolução de referência escrita pelo Claude. Diferenças em relação ao
servidor original do professor:
  - as operações ficam em operacoes.py (separação de interesses);
  - o protocolo está em processar_mensagem(), que é testável sem rede;
  - o servidor só sobe quando o arquivo é executado (if __name__ == "__main__"),
    então importar este módulo, como faz o teste, não trava.
"""
import socket

from operacoes import OPERACOES, converter

HOST = "127.0.0.1"
PORT = 5000


def processar_mensagem(mensagem):
    """Recebe 'operacao a b' e devolve o texto da resposta."""
    try:
        operacao, a, b = mensagem.split()
        funcao = OPERACOES.get(operacao)
        if funcao is None:
            return "Operação inválida!"
        return str(funcao(converter(a), converter(b)))
    except ValueError as erro:
        return f"Erro: {erro}"


def criar_servidor(host=HOST, port=PORT):
    servidor = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    servidor.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
    servidor.bind((host, port))
    servidor.listen()
    return servidor


def servir(servidor, max_conexoes=None):
    """Atende conexões, uma por vez. Com max_conexoes=None, não termina."""
    atendidas = 0
    while max_conexoes is None or atendidas < max_conexoes:
        conexao, endereco = servidor.accept()
        with conexao:
            dados = conexao.recv(1024).decode()
            if dados:
                conexao.send(processar_mensagem(dados).encode())
        atendidas += 1


if __name__ == "__main__":
    with criar_servidor() as srv:
        print(f"Servidor iniciado em {HOST}:{PORT}")
        servir(srv)
