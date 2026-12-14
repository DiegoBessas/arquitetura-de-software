import socket

# Funções da calculadora
def soma(a, b):
    return a + b

def subtracao(a, b):
    # ERRO PROPOSITAL: deveria ser a - b
    return a + b  

# TODO: Aluno deve implementar
def multiplicacao(a, b):
    return a * b

# Configuração do servidor
HOST = "127.0.0.1"  
PORT = 5000         

server_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
server_socket.bind((HOST, PORT))
server_socket.listen()

print(f"Servidor iniciado em {HOST}:{PORT}")

while True:
    conn, addr = server_socket.accept()
    print(f"Conectado a {addr}")
    
    data = conn.recv(1024).decode()
    if not data:
        break

    try:
        operacao, a, b = data.split()
        a, b = int(a), int(b)

        if operacao == "soma":
            resultado = soma(a, b)
        elif operacao == "subtracao":
            resultado = subtracao(a, b)
        elif operacao == "multiplicacao":  # só funcionará quando o aluno implementar
            resultado = multiplicacao(a, b)
        else:
            resultado = "Operação inválida!"
    except Exception as e:
        resultado = f"Erro: {e}"

    conn.send(str(resultado).encode())
    conn.close()

