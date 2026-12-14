# Trabalho 03: Uso de ADR (Architecture Decision Records)

Trabalho sobre o **registro de decisões arquiteturais**, usando a ferramenta
[`adr-tools`](https://github.com/npryce/adr-tools) e o versionamento no GitHub. É o assunto da
aula [004](../../slides/004-projetos.pdf), que apresenta os ADRs como uma das saídas do projeto arquitetural.

## O que o enunciado pede

1. Criar um repositório no GitHub para um sistema fictício (biblioteca, restaurante, etc.).
2. Instalar e configurar o `adr-tools` no Linux.
3. Inicializar a pasta de ADRs no repositório.
4. Criar **no mínimo 3 ADRs**: estilo arquitetural, banco de dados e ferramenta de integração/entrega contínua.
5. Relacionar as decisões quando necessário (por exemplo, a troca de um banco de dados).
6. Fazer commit e push, deixando a pasta `doc/adr` pública.
7. Escrever no `README.md` do repositório o que são ADRs, como foram registrados e por que as decisões escolhidas são importantes.

## Estrutura

```
03-adr/
├── README.md
├── material/
│   └── trabalho03-enunciado.pdf                  # sem alterações
├── resolucao/                                    # repositório do aluno ("sistema_restaurante"), com os ajustes abaixo
│   ├── README.md                                 # o README do repositório do aluno (item 7), sem alterações
│   └── doc/adr/
│       ├── 0001-record-architecture-decisions.md
│       ├── 0002-escolha-de-arquitetura-em-camadas.md
│       ├── 0003-escolha-de-banco-de-dados-postgresql.md   # redigido pelo Claude (ver abaixo)
│       └── 0004-integracao-continua-com-github-actions.md
└── resolucao-original/                           # os arquivos do aluno exatamente como foram entregues (todos na raiz)
    ├── README.md
    ├── 0001-record-architecture-decisions.md
    ├── 0002-escolha-de-arquitetura-em-camadas.md
    └── 0004-integracao-continua-com-github-actions.md
```

## Ajustes feitos em `resolucao/`

| # | Ajuste | Motivo |
|---|---|---|
| 1 | Os ADRs foram colocados em `doc/adr/`. | O enunciado pede a pasta `doc/adr` pública, e o README do aluno descreve essa estrutura. Na entrega os arquivos estavam todos na raiz. |
| 2 | **O ADR 0003 foi acrescentado.** | Era um dos três ADRs obrigatórios (banco de dados) e chegou só como esqueleto vazio. Foi **redigido pelo Claude** a partir do que o README do aluno diz sobre a escolha, e traz uma nota no fim dizendo isso. Os itens marcados *(acrescentado)* são raciocínio do Claude. É um rascunho para o aluno revisar. |
| 3 | Foi retirada uma linha solta (só um ponto) no fim do ADR 0002. | Era um resíduo de edição. O resto do arquivo não mudou. |

Os ADRs 0001 e 0004 são idênticos aos entregues (conferido byte a byte).

## A resolução do aluno

O sistema escolhido foi um **sistema de restaurante** (pedidos e produtos). Os ADRs, todos de
03/10/2025 e com status "Accepted":

| ADR | Decisão | Conteúdo |
|---|---|---|
| 0001 | Registrar as decisões de arquitetura | Gerado pelo `adr-tools` na inicialização; adota os ADRs, como descritos por Michael Nygard. |
| 0002 | Arquitetura em camadas | Contexto, decisão e consequências positivas (manutenção e testes, reuso, clareza) e negativas (complexidade inicial, risco de acoplamento entre camadas). |
| 0003 | Banco de dados PostgreSQL | **Só existia como esqueleto vazio** na entrega. A versão em `resolucao/` é um rascunho do Claude (ver os ajustes acima). |
| 0004 | Integração contínua com GitHub Actions | Contexto, decisão e consequências positivas (YAML simples, integração nativa, gratuito para projetos públicos) e negativas (limite de tempo de execução, dependência do GitHub). |

O README do aluno explica o que são ADRs, como foram registrados (com o `adr-tools`, em `doc/adr`)
e por que cada decisão importa, atendendo ao item 7.

## Pontos de atenção

Observações sobre a entrega original (`resolucao-original/`):

| # | Observação |
|---|---|
| 1 | **O ADR 0003 (banco de dados) não estava preenchido.** O arquivo que existia (`0003-doc-adr-0003-escolha-de-banco-de-dados-postgresql-md.md`) era o esqueleto do `adr-tools`, com o texto-modelo ("The issue motivating this decision...") e o título "3. doc/adr/0003-escolha-de-banco-de-dados-postgresql.md~". O README do aluno lista `0003-escolha-de-banco-de-dados-postgresql.md` como existente. Tratado no ajuste 2. |
| 2 | Os arquivos chegaram todos na raiz (ajuste 1). Como o repositório do aluno no GitHub não estava entre os arquivos, não sei como está organizado lá. |
| 3 | Há esqueletos extras de ADR (`0002-doc-adr-...`, `0003-doc-adr-...`, `0004-doc-adr-...`), com o **caminho do arquivo no título** (por exemplo, "2. doc/adr/0002-escolha-de-arquitetura-em-camadas.md"). Parecem ter surgido quando o caminho foi usado como título ao rodar `adr new`. São resíduos. |
| 4 | O `0002-escolha-de-arquitetura-em-camadas.md` terminava com uma linha solta contendo só um ponto (ajuste 3). |
| 5 | O item 5 do enunciado (relacionar as decisões "quando necessário") não aparece: nenhum ADR faz referência a outro. Como é "quando necessário", pode ser que não houvesse o que relacionar. |

### Arquivos da entrega que **não** entraram em `resolucao/` nem em `resolucao-original/`

São resíduos do processo de criação e não são ADRs de verdade. Se você quiser publicá-los, é só avisar.

| Arquivo | Por que ficou de fora |
|---|---|
| `0002-doc-adr-0002-escolha-de-arquitetura-em-camadas-md.md` | Esqueleto com o texto-modelo e o caminho como título (ponto 3). |
| `0003-doc-adr-0003-escolha-de-banco-de-dados-postgresql-md.md` | Esqueleto com o texto-modelo (ponto 1). Substituído pelo ADR 0003 redigido pelo Claude (ajuste 2). |
| `0004-doc-adr-0004-integracao-continua-com-github-actions-md.md` | Esqueleto com o texto-modelo e o caminho como título (ponto 3). |
| `0002-escolha-de-arquitetura-em-camadas.md.save` | Cópia de backup do editor do ADR 0002. Termina com a linha `code doc/adr/0002-escolha-de-arquitetura-em-camadas.md`, que é um comando de terminal. |
| `sistema-restaurante.tar.gz` | Pacote com os mesmos ADRs e esqueletos acima, nada além disso. |

## Comandos do `adr-tools` usados neste tipo de trabalho

```bash
adr init doc/adr                                  # cria a pasta e o ADR 0001
adr new "Escolha de arquitetura em camadas"       # cria o próximo ADR numerado
adr new -s 3 "Troca do banco de dados"            # novo ADR que SUBSTITUI o ADR 3 (registra o vínculo)
adr list                                          # lista os ADRs existentes
```

O título vai **entre aspas, só com o texto da decisão**, sem o caminho do arquivo. Passar o
caminho como título é, provavelmente, o que originou os esqueletos extras do ponto 3.
