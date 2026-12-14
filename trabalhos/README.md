# Trabalhos e exercícios

Atividades da disciplina de Arquitetura de Software, na ordem em que aparecem no material.

| Pasta | Tema | Tipo | Material do professor | Resolução do aluno | Referência (Claude) |
|---|---|---|---|---|---|
| [00-trabalho-interdisciplinar](00-trabalho-interdisciplinar/) | Livro *O Domínio de Si Mesmo* (resumo SBC + mapa mental) | Grupo, escrita e apresentação | Sim | Resumo do grupo, sem os e-mails | Não |
| [01-separacao-de-interesses](01-separacao-de-interesses/) | Cliente-servidor com sockets (calculadora) | Código Python | Sim | Sim (original e corrigida) | Sim |
| [02-principios-de-arquitetura](02-principios-de-arquitetura/) | Modularidade, abstração, coesão e acoplamento | Código Python e questões | Sim | Sim (original e com 1 correção no .docx) | Sim |
| [03-adr](03-adr/) | Architecture Decision Records com `adr-tools` | Documentação | Sim | Sim, com o ADR 0003 redigido pelo Claude | Não |
| [04-monolitico-modular](04-monolitico-modular/) | LimeSurvey e Indico com proxy reverso | Grupo, implantação em Linux | Só o enunciado | Não recebida | Não |
| [05-microservicos](05-microservicos/) | Cadastro, listagem, escalabilidade e balanceador | Código Python (Flask) | Sim | Não recebida | Sim |
| [06-mvc](06-mvc/) | MVC em uma SPA | HTML e JavaScript | Sim | Não recebida | Sim |
| [aaps-17-18](aaps-17-18/) | Cliente-servidor e camadas | Questões escritas | Sim | Sim | Não |

## Convenção das subpastas

| Subpasta | O que tem | Quem escreveu |
|---|---|---|
| `material/` | Enunciados e código-base do professor | Professor. O conteúdo é idêntico ao original (conferido byte a byte); só os nomes foram padronizados. |
| `resolucao-original/` | O que o aluno entregou, exatamente como veio | Diego. Só existe nos trabalhos em que houve correção (01, 02 e 03). |
| `resolucao/` | O que o aluno entregou. Nos trabalhos 01, 02 e 03, **já com as correções** descritas no README de cada um | Diego, com os ajustes do Claude descritos. Os arquivos levam o sufixo `_diego` (ou `-diego`). |
| `referencia/` | Resoluções de comparação, testadas | Claude. Cada arquivo diz isso no cabeçalho. Não são do aluno. |

Os nomes foram padronizados (sem espaços, acentos nem caracteres especiais) para evitar problemas
em sistemas diferentes. As observações sobre cada arquivo estão no README do trabalho.

## Como rodar os exemplos

Cada README de trabalho tem os comandos. Em geral:

```bash
python3 -m unittest -v      # trabalhos 01, 02 (dentro de referencia/) e 05 (test_microservicos.py)
npm install && npm test     # trabalho 06 (dentro de referencia/)
```

Os trabalhos 05 e 06 usam bibliotecas externas (`flask`, `requests` e `jsdom`); as instruções
estão nos READMEs.
