# Slides das aulas

Os 11 PDFs desta pasta são os slides do professor **Marco Túlio**, **sem alterações** (cada arquivo
é idêntico, byte a byte, ao original; só os nomes foram padronizados, sem espaços nem acentos).
Os pontos de atenção que encontrei ao ler o material estão em [`errata-slides.md`](errata-slides.md).

## Índice das aulas

| Aula | Slides | Páginas | O que a aula cobre |
|---|---|---|---|
| 001 | [Apresentação da disciplina](001-apresentacao-da-disciplina.pdf) | 41 | A palavra "arquitetura" em vários contextos (edifícios, navios, organizações, computadores, sistemas operacionais, redes). Definição de arquitetura de software, requisitos funcionais x não funcionais, analogia arquiteto x programador, ferramentas do arquiteto (modelagem, documentação, versionamento, CI/CD, monitoramento) e objetivo da disciplina. |
| 002 | [Nivelamento](002-nivelamento.pdf) | 40 | Software, tipos de software, algoritmos e estruturas de dados. Processo de desenvolvimento (papel, atividade, artefato), atividades genéricas segundo Pressman e Sommerville, requisitos funcionais e não funcionais, projeto, validação e evolução. Processos dirigidos a planos x ágeis. Quatro questões de concurso. |
| 003 | [Conceitos](003-conceitos.pdf) | 44 | Importância da arquitetura e diferença entre arquitetura e design. Princípios: modularidade, abstração, separação de interesses, acoplamento, coesão, encapsulamento. Escalabilidade vertical e horizontal. Componente x módulo, interfaces e contrato de interface, comunicação síncrona e assíncrona. Estilos x padrões arquiteturais. |
| 004 | [Projetos](004-projetos.pdf) | 33 | O projeto arquitetural e seu ciclo de vida. Entradas (requisitos, restrições tecnológicas, contexto organizacional) e saídas (modelos e diagramas, estilos e padrões, decisões registradas, visões arquiteturais). ADR e `adr-tools`. O modelo 4+1 de Kruchten. |
| 005 | [Monolítico e camadas](005-monolitico-e-camadas.pdf) | 67 | Histórico das primeiras arquiteturas. Arquitetura monolítica: características, rebuild e redeploy, acoplamento, vantagens e desvantagens, casos reais. Arquitetura em camadas (3, 4 e 5 camadas), benefícios e limitações. Exemplo do restaurante: do código "espaguete" ao monólito e às camadas. |
| 006 | [UML](006-uml.pdf) | 39 | Projeto orientado a objetos e origem da UML. Elementos da UML e tipos de diagrama (estruturais e comportamentais). Diagrama de casos de uso: atores, casos de uso, associação, generalização, `include`, `extend` e fronteira do sistema. |
| 007 | [Componentes](007-componentes.pdf) | 29 | Diagrama de componentes: notação, interfaces fornecidas e requeridas, dependência, portas e conectores (assembly e delegation). Exemplo de sistema de biblioteca. |
| 008 | [Casos de uso](008-casos-de-uso.pdf) | 39 | Estudo de caso de uma videolocadora: identificar atores e casos de uso, refinar com `include`, `extend` e generalização, descrever casos de uso (pré e pós-condições) e agrupá-los em pacotes. Dois exercícios. |
| 009 | [Interação: diagrama de sequência](009-modelagem-interacao-sequencia.pdf) | 49 | Realização de caso de uso e tipos de diagrama de interação. Diagrama de sequência: atores, objetos, linhas de vida, mensagens (simples, síncrona, assíncrona, retorno, autochamada), criação e destruição de objetos, foco de controle e passos de construção. |
| 010 | [Comunicação](010-modelagem-comunicacao.pdf) | 49 | Diagrama de comunicação: ligações, numeração e aninhamento de mensagens, mensagens condicionais, iteração, multiobjetos. Exemplo do TPV. Sequência x comunicação, diagrama de visão geral de interação e procedimento de construção do modelo de interação. |
| 011 | [Arquitetura MVC](011-arquitetura-mvc.pdf) | 61 | Arquitetura cliente-servidor (componentes, 2, 3 e N camadas). Padrão MVC (origem no Smalltalk-80), vantagens e diferença entre MVC e três camadas. MVC web x aplicações de página única (SPA) x aplicações de várias páginas (MPA), com exemplos em Flask. |

