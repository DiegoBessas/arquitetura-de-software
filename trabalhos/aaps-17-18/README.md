# AAPS 17/18: Cliente-servidor e modelo em camadas

Atividade escrita (questões dissertativas) sobre o **modelo cliente-servidor** e sua organização em
**camadas**, a partir de um cenário: um sistema de gestão de pedidos online, em que o cliente faz
pedidos por um aplicativo web e o servidor processa, acessa o banco de dados e devolve a confirmação.
Assunto das aulas [005](../slides/005-monolitico-e-camadas.pdf) e [011](../slides/011-arquitetura-mvc.pdf).

## Questões do enunciado

1. Qual é o modelo arquitetural do cenário e como as partes se comunicam?
2. Duas vantagens e duas desvantagens do modelo cliente-servidor.
3. Como o modelo em camadas se aplica dentro do cliente-servidor? Citar três camadas típicas e a função de cada uma.
4. Com o servidor em três camadas (apresentação, negócios, dados): (a) qual delas valida se o cliente tem
   saldo suficiente antes de confirmar o pedido? (b) por que não fazer essa validação na camada de dados?

## Estrutura

```
aaps-17-18/
├── README.md
├── material/
│   └── aaps-17-18-enunciado.pdf        # sem alterações
└── resolucao/
    └── aaps-17-18-diego.docx           # respostas do aluno, como entregues
```

## Respostas do aluno (resumo)

| Questão | Resposta |
|---|---|
| 1 | Modelo **cliente-servidor**. O cliente envia requisições pela rede (HTTP/HTTPS); o servidor processa, aplica a lógica de negócio, consulta o banco se preciso e devolve a resposta. Cita a comunicação síncrona e a assíncrona (notificações, WebSockets). |
| 2 | Vantagens: centralização de dados e lógica (controle, backup, segurança, atualizações) e escalabilidade e reutilização. Desvantagens: ponto único de falha ou sobrecarga, e dependência de rede e latência. |
| 3 | O servidor se organiza em camadas: **apresentação** (recebe requisições e formata dados), **negócios** (regras, cálculos, orquestração) e **dados** (persistência: consultas, gravações, transações). Benefícios: separação de responsabilidades, testes unitários mais fáceis e troca do banco sem afetar as regras. |
| 4a | **Camada de negócios**. A validação preliminar na interface é aceitável para a experiência do usuário, mas a definitiva fica no servidor. |
| 4b | A validação é regra de negócio; a camada de dados cuida da persistência. Regras complexas se expressam melhor na camada de negócios; regras no banco acoplam ao SGBD e dificultam migrar; a camada de negócios gera mensagens e códigos de erro adequados. Ressalva: *constraints*, transações e *locks* no banco podem complementar para garantir integridade com concorrência. |

## Conferência com as aulas

As respostas estão coerentes com o que os slides 005 e 011 apresentam: cliente-servidor com requisição e
resposta, três camadas (apresentação, negócio e dados) com a regra de negócio na camada intermediária. Nenhuma
questão tem resposta divergente do material. O arquivo do aluno **não foi alterado**.
