"""Balanceador de carga (porta 8080) para as instâncias do serviço de listagem.

Resolução de referência escrita pelo Claude para o exercício "Balanceamento de
carga". Usa o algoritmo round-robin, como no enunciado, e acrescenta duas coisas:
  - failover: se a instância da vez não responde, tenta a próxima, de modo que
    uma queda não vira erro para o cliente (o benefício "Resiliência" do PDF);
  - o cabeçalho X-Instancia, que mostra qual instância respondeu (para observar
    a distribuição sem olhar o terminal de cada servidor).
"""
import threading

from flask import Flask, jsonify
import requests

app = Flask(__name__)

# Instâncias do serviço de listagem
INSTANCIAS = [
    "http://127.0.0.1:5001/listar",
    "http://127.0.0.1:5002/listar",
    "http://127.0.0.1:5003/listar",
]

_trava = threading.Lock()
_proxima = 0


def ordem_de_tentativa():
    """Round-robin: começa pela instância da vez e segue a ordem circular."""
    global _proxima
    with _trava:
        inicio = _proxima
        _proxima = (_proxima + 1) % len(INSTANCIAS)
    return [INSTANCIAS[(inicio + i) % len(INSTANCIAS)] for i in range(len(INSTANCIAS))]


@app.route('/listar', methods=['GET'])
def balancear_listagem():
    for url in ordem_de_tentativa():
        try:
            resposta = requests.get(url, timeout=2)
        except requests.RequestException:
            continue  # instância fora do ar: tenta a próxima da fila
        saida = jsonify(resposta.json())
        saida.status_code = resposta.status_code
        saida.headers["X-Instancia"] = url.split("//")[1].split("/")[0]
        return saida
    return jsonify({"erro": "Nenhuma instância de listagem disponível"}), 503


if __name__ == '__main__':
    app.run(port=8080)
