# Trabalho 01: Separação de interesses (cliente-servidor com calculadora)

Trabalho prático em Python sobre arquitetura cliente-servidor com **sockets TCP**. O professor
forneceu uma calculadora distribuída incompleta (`servidor.py` e `cliente.py`); o aluno deve
corrigir um erro, completar uma função, separar as responsabilidades e testar.

## O que o enunciado pede

1. Executar o código fornecido e verificar a soma e a subtração.
2. Identificar o erro proposital na subtração e corrigi-lo.
3. Implementar a multiplicação no servidor.
4. Separar as funções de soma, multiplicação e subtração.
5. Garantir que o cliente envie a multiplicação e receba o resultado.
6. Testar todas as operações, com **teste automatizado** (por exemplo, `unittest`).

Critérios de avaliação: correção da subtração, multiplicação correta, comunicação cliente-servidor
funcionando e clareza e organização do código.

## Estrutura

```
01-separacao-de-interesses/
├── README.md
├── material/                       # enunciado e código-base do professor, sem alterações
│   ├── trabalho01-enunciado.pdf
│   ├── cliente.py
│   └── servidor.py
├── resolucao/                      # versão do aluno JÁ CORRIGIDA (ver "Correções aplicadas")
│   ├── operacoes_diego.py          # novo: as três operações, separadas do servidor
│   ├── servidor_diego.py
│   ├── cliente_diego.py
│   └── test_calculadora_diego.py
├── resolucao-original/             # os arquivos do aluno exatamente como foram entregues
│   ├── servidor_diego.py
│   ├── cliente_diego.py
│   └── test_calculadora_diego.py   # no original, o arquivo se chamava "import unittest.py"
└── referencia/                     # resolução de referência, escrita pelo Claude (não é do aluno)
    ├── operacoes.py
    ├── servidor.py
    ├── cliente.py
    └── test_calculadora.py
```

## O que o aluno entregou (`resolucao-original/`)

Em relação ao código do professor, os arquivos do aluno mudam o seguinte:

| Arquivo | O que mudou |
|---|---|
| `servidor_diego.py` | `subtracao` passou de `a + b` para `a - b`. Foram removidos os comentários "ERRO PROPOSITAL" e "TODO". |
| `cliente_diego.py` | Só um comentário no fim: o cliente já suportava as três operações. |
| `test_calculadora_diego.py` | Teste com `unittest` para `soma`, `subtracao` e `multiplicacao`, importando as funções de `servidor_diego`. |

O servidor do professor já trazia `multiplicacao` implementada (o comentário "TODO" estava
desatualizado), então a mudança de comportamento é a da subtração.

### Resultado verificado

Executei o servidor e enviei pedidos pelo protocolo do cliente (`operacao a b`):

| Pedido | Resposta |
|---|---|
| `soma 2 3` | `5` |
| `subtracao 5 3` | `2` |
| `subtracao 0 1` | `-1` |
| `multiplicacao 6 7` | `42` |
| `multiplicacao -2 3` | `-6` |
| `divisao 4 2` | `Operação inválida!` |

A subtração está correta e a multiplicação funciona, tanto na versão original quanto na corrigida.

## Correções aplicadas (`resolucao/`)

Na versão entregue havia pontos que impediam os testes de funcionar e deixavam o requisito 4 do enunciado
("separar as funções") só parcialmente atendido. A pasta `resolucao/` tem a versão com estes ajustes;
a entrega original está intacta em `resolucao-original/`.

| # | Problema na entrega | Correção em `resolucao/` |
|---|---|---|
| 1 | `test_calculadora_diego.py` fazia `from servidor_diego import ...`, e o servidor subia e entrava no `while True` **no momento da importação** (sem `if __name__ == "__main__"`). O teste **não terminava**: com limite de 8 segundos, o processo foi interrompido sem rodar nenhum teste. | O servidor ficou dentro da função `iniciar_servidor()`, chamada só sob `if __name__ == "__main__":`. |
| 2 | As funções de soma, subtração e multiplicação continuavam no mesmo arquivo do servidor de sockets. | Foram para o módulo `operacoes_diego.py`, que o servidor e o teste importam. |
| 3 | O menu do cliente ainda mostrava "3. Multiplicação (incompleta, aluno deve implementar)". | Texto trocado para "3. Multiplicação". |
| 4 | O arquivo de teste se chamava `import unittest.py` (com espaço), que não pode ser importado nem descoberto por `python -m unittest`. | Renomeado para `test_calculadora_diego.py` (já tinha sido renomeado na `resolucao-original/`, só o nome). |

A lógica não mudou. Verificado: os mesmos pedidos da tabela acima dão as mesmas respostas com o servidor
corrigido, e `python3 -m unittest -v` em `resolucao/` roda os 3 testes e termina (OK).

Limitação que **não** foi alterada, por não ser pedida no enunciado: os números são lidos com `int()`,
então `soma 2.5 1` devolve `Erro: invalid literal for int() with base 10: '2.5'`.

### Como executar a versão corrigida

```bash
cd resolucao
python3 -m unittest -v                 # testes
python3 servidor_diego.py              # um terminal
python3 cliente_diego.py               # outro terminal
```

## Resolução de referência (`referencia/`)

> Escrita pelo Claude, **não é do aluno**. Serve de comparação.

- `operacoes.py`: as três operações e a conversão dos números (inteiro quando possível, senão decimal).
- `servidor.py`: o protocolo está em `processar_mensagem()` (testável sem rede); o servidor só
  sobe quando o arquivo é executado, então importá-lo não trava.
- `cliente.py`: igual ao do professor, com o texto do menu atualizado.
- `test_calculadora.py`: 9 testes. Cobrem as operações, o protocolo (incluindo decimais, operação
  inválida e mensagem malformada) e uma ida e volta real pela rede, com o servidor em uma porta
  livre escolhida pelo sistema.

### Como executar

```bash
cd referencia

# testes automatizados (não precisa de nada instalado além do Python 3)
python3 -m unittest -v

# usar a calculadora: um terminal para o servidor e outro para o cliente
python3 servidor.py
python3 cliente.py
```

Resultado dos testes na verificação: `Ran 9 tests ... OK` (executado duas vezes).

## Conceitos praticados

Separação de interesses (cálculo, protocolo e rede em partes distintas), arquitetura
cliente-servidor com sockets, e teste automatizado de uma lógica que não depende da rede. Estes
temas aparecem nos slides das aulas [003](../../slides/003-conceitos.pdf) e
[011](../../slides/011-arquitetura-mvc.pdf).
