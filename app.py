# ==================================================
# PROJETO: TASKFLOW
# DISCIPLINA: TECNOLOGIAS EMERGENTES
# DESCRIÇÃO:
# Sistema de gerenciamento de tarefas com CRUD
# utilizando Python, Flask e SQLite.
# ==================================================

# Importação das bibliotecas necessárias
from flask import Flask, render_template, request, redirect
from flask_sqlalchemy import SQLAlchemy

# ==================================================
# CONFIGURAÇÃO DA APLICAÇÃO
# ==================================================

app = Flask(__name__)

# Configuração do banco SQLite
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///database.db'

# Evita mensagens desnecessárias do SQLAlchemy
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False

# Inicialização do banco de dados
db = SQLAlchemy(app)

# ==================================================
# MODEL - TABELA TAREFAS
# ==================================================
# Representa a estrutura da tabela no banco
# ==================================================

class Tarefa(db.Model):

    id = db.Column(
        db.Integer,
        primary_key=True
    )

    titulo = db.Column(
        db.String(100),
        nullable=False
    )

    descricao = db.Column(
        db.String(255)
    )

    status = db.Column(
        db.String(20),
        default='Pendente'
    )

# ==================================================
# R - READ (LISTAR TAREFAS)
# ==================================================
# Exibe todas as tarefas cadastradas
# ==================================================

@app.route('/')
def index():

    tarefas = Tarefa.query.all()

    return render_template(
        'index.html',
        tarefas=tarefas
    )

# ==================================================
# C - CREATE (CRIAR TAREFA)
# ==================================================
# Cadastra uma nova tarefa no banco
# ==================================================

@app.route('/criar', methods=['GET', 'POST'])
def criar():

    if request.method == 'POST':

        titulo = request.form['titulo']
        descricao = request.form['descricao']

        # Verifica se já existe tarefa com mesmo título
        tarefa_existente = Tarefa.query.filter_by(
            titulo=titulo
        ).first()

        if tarefa_existente:

            return """
            <h2>Erro!</h2>
            <p>Já existe uma tarefa com esse título.</p>
            <a href="/criar">Voltar</a>
            """

        nova_tarefa = Tarefa(
            titulo=titulo,
            descricao=descricao
        )

        db.session.add(nova_tarefa)
        db.session.commit()

        return redirect('/')

    return render_template('criar.html')

# ==================================================
# U - UPDATE (ATUALIZAR TAREFA)
# ==================================================
# Permite alterar os dados de uma tarefa
# ==================================================

@app.route('/editar/<int:id>', methods=['GET', 'POST'])
def editar(id):

    tarefa = Tarefa.query.get_or_404(id)

    if request.method == 'POST':

        tarefa.titulo = request.form['titulo']
        tarefa.descricao = request.form['descricao']
        tarefa.status = request.form['status']

        db.session.commit()

        return redirect('/')

    return render_template(
        'editar.html',
        tarefa=tarefa
    )

# ==================================================
# D - DELETE (EXCLUIR TAREFA)
# ==================================================
# Remove uma tarefa do banco de dados
# ==================================================

@app.route('/excluir/<int:id>')
def excluir(id):

    tarefa = Tarefa.query.get_or_404(id)

    db.session.delete(tarefa)
    db.session.commit()

    return redirect('/')

# ==================================================
# INICIALIZAÇÃO DA APLICAÇÃO
# ==================================================
# Cria o banco automaticamente caso não exista
# ==================================================

if __name__ == '__main__':

    with app.app_context():
        db.create_all()

    app.run(
        debug=True
    )