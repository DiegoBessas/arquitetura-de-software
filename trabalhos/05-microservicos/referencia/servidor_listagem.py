"""Microsserviço de listagem.

Resolução de referência escrita pelo Claude para o exercício "Escalabilidade".
A única mudança em relação ao código do professor é aceitar a porta por
argumento (--port), para rodar várias instâncias. Note o `import argparse`:
o trecho do PDF importa `sys`, mas usa `argparse`.
"""
import argparse

from flask import Flask, jsonify
import requests

app = Flask(__name__)

# Endpoint do serviço de cadastro
CADASTRO_URL = "http://127.0.0.1:5000/usuarios"


@app.route('/listar', methods=['GET'])
def listar_usuarios():
    try:
        resposta = requests.get(CADASTRO_URL)
        if resposta.status_code == 200:
            usuarios = resposta.json()
            return jsonify(usuarios), 200
        else:
            return jsonify({"erro": "Erro ao buscar usuários!"}), resposta.status_code
    except Exception as e:
        return jsonify({"erro": str(e)}), 500


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description="Servidor de listagem")
    parser.add_argument('--port', type=int, default=5001, help='Porta do servidor')
    args = parser.parse_args()
    app.run(port=args.port)
