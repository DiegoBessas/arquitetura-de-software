# Pontos de atenção nos slides

Os PDFs desta pasta são **o material do professor, sem nenhuma alteração**. Este arquivo apenas
registra o que encontrei ao ler os slides: erros de digitação, termos que merecem cuidado e
trechos que confundem. A numeração é a da **página do PDF** (que coincide com o número impresso
no slide, nos casos em que o slide é numerado).

Nada aqui é crítica ao professor: a maior parte são deslizes de digitação ou de montagem dos
slides, comuns em material que é adaptado de outras fontes (as aulas 009 e 010 dizem ter sido
adaptadas de materiais de outros professores). A tabela serve para quem for estudar não
decorar um erro por engano.

## Erros de digitação e de rótulo

| Aula | Página | O que aparece | Observação |
|---|---|---|---|
| 004 | 16 | Título "Requisitos NÃO Funcionais (**RF**)" | A sigla de requisitos não funcionais é **RNF**. RF é a de requisitos funcionais, usada na página anterior. |
| 006 | 18 | Relacionamento `<<inclue>>` no diagrama de casos de uso | O estereótipo correto é `<<include>>`, como escrito no texto da página 30 da mesma aula. |
| 006 | 14 | Valor etiquetado `data=12/105/2004` | A data é inválida: não existe mês 105. Provavelmente era `12/10/2004`. |
| 009 | 12 | "Nessa disciplina serão estudados os **dosis** primeiros" | Quis dizer "os dois primeiros" (sequência e comunicação). |
| 009 e 010 | 49 | Referência "**GRAIG, Larman**" | O autor é **Craig Larman** (em ABNT: LARMAN, Craig). O nome e o sobrenome estão trocados. |
| 011 | 15 | "Squeack/smaltak" | São **Squeak** e **Smalltalk**. |
| 011 | 58 a 60 | "A JAX" | É **AJAX**, sem espaço. |
| 011 | 60 | `templates/intex.html` | Deve ser `index.html`, que é o nome usado no restante do exemplo. |
| 011 | 28, 37 a 40 | "Single Pages Applications" | O termo usual é **Single Page Application** (SPA), no singular. |
| 011 | 35 | "entre navegador e servidor **We**" | Falta o "b" de "Web". |
| 007 | 6 | "O **esmo** acontece quando desenvolvemos software" | "O mesmo". |
| 003 | 8 | "Princípio de **pascoal**" e "arquietura" | É o princípio de **Pascal** (da física, usado como analogia para o conceito de "princípio"); e "arquitetura". |
| 003 | 9 | "Princípio da **modularide**" | "modularidade". |
| 001 | 33 a 36 | "Ferramentas para arquitetura de **sowftware**" | "software". |
| 005 | 12 e 13 | "Rebuild e **redploy**" | "redeploy". |

## Slide repetido por engano

| Aula | Página | Observação |
|---|---|---|
| 005 | 67 | O último slide ("Visão de Processo", do modelo 4+1) é o mesmo da aula 004 (página 33) e não tem relação com monolítico e camadas. |
| 007 | 29 | Idem: o último slide repete a "Visão de Processo" da aula 004. |

## Trechos que merecem cuidado na hora de estudar

| Aula | Página | O que aparece | Observação |
|---|---|---|---|
| 010 | 11, 32 a 35 | "TPV - Total Payment Volume (Volume Total de Pagamentos)" | No exemplo, o `:TPV` é o equipamento onde a venda é registrada (a `Venda` é "capturada em" um TPV e tem o método `totalizarVenda()`). Nesse contexto, TPV costuma significar **Terminal de Ponto de Venda**. "Total Payment Volume" é outra coisa (uma métrica do setor de pagamentos). Convém confirmar com o professor qual significado vale na disciplina. |
| 003 | 14 a 16 e 18 a 20 | Títulos "Tipos de Acoplamento" e "Tipos de coesão" | O conteúdo lista **graus** (baixo/alto acoplamento; alta/baixa coesão), e não tipos. Os tipos clássicos (por exemplo, acoplamento por dados, por controle, por conteúdo) não aparecem. |
| 003 | 42 | **DAO** e **Singleton** listados como "padrões arquiteturais" | Em boa parte da literatura são considerados **padrões de projeto** (nível de design), e não padrões arquiteturais. O próprio slide ressalva o Singleton ("quando aplicado em arquitetura"). A fronteira entre os dois depende do autor. |
| 007 | 16 | "A ponta da seta aponta o componente dependente para aquele do qual ele é dependente" | A frase é confusa. Na dependência `<<use>>`, a seta **parte** do componente que depende e **chega** ao componente do qual ele depende. |
| 011 | 50 | "As MPAs são mais difíceis de desenvolver do que as SPAs" | Afirmação que depende do contexto, e muitos autores dizem o contrário (em SPAs há mais código de cliente para gerenciar). Vale confirmar com o professor. |

## Perguntas e exercícios deixados em aberto nos slides

| Aula | Página | Observação |
|---|---|---|
| 001 | 5 a 7 | A pergunta "partindo de uma das margens, pode-se encontrar um percurso que passe somente uma vez em cada ponte e retorne ao ponto de partida?" aparece com o mapa de Königsberg (página 6) e o grafo das pontes (página 7), mas sem resposta. É o problema das **sete pontes de Königsberg**, resolvido por Euler: a resposta é **não**. |
| 008 | 37 a 39 | Os exercícios 1 (videolocadora com cliente VIP e formas de pagamento) e 2 (sistema de biblioteca) pedem diagramas de casos de uso e não trazem solução. |
| 001 | 38 a 40 | O exercício de escrever um script (shell ou PowerShell) que desenhe a arquitetura dos componentes de uma casa mostra, nas páginas 39 e 40, um exemplo de script. Fica para o aluno escrever o seu. |

Nos slides da aula 002 (páginas 32 a 39), cada questão de concurso aparece duas vezes: na segunda,
a alternativa correta fica em negrito. Não há erro ali; só convém saber que o gabarito está no
segundo slide de cada par.
