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
    app.run(port=5001)
