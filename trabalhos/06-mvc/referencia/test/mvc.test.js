// Testes do exercício MVC, simulando o navegador com jsdom.
// Executar, na pasta referencia/:   npm install   e depois   npm test
const test = require('node:test');
const assert = require('node:assert/strict');
const fs = require('node:fs');
const path = require('node:path');
const { JSDOM } = require('jsdom');

// Carrega uma página (index.html + script.js) como o navegador faria.
function abrir(pasta) {
  const html = fs.readFileSync(path.join(pasta, 'index.html'), 'utf8');
  const script = fs.readFileSync(path.join(pasta, 'script.js'), 'utf8');
  const alertas = [];
  const dom = new JSDOM(html.replace('<script src="script.js"></script>', ''), {
    runScripts: 'dangerously',
    beforeParse(window) { window.alert = (mensagem) => alertas.push(mensagem); },
  });
  // Insere o script como <script> clássico, como o navegador faz: assim as classes
  // do topo ficam visíveis a outros códigos da página (com eval elas não ficariam).
  const tag = dom.window.document.createElement('script');
  tag.textContent = script;
  dom.window.document.body.appendChild(tag);
  return { dom, window: dom.window, document: dom.window.document, alertas };
}

// Preenche o formulário e dispara o submit (sem recarregar a página).
function enviar({ window, document }, nome, idade) {
  document.getElementById('name').value = nome;
  document.getElementById('age').value = idade;
  const evento = new window.Event('submit', { cancelable: true });
  document.getElementById('personForm').dispatchEvent(evento);
  return evento;
}

const itens = (doc) => [...doc.querySelectorAll('#personList li')].map((li) => li.textContent);

const MATERIAL = path.join(__dirname, '..', '..', 'material');
const REFERENCIA = path.join(__dirname, '..');

test('código do professor: lista "nome - idade anos" e não recarrega a página', () => {
  const app = abrir(MATERIAL);
  const evento = enviar(app, 'Ana', '30');
  assert.equal(evento.defaultPrevented, true);          // preventDefault: sem recarregar
  assert.deepEqual(itens(app.document), ['Ana - 30 anos']);
  assert.equal(app.document.getElementById('name').value, '');   // formulário limpo
});

test('referência: título personalizado (Personalização 1)', () => {
  const app = abrir(REFERENCIA);
  assert.equal(app.document.querySelector('h1').textContent, 'Cadastro de Participantes');
});

test('referência: texto da lista personalizado (Personalização 2)', () => {
  const app = abrir(REFERENCIA);
  enviar(app, 'Ana', '30');
  enviar(app, 'Bruno', '25');
  assert.deepEqual(itens(app.document), [
    'Ana, com 30 anos, registrado com sucesso!',
    'Bruno, com 25 anos, registrado com sucesso!',
  ]);
});

test('referência: validação rejeita campos vazios (Personalização 3)', () => {
  const app = abrir(REFERENCIA);
  enviar(app, '', '30');
  enviar(app, '   ', '30');
  enviar(app, 'Ana', '');
  assert.deepEqual(itens(app.document), []);
  assert.equal(app.alertas.length, 3);
  assert.equal(app.alertas[0], 'Por favor, preencha todos os campos.');
});

test('referência: pessoa válida depois de uma inválida é aceita', () => {
  const app = abrir(REFERENCIA);
  enviar(app, '', '');
  enviar(app, 'Carla', '41');
  assert.equal(itens(app.document).length, 1);
});

test('o Modelo funciona sozinho, sem Visão nem Controlador', () => {
  const app = abrir(REFERENCIA);
  const modelo = app.window.eval('new PersonModel()');
  modelo.addPerson({ name: 'Davi', age: '19' });
  assert.equal(modelo.getAllPeople().length, 1);
  assert.equal(modelo.getAllPeople()[0].name, 'Davi');
});
