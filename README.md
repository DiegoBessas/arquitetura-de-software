# Arquitetura de Software

Material e atividades da disciplina de **Arquitetura de Software**, do curso de Engenharia de
Software da **FANS (Faculdade de Nova Serrana)**, em Nova Serrana (MG).

- **Professor:** Marco Túlio
- **Aluno:** Diego
- **Período:** 2º período

## O que a disciplina cobre

Princípios de arquitetura (modularidade, abstração, separação de interesses, acoplamento e
coesão); projeto arquitetural e registro de decisões (ADR) e o modelo 4+1; arquiteturas monolítica e em
camadas; cliente-servidor, microsserviços, MVC e SPA; e modelagem com UML (casos de uso, componentes,
sequência e comunicação).

## Estrutura do repositório

```
arquitetura-de-software/
├── README.md
├── bibliografia.md              # livros da disciplina e demais referências
├── slides/                      # 11 aulas do professor (PDF), índice e errata
│   ├── README.md
│   ├── errata-slides.md
│   └── 001-... a 011-...pdf
├── exercicios-propostos/        # exercícios que os próprios slides propõem (resolução de referência)
│   ├── 001-script-casa/
│   └── 008-casos-de-uso/
└── trabalhos/                   # atividades, cada uma com material, resolução e referência
    ├── README.md
    ├── 00-trabalho-interdisciplinar/
    ├── 01-separacao-de-interesses/
    ├── 02-principios-de-arquitetura/
    ├── 03-adr/
    ├── 04-monolitico-modular/
    ├── 05-microservicos/
    ├── 06-mvc/
    └── aaps-17-18/
```

## Por onde começar

| Quero... | Vá para |
|---|---|
| Ver o que cada aula cobre | [`slides/README.md`](slides/README.md) |
| Ver os erros e pontos de atenção encontrados nos slides | [`slides/errata-slides.md`](slides/errata-slides.md) |
| Ver todas as atividades e como o repositório as organiza | [`trabalhos/README.md`](trabalhos/README.md) |
| Ver o exercício dos slides resolvido | [`exercicios-propostos/`](exercicios-propostos/) |
| Saber quais livros usar | [`bibliografia.md`](bibliografia.md) |

## Convenções

- `material/` guarda os arquivos do professor sem alterações; `resolucao/` guarda os arquivos do
  aluno (nos trabalhos 01, 02 e 03, já com correções, e a entrega original em `resolucao-original/`);
  `referencia/` e `exercicios-propostos/` guardam resoluções de comparação **escritas pelo Claude**
  (assistente de IA), testadas e identificadas como tais. Detalhes em [`trabalhos/README.md`](trabalhos/README.md).
- Os READMEs registram, de forma neutra, as divergências encontradas e o que foi verificado
  executando o código.

## Direitos autorais e privacidade

- Os **slides e enunciados** são do professor Marco Túlio e estão aqui para estudo, sem modificações.
- **Não estão neste repositório:** os PDFs dos livros (Pressman e Sommerville) nem o do livro do
  trabalho interdisciplinar, por direitos autorais. O resumo do grupo do trabalho 00 está sem os
  e-mails dos integrantes.
- Não há senhas, chaves nem dados de conexão no código.
