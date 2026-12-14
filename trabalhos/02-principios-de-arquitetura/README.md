# Trabalho 02: Princípios de arquitetura (sistema de pedidos de restaurante)

Trabalho sobre os princípios da aula 003, aplicados a um pequeno sistema de pedidos de restaurante
em Python. O professor forneceu o código (`restaurante/`); o aluno **analisa e responde** cinco
questões sobre ele.

O sistema deve ter módulos separados por responsabilidade, usar abstrações, aplicar separação de
interesses, ter alta coesão e baixo acoplamento.

## Questões do enunciado

1. **Modularidade:** como a divisão em `menu.py`, `pedido.py` e `pagamento.py` contribui?
2. **Abstração:** de que forma a classe `ItemMenu` é uma abstração?
3. **Separação de interesses:** que parte define itens e preços, calcula o pedido e processa o pagamento?
4. **Alta coesão e baixo acoplamento:** um exemplo de cada, no código.
5. **Extensibilidade:** onde alterar para adicionar o PIX? Isso impacta os outros módulos?

## Estrutura

```
02-principios-de-arquitetura/
├── README.md
├── material/                          # enunciado e código do professor, sem alterações
│   ├── trabalho02-enunciado.pdf
│   └── restaurante/  (menu.py, pedido.py, pagamento.py, main.py)
├── resolucao/                         # arquivos do aluno; só o .docx foi corrigido (ver o ponto 1 abaixo)
│   ├── respostas-trabalho02-diego.docx
│   ├── menu_diego.py
│   ├── pedido_diego.py
│   ├── pagamento_diego.py
│   ├── main_diego.py
│   └── __init__diego.py
├── resolucao-original/                # os arquivos do aluno exatamente como foram entregues
└── referencia/                        # resolução de referência, escrita pelo Claude (não é do aluno)
    ├── menu.py, pedido.py, pagamento.py, main.py
    └── test_restaurante.py
```

## A resolução do aluno

### O código

Comparei os arquivos do aluno com os do professor: `menu_diego.py` e `pagamento_diego.py` são
**idênticos** aos originais; `pedido_diego.py` e `main_diego.py` mudam apenas os `import`, para os
nomes com o sufixo `_diego`. O `__init__diego.py` reúne o mesmo roteiro do `main_diego.py` dentro de
uma função `main()`. Executados, ambos imprimem o cardápio, o total de R$ 48,00 e a confirmação do
pagamento no cartão.

### As respostas (`respostas-trabalho02-diego.docx`)

Conferi cada resposta contra o código:

| Questão | Resposta do aluno, em resumo | Conferência no código |
|---|---|---|
| 1. Modularidade | Cada módulo cuida de uma parte (cardápio, pedido, pagamento), o que facilita manutenção, teste e evolução independente. | Confere. |
| 2. Abstração | `ItemMenu` representa um item do mundo real com o essencial (nome e preço), escondendo detalhes. | Confere. |
| 3. Separação de interesses | Itens e preços: `Menu` e `ItemMenu`. Cálculo: `Pedido.calcular_total`. Pagamento: `Pagamento`. | Confere. |
| 4. Coesão e acoplamento | Coesão: `Pedido` só gerencia itens e cálculos. Acoplamento: `Pagamento` recebe só o valor (`float`), sem conhecer `Pedido` nem `Menu`. | Confere: em `main_diego.py`, o `Pagamento` é criado com `pedido.calcular_total()`. |
| 5. Extensibilidade | Alterar `Pagamento.processar` com um novo `elif`; os outros módulos não são afetados. | Funciona e confere: nenhum outro módulo precisa mudar. Ver o ponto 4 abaixo. |

## Pontos de atenção

Os arquivos `.py` do aluno não foram alterados. No `.docx` foi feita **uma única correção** (ponto 1);
a entrega original está em `resolucao-original/`.

| # | Observação |
|---|---|
| 1 | **Corrigido em `resolucao/`.** O exemplo de código do PIX no `.docx` usava aspas tipográficas e um espaço depois do `f`: `return f “Pagamento de R$ ... via PIX confirmado.”`. Colado num arquivo `.py`, dava `SyntaxError: invalid character '“'`. Foi trocado por aspas retas, `return f"Pagamento de R$ {self.valor:.2f} via PIX confirmado."`, e só esse parágrafo mudou (conferi parágrafo a parágrafo contra o original). O texto da resposta e a ideia (alterar `Pagamento.processar`) estão como o aluno escreveu. |
| 2 | O arquivo `__init__diego.py` não funciona como `__init__.py` de pacote: o nome `__init__` é o que o Python reserva para essa função, e com o sufixo `_diego` ele é só um script. Funciona como script, como verifiquei. |
| 3 | Sobre a resposta 4: `Pedido` importa `ItemMenu` do módulo de menu (só para a anotação de tipo). É uma dependência leve, mas existe: a afirmação de que os módulos não se conhecem vale para o `Pagamento`, não para o `Pedido`. |
| 4 | O enunciado fala em "interfaces simples" e em módulos que se comunicam por interfaces. Com o `elif`, adicionar um método exige **editar uma classe que já existe** (`Pagamento`). A pasta `referencia/` mostra outra forma, em que o PIX entra sem alterar nenhuma classe existente. |

## Resolução de referência (`referencia/`)

> Escrita pelo Claude, **não é do aluno**.

Mostra a extensibilidade da questão 5 de outra forma, com o padrão **Strategy**: `MetodoPagamento`
é um contrato (classe abstrata) e `Dinheiro`, `Cartao` e `Pix` o cumprem. Para suportar o PIX,
só foi acrescentada a classe `Pix`; `Pagamento`, `Dinheiro`, `Cartao`, `Pedido` e `Menu` ficaram
como estavam. Isso é o princípio aberto/fechado: aberto para extensão, fechado para modificação.

A troca tem um custo: quem chama passa um objeto (`Pix()`) em vez de uma string (`"pix"`). Para um
sistema pequeno como este, o `elif` do aluno é mais simples e perfeitamente adequado; a
referência vale como comparação.

### Como executar

```bash
cd referencia
python3 main.py                  # imprime o cardápio, o total e o pagamento (cartão e PIX)
python3 -m unittest -v           # 5 testes
```

Resultado dos testes na verificação: `Ran 5 tests ... OK` (executado duas vezes).

## Conceitos praticados

Modularidade, abstração, separação de interesses, coesão e acoplamento (slide da aula
[003](../../slides/003-conceitos.pdf)).
