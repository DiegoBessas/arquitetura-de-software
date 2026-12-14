# Trabalho 04: Sistema monolítico modular (LimeSurvey e Indico)

Trabalho prático **em grupo**, de implantação em Linux, sobre arquitetura modular baseada em
serviços. Tem relação com a aula [005](../../slides/005-monolitico-e-camadas.pdf) (monolítico e camadas).

> **Neste repositório só está o enunciado.** A entrega do trabalho (implantação, relatório em
> LaTeX, configurações e demonstração) não estava entre os arquivos recebidos, então não há
> `resolucao/` nem `referencia/` aqui. A implantação depende de instalar e configurar vários
> serviços em Linux, o que não dá para reproduzir e testar fora do ambiente do grupo.

## O que o enunciado pede

Implantar duas aplicações web de código aberto, cada uma como **serviço independente**, com banco
de dados próprio, e acessíveis de forma integrada por um servidor web que atua como proxy reverso.

| Serviço | Para que serve | Banco de dados |
|---|---|---|
| **LimeSurvey** | Plataforma de questionários e pesquisas | MariaDB ou MySQL |
| **Indico** | Gerenciamento de eventos e inscrições | PostgreSQL (dados) e Redis (cache e filas) |

O acesso é centralizado por **Apache ou Nginx** como proxy reverso, com endereços distintos
(por exemplo, `http://limesurvey.local` e `http://indico.local`).

### Arquitetura descrita no enunciado

```mermaid
flowchart LR
    U[Navegador] --> P["Servidor web / proxy reverso<br/>(Apache ou Nginx)"]
    P -->|limesurvey.local| L[LimeSurvey]
    P -->|indico.local| I[Indico]
    L --> M[(MariaDB / MySQL)]
    I --> G[(PostgreSQL)]
    I --> R[(Redis<br/>cache e filas)]
```

Este diagrama é só um esquema do que o enunciado descreve. Não é o diagrama da entrega do grupo.

## O que cada grupo deveria entregar

1. **Relatório técnico em PDF, feito em LaTeX:** introdução e objetivos; passo a passo da instalação
   e configuração; diagrama da arquitetura (módulos, bancos, servidor web e interações);
   justificativa das decisões (por que serviços separados, por que proxy reverso, por que bancos
   distintos); procedimentos de backup e restauração dos bancos; divisão de tarefas do grupo.
2. **Demonstração prática em sala:** acesso ao LimeSurvey pelo navegador, com criação e execução de
   uma pesquisa; acesso ao Indico, com criação de um evento e inscrição de um participante;
   backup e restauração de cada banco.
3. **Código e configurações em um repositório Git:** scripts de instalação, arquivos de configuração
   modificados (Nginx, Apache, systemd) e um README explicando como replicar a instalação.

## Competências trabalhadas

Arquitetura modular baseada em serviços; implantação de sistemas web complexos em Linux;
administração de bancos de dados distintos; configuração de servidor web e proxy reverso;
documentação técnica e justificativa de decisões; trabalho colaborativo.

## Estrutura

```
04-monolitico-modular/
├── README.md
└── material/
    └── trabalho04-enunciado.pdf    # sem alterações
```
