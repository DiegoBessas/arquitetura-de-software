import socket

HOST = "127.0.0.1"  
PORT = 5000        

while True:
    print("\nCalculadora Cliente-Servidor")
    print("1. Soma")
    print("2. Subtração")
    print("3. Multiplicação (incompleta, aluno deve implementar)")
    print("4. Sair")
    opcao = input("Escolha uma opção: ")

    if opcao == "4":
        break

    a = input("Digite o primeiro número: ")
    b = input("Digite o segundo número: ")

    if opcao == "1":
        operacao = "soma"
    elif opcao == "2":
        operacao = "subtracao"
    elif opcao == "3":
        operacao = "multiplicacao"
    else:
        print("Opção inválida!")
        continue

    # Enviar requisição ao servidor
    with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as s:
        s.connect((HOST, PORT))
        mensagem = f"{operacao} {a} {b}"
        s.send(mensagem.encode())

        resposta = s.recv(1024).decode()
        print(f"Resultado: {resposta}")
# Nenhuma alteração necessária, pois o cliente já suporta soma, subtração e multiplicação.
