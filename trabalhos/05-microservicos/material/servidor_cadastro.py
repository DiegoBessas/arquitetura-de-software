from flask import Flask, request, jsonify

app = Flask(__name__)

# Banco de dados em memória (simulação)
usuarios = []

@app.route('/cadastrar', methods=['POST'])
def cadastrar_usuario():
    dados = request.json
    nome = dados.get('nome')
    email = dados.get('email')
    telefone = dados.get('telefone', "Não informado")

    if not nome or not email:
        return jsonify({"erro": "Nome e email são obrigatórios!"}), 400

    # Verifica duplicação de email
    if any(usuario['email'] == email for usuario in usuarios):
        return jsonify({"erro": "Email já cadastrado!"}), 400

    usuarios.append({"nome": nome, "email": email, "telefone": telefone})
    return jsonify({"mensagem": "Usuário cadastrado com sucesso!"}), 201

@app.route('/usuarios', methods=['GET'])
def listar_usuarios():
    return jsonify(usuarios)

if __name__ == '__main__':
    app.run(port=5000)