## Exercícios propostos nos próprios slides

| Aula | Páginas | Exercício | Situação |
|---|---|---|---|
| 001 | 38 a 40 | Escrever um script (shell ou PowerShell) que desenhe a arquitetura inicial dos componentes de uma casa. | Os slides mostram um exemplo de cada. Há uma resolução de referência (do Claude) em [`../exercicios-propostos/001-script-casa/`](../exercicios-propostos/001-script-casa/). |
| 002 | 32 a 39 | Quatro questões de concurso (CESPE e VUNESP). | O gabarito está no segundo slide de cada par, com a alternativa correta em negrito: questão 1 **Certo**, questão 2 **a**, questão 3 **Certo**, questão 4 **b**. |
| 008 | 37 a 39 | Exercício 1 (diagrama de casos de uso da videolocadora com cliente VIP e formas de pagamento) e exercício 2 (diagrama de casos de uso de um sistema de biblioteca). | Sem solução nos slides. Há uma resolução de referência (do Claude) em [`../exercicios-propostos/008-casos-de-uso/`](../exercicios-propostos/008-casos-de-uso/). |

## Como as aulas se ligam aos trabalhos

O professor não indicou qual trabalho vai com qual aula. A tabela abaixo é uma **relação sugerida**,
a partir do assunto de cada um. Os trabalhos estão em [`../trabalhos/`](../trabalhos/).

| Trabalho | Aula(s) relacionada(s) | Assunto em comum |
|---|---|---|
| [01. Separação de interesses](../trabalhos/01-separacao-de-interesses/) | 003 e 011 | Separação de interesses; arquitetura cliente-servidor. |
| [02. Princípios de arquitetura](../trabalhos/02-principios-de-arquitetura/) | 003 | Modularidade, abstração, coesão e acoplamento. |
| [03. Uso de ADR](../trabalhos/03-adr/) | 004 | Decisões registradas e `adr-tools`. |
| [04. Sistema monolítico modular](../trabalhos/04-monolitico-modular/) | 005 | Monólito, camadas e modularidade. |
| [05. Microsserviços](../trabalhos/05-microservicos/) | nenhuma dedicada | Microsserviços são apenas citados, como exemplo ou evolução, nas aulas 001, 003, 005 e 011. |
| [06. MVC](../trabalhos/06-mvc/) | 011 | Padrão MVC e SPA. |
| [AAPS 17 e 18](../trabalhos/aaps-17-18/) | 005 e 011 | Cliente-servidor e arquitetura em camadas. |

As aulas 006 a 010 (UML) não têm trabalho correspondente no material recebido.

## Onde aprofundar nos livros

A relação abaixo vem apenas dos **títulos dos capítulos** nos sumários dos livros da bibliografia
(não conferi o conteúdo de cada capítulo). Os dados completos dos livros estão em
[`../bibliografia.md`](../bibliografia.md).

| Assunto | Sommerville (9ª ed.) | Pressman e Maxim (9ª ed.) |
|---|---|---|
| Processos de software e requisitos (aula 002) | Cap. 2 (Processos de software) e Cap. 4 (Engenharia de requisitos) | Cap. 2 (Modelos de processo) e Cap. 7 (Entendendo os requisitos) |
| Conceitos e princípios de projeto (aulas 003 e 004) | Cap. 6 (Projeto de arquitetura) | Cap. 9 (Conceitos de projeto) e Cap. 10 (Projeto de arquitetura) |
| UML: casos de uso, sequência, comunicação (aulas 006 a 010) | Cap. 5 (Modelagem de sistemas) | Cap. 8 (Modelagem de requisitos) |
| Componentes (aula 007) | Cap. 17 (Engenharia de software baseada em componentes) | Cap. 11 (Projeto de componentes) |
| Camadas, cliente-servidor, MVC (aulas 005 e 011) | Cap. 6 (Projeto de arquitetura) e Cap. 18 (Engenharia de software distribuído) | Cap. 10 (Projeto de arquitetura) e Cap. 14 (Projeto baseado em padrões) |
| Serviços e microsserviços (trabalho 05) | Cap. 19 (Arquitetura orientada a serviços) | não há capítulo com esse título |
