# Trabalho 06: MVC em uma SPA (cadastro de pessoas)

Exercício prático sobre o padrão **MVC** em uma *Single Page Application* feita com HTML e
JavaScript puros: um formulário recebe nome e idade, e a pessoa aparece na lista sem recarregar a
página. É a parte prática da aula [011](../../slides/011-arquitetura-mvc.pdf).

> **Neste repositório não há resolução do aluno para este trabalho.** Os arquivos recebidos
> (`index.html` e `script.js`) são idênticos ao código do próprio enunciado, ou seja, o código-base do professor
> sem as personalizações. A pasta `referencia/` traz uma **resolução escrita pelo Claude**, e não é do aluno.

## Como o código se divide em MVC

| Parte | Classe | Responsabilidade |
|---|---|---|
| Modelo | `PersonModel` | Guarda o array `people`; tem `addPerson()` e `getAllPeople()`. |
| Visão | `PersonView` | Fala com o HTML: `displayPeople()` desenha a lista, `getFormData()` lê o formulário e `clearForm()` o limpa. |
| Controlador | `PersonController` | Liga as duas: escuta o `submit` do formulário, evita o recarregamento (`preventDefault`), pede ao modelo para guardar e manda a visão atualizar (`updateView()`). |

O modelo não conhece a visão, e a visão não conhece o modelo; só o controlador conhece os dois.

## O que o enunciado pede (Personalização)

1. **Trocar rótulos e títulos**: por exemplo, `<h1>Lista de Pessoas</h1>` → `<h1>Cadastro de Participantes</h1>`.
2. **Mudar o texto da lista** em `displayPeople()`: de `${person.name} - ${person.age} anos` para
   `${person.name}, com ${person.age} anos, registrado com sucesso!`.
3. **Adicionar validação**: impedir nome e idade em branco, com um `alert` e um `return`, antes de
   `this.model.addPerson(newPerson);`.
4. **Testar**: abrir o `index.html` no navegador, adicionar uma pessoa e ver que ela aparece sem recarregar.

## Estrutura

```
06-mvc/
├── README.md
├── material/                  # sem alterações
│   ├── exercicio-mvc.pdf      # enunciado (o .odt é o arquivo de origem do mesmo texto)
│   ├── exercicio-mvc.odt
│   ├── index.html
│   └── script.js
└── referencia/                # escrito pelo Claude (não é do aluno)
    ├── index.html             # com o novo título
    ├── script.js              # com o novo texto e a validação
    ├── package.json           # só para rodar os testes
    └── test/mvc.test.js
```

## Resolução de referência (`referencia/`)

> Escrita pelo Claude, **não é do aluno**.

As três personalizações aplicadas ao código do professor:

1. `index.html`: `<title>` e `<h1>` passam a "Cadastro de Participantes".
2. `script.js`: a lista mostra `${person.name}, com ${person.age} anos, registrado com sucesso!`.
3. `script.js`: no tratador do `submit`, antes de guardar:

```javascript
if (!newPerson.name.trim() || !newPerson.age) {
    alert("Por favor, preencha todos os campos.");
    return;
}
```

O `.trim()` faz um nome só com espaços ser tratado como vazio, o que o `!newPerson.name` do
enunciado não pega.

### Como executar

Para usar a aplicação, é só abrir `referencia/index.html` no navegador (clique duas vezes no arquivo).

Os testes rodam em Node.js (verificado na versão 22) e simulam o navegador com a biblioteca `jsdom`:

```bash
cd referencia
npm install
npm test
```

Os testes também leem `../material/` (o código do professor) para comparar, então precisam rodar
com a pasta do trabalho na estrutura deste repositório.

São 6 testes: o comportamento do código do professor (lista "nome - idade anos", sem recarregar), o título
personalizado, o texto personalizado da lista, a rejeição de campos vazios, a aceitação de uma pessoa válida
depois de uma inválida e o modelo funcionando sozinho, sem visão nem controlador. Resultado na verificação: 6 de 6 passaram, em duas execuções.

## Pontos de atenção no enunciado

Sobre o PDF do professor, que **não foi alterado**:

| # | Observação |
|---|---|
| 1 | O item de validação diz para colocar o código "no método `addPerson()` do controlador `PersonController`". Esse controlador **não tem** um `addPerson()`: o método com esse nome é do **modelo** (`PersonModel`). O trecho "antes de `this.model.addPerson(newPerson);`" aponta o lugar certo, que é o tratador do evento `submit` dentro do construtor do controlador. Foi onde a referência colocou a validação. |
| 2 | O `index.html` já traz o atributo `required` nos campos. Com ele, o **navegador** impede o envio de campos vazios antes de o evento `submit` ocorrer, e o `alert` da validação em JavaScript quase não aparece. Ele só é acionado em casos como o nome com apenas espaços (que o `required` aceita) ou se o `required` for removido para testar. |

## Conceitos praticados

Padrão MVC, SPA (a página não recarrega), manipulação do DOM, tratamento de eventos e validação de
entrada no lado do cliente.
