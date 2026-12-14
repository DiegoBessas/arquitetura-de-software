# 3. Escolha de banco de dados: PostgreSQL

Date: 2026-12-14

## Status

Accepted

## Context

O sistema de restaurante gerencia pedidos e produtos. Esses dados têm estrutura bem definida
e relacionamentos claros (pedido, itens do pedido, produtos). A equipe já conhece SQL.
O enunciado pede que a escolha seja entre banco relacional, NoSQL ou grafos.

## Decision

Adotar um banco de dados relacional, o **PostgreSQL**.

## Consequences

**Positivas**

- A estrutura dos dados se encaixa bem no modelo relacional.
- A equipe é familiarizada com SQL, o que reduz a curva de aprendizado.
- O PostgreSQL oferece recursos avançados e boa integração com frameworks ORM.
- *(acrescentado)* Transações com garantias ACID são adequadas para registrar pedidos e pagamentos.

**Negativas**

- *(acrescentado)* Exige instalar, configurar e manter um servidor de banco de dados, o que dá mais trabalho do que um banco embutido.
- *(acrescentado)* Mudanças no esquema exigem migrações controladas.
- *(acrescentado)* Se no futuro os dados passarem a ter estrutura muito variável, a escolha poderá ser revisitada. Nesse caso, um novo ADR deve substituir este (`adr new -s 3 "..."`), preservando o histórico.

---

> **Nota:** este ADR foi redigido pelo Claude, a partir do que o README do trabalho diz sobre a
> escolha do banco de dados, porque o arquivo não estava preenchido na entrega. Os itens marcados com
> *(acrescentado)* são raciocínio do Claude, não do aluno. Revise e ajuste antes de usar como sua decisão.
