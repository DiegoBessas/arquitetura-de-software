# Trabalho 05: Microsserviços (cadastro, listagem, escalabilidade e manutenção)

Sequência de quatro exercícios práticos, em Python com Flask, sobre arquitetura de microsserviços:
dois serviços que se comunicam por HTTP, múltiplas instâncias de um deles, um balanceador de carga e uma
mudança isolada em um serviço.

> **Neste repositório não há resolução do aluno para este trabalho.** Os arquivos recebidos foram
> os quatro PDFs de exercício e o código-base do professor (`servidor_cadastro.py` e
> `servidor_listagem.py`), sem o sufixo `_diego` que identificou os arquivos do aluno nos outros
> trabalhos. A pasta `referencia/` traz uma **resolução escrita pelo Claude**, e não é do aluno.

## Os quatro exercícios

| PDF | O que pede |
|---|---|
| `exercicio-microservico.pdf` | Subir o **serviço de cadastro** (porta 5000) e o **serviço de listagem** (porta 5001), cadastrar usuários com `curl` e listar. Mostra que a listagem **depende** do cadastro e o que acontece quando um deles cai. |
| `exercicio-escalabilidade.pdf` | Fazer o servidor de listagem aceitar a porta por argumento (`--port`), subir três instâncias (5001, 5002, 5003) e responder três tarefas: independência e comunicação entre os servidores, escalabilidade e manutenção. |
| `exercicio-balanceamento-de-carga.pdf` | Criar um **balanceador** na porta 8080 que distribui as requisições entre as três instâncias, com **round-robin**. |
| `exercicio-manutencao.pdf` | Acrescentar o campo **data de nascimento** só no serviço de cadastro, sem mexer na listagem; testar e responder três questões. |

## Estrutura

```
05-microservicos/
├── README.md
├── material/                       # sem alterações
│   ├── exercicio-microservico.pdf
│   ├── exercicio-escalabilidade.pdf
│   ├── exercicio-balanceamento-de-carga.pdf
│   ├── exercicio-manutencao.pdf
│   ├── servidor_cadastro.py        # código-base: cadastro (porta 5000)
│   └── servidor_listagem.py        # código-base: listagem (porta 5001)
└── referencia/                     # escrito pelo Claude (não é do aluno)
    ├── requirements.txt
    ├── servidor_cadastro.py
    ├── servidor_listagem.py
    ├── balanceador.py
    └── test_microservicos.py
```

## Resolução de referência (`referencia/`)

> Escrita pelo Claude, **não é do aluno**.

| Arquivo | O que faz |
|---|---|
| `servidor_cadastro.py` | O código do professor com o campo opcional `data_nascimento`: se vier, precisa estar no formato `AAAA-MM-DD` e não pode estar no futuro; se não vier, fica "Não informado" (como o telefone). |
| `servidor_listagem.py` | O código do professor com `import argparse` e a opção `--port` (padrão 5001). |
| `balanceador.py` | Balanceador na porta 8080 com round-robin e **failover**. Acrescenta o cabeçalho `X-Instancia` na resposta, que diz qual instância atendeu, e devolve 503 se nenhuma responder. |
| `test_microservicos.py` | 7 testes de integração, com os serviços reais subindo como processos. |
| `requirements.txt` | `flask` e `requests`. |

### Como executar

```bash
cd referencia
pip install -r requirements.txt

# um terminal por comando
python3 servidor_cadastro.py                 # porta 5000
python3 servidor_listagem.py --port 5001
python3 servidor_listagem.py --port 5002
python3 servidor_listagem.py --port 5003
python3 balanceador.py                       # porta 8080

curl -X POST http://127.0.0.1:5000/cadastrar -H "Content-Type: application/json" \
     -d '{"nome":"Lucas","email":"lucas@email.com","telefone":"99999-9999","data_nascimento":"1990-10-10"}'
curl -i http://127.0.0.1:8080/listar         # repita e observe o cabeçalho X-Instancia

# testes (usam as portas 5000 a 5003 e 8080; elas precisam estar livres)
python3 -m unittest -v test_microservicos.py
```

Resultado dos testes na verificação: 7 testes OK, em duas execuções seguidas, e as portas ficaram
livres ao final.

## Respostas às questões, com base no que foi verificado

**Manutenção, Tarefa 2: por que a listagem continuou funcionando depois da mudança?** Porque o serviço
de listagem só repassa o JSON que recebe do cadastro (`/usuarios`) e não interpreta os campos.
Um campo novo no cadastro aparece na listagem sem que o código dela mude. O contrato entre os dois é
"uma lista de objetos JSON", não "nome, email e telefone". Isso vale enquanto a mudança **só acrescenta**
campos; remover ou renomear um campo existente quebraria quem depende dele.

**Escalabilidade, Tarefa 1: independência e comunicação.** Cada serviço roda em seu processo e sua
porta e se comunica por HTTP. O cadastro pode cair e a listagem continua de pé, mas
devolve erro 500 (o `servidor_listagem.py` captura a exceção e a repassa). A listagem **depende** do
cadastro para ter o que mostrar, o que é a "dificuldade" do primeiro PDF.

## Pontos de atenção nos PDFs

Observações sobre o material do professor, que **não foi alterado**:

| # | Observação |
|---|---|
| 1 | No `exercicio-escalabilidade.pdf`, o trecho de código importa `sys` (`import sys`), mas usa `argparse`. Executado assim, dá `NameError: name 'argparse' is not defined`. O correto é `import argparse`. |
| 2 | No mesmo PDF, o rótulo da primeira tarefa está escrito "Tafera 1". |
| 3 | O código do balanceador (`lb.py`) aparece nos PDFs como **imagem**. Transcrevi e executei: ele faz round-robin **sem failover**. Com a instância 5002 parada, 6 requisições ao balanceador responderam 200, 500, 200, 200, 500, 200, ou seja, as que caíam na instância parada voltavam com erro. O PDF lista "Resiliência" como benefício ("se uma instância falhar, o balanceador pode redirecionar..."), e isso só acontece se o balanceador tentar a instância seguinte. O `referencia/balanceador.py` faz isso. |
| 4 | O `exercicio-escalabilidade.pdf` já cadastra um usuário com `data_nascimento` (passo 3), antes de o campo ser criado no `exercicio-manutencao.pdf`. Com o cadastro do professor, o campo é ignorado sem erro. |
| 5 | O código-base do cadastro guarda tudo em memória: reiniciar o serviço apaga os usuários, e cada instância teria a sua cópia se fossem duplicadas. Faz sentido para o exercício, mas é uma limitação de uma "simulação". |

## Relação com as aulas

Microsserviços são citados nos slides [001](../../slides/001-apresentacao-da-disciplina.pdf),
[003](../../slides/003-conceitos.pdf), [005](../../slides/005-monolitico-e-camadas.pdf) e
[011](../../slides/011-arquitetura-mvc.pdf), mas não há aula dedicada. Este trabalho é a parte prática do tema.
