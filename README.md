# TaskFlow

## Descrição

O TaskFlow é uma aplicação web para gerenciamento de tarefas desenvolvida como projeto da disciplina Tecnologias Emergentes.

A aplicação permite cadastrar, visualizar, editar e excluir tarefas, utilizando operações CRUD (Create, Read, Update e Delete), com persistência dos dados em banco de dados SQLite.

---

## Objetivo

Permitir o gerenciamento simples de tarefas pessoais através de uma interface web intuitiva.

---

## Tecnologias Utilizadas

### Linguagem de Programação

* Python 3.14

### Framework

* Flask

### Banco de Dados

* SQLite

### Bibliotecas

* Flask
* Flask-SQLAlchemy
* Pytest

---

## Ambiente de Desenvolvimento

O projeto foi desenvolvido utilizando:

* Visual Studio Code
* Python 3.14
* Windows 11

---

## Estrutura do Projeto

TaskFlow

├── app.py

├── database.db

├── requirements.txt

├── README.md

├── static

│ └── style.css

├── templates

│ ├── index.html

│ ├── criar.html

│ └── editar.html

└── tests

└── test_app.py

---

## Funcionalidades

### CREATE

Cadastrar novas tarefas.

### READ

Visualizar tarefas cadastradas.

### UPDATE

Editar tarefas existentes.

### DELETE

Excluir tarefas.

### Validação

Impedir cadastro de tarefas com títulos duplicados.

---

## Instalação

Instalar dependências:

pip install flask

pip install flask_sqlalchemy

pip install pytest

---

## Execução

Executar a aplicação:

python app.py

Acessar:

http://127.0.0.1:5000

---

## Testes Automatizados

Executar:

python -m pytest

Foi implementado um teste automatizado utilizando Pytest para validação da regra de negócio relacionada à duplicidade de tarefas.

---

## Práticas de Código Limpo

* Comentários explicativos
* Organização em funções
* Nomes descritivos para variáveis
* Separação entre interface e lógica de negócio
* Estrutura organizada em pastas

---

## Padrão de Projeto

Foi utilizada uma estrutura inspirada no padrão MVC (Model-View-Controller):

Model:

* Classe Tarefa

View:

* Arquivos HTML

Controller:

* Rotas Flask

---

## Contribuição

Este projeto foi desenvolvido para fins acadêmicos.

Contribuições podem ser realizadas através de forks e pull requests.

---

## Autor

Wellington Fabiano Barbato

Curso: Análise e Desenvolvimento de Sistemas
