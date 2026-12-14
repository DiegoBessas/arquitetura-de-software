# Aula 008: diagramas de casos de uso (exercícios 1 e 2)

Resolução dos dois exercícios dos slides 37 a 39 da [aula 008](../../slides/008-casos-de-uso.pdf).

> **Escritos pelo Claude, não são do aluno.** Servem de comparação com a sua resolução.

| Arquivo | O que é |
|---|---|
| `exercicio1-videolocadora.png` / `.svg` | Diagrama do exercício 1 (imagem e versão vetorial). |
| `exercicio2-biblioteca.png` / `.svg` | Diagrama do exercício 2. |
| `exercicio1-videolocadora.puml`, `exercicio2-biblioteca.puml` | Código-fonte em [PlantUML](https://plantuml.com/pt/use-case-diagram). Colando o texto em um editor PlantUML, dá para editar e gerar de novo. |

Os `.png` e `.svg` foram gerados a partir dos `.puml` com o PlantUML, e eu abri as imagens para conferir.

## Exercício 1: videolocadora com cliente VIP e formas de pagamento

O enunciado pede para **atualizar** o diagrama do slide 36. Esse diagrama é uma imagem nos slides, então não
dá para editá-lo. O meu é um **recorte** só com a parte que as novas regras tocam (locação, devolução e pagamento),
com os mesmos nomes de casos de uso do slide.

| Regra do enunciado | Como foi modelada |
|---|---|
| Cliente VIP aluga sem limite; os demais, no máximo 3 fitas | `Cliente VIP` é uma especialização do ator `Cliente` (generalização). `Alugar Fita` **inclui** `Verificar Limite de Fitas`, e a regra do limite fica na legenda. |
| Pagamento na locação ou na devolução | `Alugar Fita` e `Devolver Fita` **incluem** `Efetuar Pagamento`. Pelo UML, "inclui" significa que o pagamento é parte do fluxo; a legenda diz que ele ocorre em um dos dois momentos. |
| Dinheiro, cartão de crédito ou cheque-vídeo | `Pagar em Dinheiro`, `Pagar com Cartão de Crédito` e `Pagar com Cheque-Vídeo` são **especializações** de `Efetuar Pagamento`. |
| Cheque-vídeo é comprado antecipadamente | Caso de uso próprio, `Comprar Cheque-Vídeo`. |
| Desconto especial com cheque-vídeo | `Pagar com Cheque-Vídeo` **inclui** `Aplicar Desconto Especial` (inclusão, porque o desconto sempre se aplica nesse caso). |

Decisões de modelagem que poderiam ser diferentes: o limite de fitas poderia ser uma `<<extend>>` ou um fluxo
alternativo dentro de `Alugar Fita` (o slide 29 fala dessa escolha entre fluxo alternativo e outros casos de uso).
O pagamento na locação ou na devolução também poderia ser modelado com `<<extend>>`.

## Exercício 2: sistema de biblioteca

| Regra do enunciado | Como foi modelada |
|---|---|
| Usuário pode ser aluno, professor ou funcionário | Ator `Usuário` com três especializações: `Aluno`, `Professor` e `Funcionário`. |
| O atendente também é funcionário da universidade | `Atendente` é uma especialização de `Funcionário`, então também é `Usuário`. |
| Reservar e cancelar reservas | `Reservar Publicação` e `Cancelar Reserva`, ligados ao `Usuário`. |
| Usuário precisa estar cadastrado | `Verificar Cadastro` é **incluído** por reservar, cancelar, emprestar e devolver. `Cadastrar Usuário` é feito pelo `Atendente`. |
| Emprestar, com reserva ou sem | `Emprestar Publicação`. Se havia reserva, `Cancelar Reserva` **estende** o empréstimo. |
| Devolução em atraso gera multa | `Pagar Multa` **estende** `Devolver Publicação` (só em caso de atraso) e **inclui** `Calcular Multa`. |

Também aqui há escolhas possíveis: por exemplo, fazer o `Atendente` participar de todos os casos de uso de balcão,
como foi feito com empréstimo e devolução, ou ligar apenas o `Usuário`. Confira com a sua resolução e com a do professor.
