// Modelo (Model): armazena a lista de pessoas e permite a adição de novas
class PersonModel {
    constructor() {
        this.people = [];
    }

    addPerson(person) {
        this.people.push(person);
    }

    getAllPeople() {
        return this.people;
    }
}

// Visualização (View): responsável por exibir a lista e o formulário
class PersonView {
    constructor() {
        this.personListElement = document.getElementById('personList');
        this.form = document.getElementById('personForm');
        this.nameInput = document.getElementById('name');
        this.ageInput = document.getElementById('age');
    }

    // Método para atualizar a lista de pessoas na interface
    displayPeople(people) {
        this.personListElement.innerHTML = '';
        people.forEach(person => {
            const listItem = document.createElement('li');
            listItem.textContent = `${person.name}, com ${person.age} anos, registrado com sucesso!`;
            this.personListElement.appendChild(listItem);
        });
    }

    // Obtém dados do formulário
    getFormData() {
        return {
            name: this.nameInput.value,
            age: this.ageInput.value
        };
    }

    // Limpa o formulário após envio
    clearForm() {
        this.nameInput.value = '';
        this.ageInput.value = '';
    }
}

// Controlador (Controller): manipula interações entre o modelo e a visualização
class PersonController {
    constructor(model, view) {
        this.model = model;
        this.view = view;

        // Configura o manipulador de eventos para o formulário
        this.view.form.addEventListener('submit', (event) => {
            event.preventDefault(); // Evita o recarregamento da página
            const newPerson = this.view.getFormData();
            // Validação (exercício: Personalização 3). Acrescentado em relação ao código do professor.
            if (!newPerson.name.trim() || !newPerson.age) {
                alert("Por favor, preencha todos os campos.");
                return;
            }
            this.model.addPerson(newPerson);
            this.view.clearForm();
            this.updateView();
        });

        // Atualiza a visualização inicial
        this.updateView();
    }

    // Atualiza a lista de pessoas exibida
    updateView() {
        const people = this.model.getAllPeople();
        this.view.displayPeople(people);
    }
}

// Inicialização da aplicação
const model = new PersonModel();
const view = new PersonView();
const controller = new PersonController(model, view);
