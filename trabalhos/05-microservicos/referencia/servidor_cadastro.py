"""Microsserviço de cadastro (porta 5000).

Resolução de referência escrita pelo Claude para o exercício "Incluir Data de
Nascimento no Microsserviço". Mudanças em relação ao código do professor:
  1. lê o novo campo `data_nascimento`;
  2. valida o formato (AAAA-MM-DD) e que a data não está no futuro;
  3. guarda o campo junto dos demais.
O campo é opcional, para que os cadastros feitos antes da mudança continuem válidos.
"""
from datetime import date, datetime

from flask import Flask, request, jsonify

app = Flask(__name__)

# Banco de dados em memória (simulação)
usuarios = []


def validar_data_nascimento(valor):
    """Devolve (data, None) se válida, ou (None, mensagem_de_erro)."""
    try:
        data = datetime.strptime(valor, "%Y-%m-%d").date()
    except (TypeError, ValueError):
        return None, "data_nascimento deve estar no formato AAAA-MM-DD"
    if data > date.today():
        return None, "data_nascimento não pode estar no futuro"
    return data, None


@app.route('/cadastrar', methods=['POST'])
def cadastrar_usuario():
    dados = request.json
    nome = dados.get('nome')
    email = dados.get('email')
    telefone = dados.get('telefone', "Não informado")
    data_nascimento = dados.get('data_nascimento')  # novo campo

    if not nome or not email:
        return jsonify({"erro": "Nome e email são obrigatórios!"}), 400

    if data_nascimento is not None:
        _, erro = validar_data_nascimento(data_nascimento)
        if erro:
            return jsonify({"erro": erro}), 400

    # Verifica duplicação de email
    if any(usuario['email'] == email for usuario in usuarios):
        return jsonify({"erro": "Email já cadastrado!"}), 400

    usuarios.append({
        "nome": nome,
        "email": email,
        "telefone": telefone,
        "data_nascimento": data_nascimento or "Não informado",
    })
    return jsonify({"mensagem": "Usuário cadastrado com sucesso!"}), 201


@app.route('/usuarios', methods=['GET'])
def listar_usuarios():
    return jsonify(usuarios)


if __name__ == '__main__':
    app.run(port=5000)
