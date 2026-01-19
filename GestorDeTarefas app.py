from flask import Flask, render_template, request, redirect, url_for
from flask_sqlalchemy import SQLAlchemy

app = Flask(__name__)
app.config["DEBUG"] = True
app.config["SQLALCHEMY_DATABASE_URI"] = "sqlite:///meubanco.db"
app.config["SQLALCHEMY_TRACK_MODIFICATIONS"] = False

db = SQLAlchemy(app)

# Modelo da Tarefa
class Tarefa(db.Model):
    __tablename__ = "tarefas"
    id = db.Column(db.Integer, primary_key=True)
    conteudo = db.Column(db.String(200))
    feita = db.Column(db.Boolean)

# Página principal
@app.route('/')
def home():
    todas_as_tarefas = Tarefa.query.all()
    return render_template("index.html", lista_de_tarefas=todas_as_tarefas)

# Criar nova tarefa
@app.route('/criar-tarefa', methods=['POST'])
def criar():
    conteudo = request.form['conteudo_tarefa']
    tarefa = Tarefa(conteudo=conteudo, feita=False)
    db.session.add(tarefa)
    db.session.commit()
    return redirect(url_for('home'))

# Eliminar tarefa
@app.route('/eliminar-tarefa/<id>')
def eliminar(id):
    Tarefa.query.filter_by(id=int(id)).delete()
    db.session.commit()
    return redirect(url_for('home'))

# Marcar/desmarcar tarefa como feita
@app.route('/tarefa-feita/<id>')
def feita(id):
    tarefa = Tarefa.query.filter_by(id=int(id)).first()
    tarefa.feita = not tarefa.feita
    db.session.commit()
    return redirect(url_for('home'))

if __name__ == '__main__':
    with app.app_context():
        db.create_all()
    app.run(debug=True)
