from flask import Flask, render_template, request, redirect
import mysql.connector

app = Flask(__name__)

conexao = mysql.connector.connect(
    host="localhost",
    user="root",
    password="Scooby2cc!",
    database="bd_estudioTatuagem"
)
cursor = conexao.cursor(dictionary=True)

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/clientes')
def clientes():
    cursor.execute("SELECT * FROM tb_clientes")
    dados = cursor.fetchall()
    return render_template('clientes.html', clientes=dados)

@app.route('/add_cliente', methods=['POST'])
def add_cliente():
    cpf = request.form['cpf_cliente']
    nome = request.form['nome']
    telefone = request.form['telefone']
    email = request.form['email']

    sql = "INSERT INTO tb_clientes (cpf_cliente, nome, telefone, email) VALUES (%s, %s, %s, %s)"
    cursor.execute(sql, (cpf, nome, telefone, email))
    conexao.commit()
    return redirect('/clientes')

@app.route('/tatuadores')
def tatuadores():
    cursor.execute("SELECT * FROM tb_tatuadores")
    dados = cursor.fetchall()
    return render_template('tatuadores.html', tatuadores=dados)

@app.route('/add_tatuador', methods=['POST'])
def add_tatuador():
    matricula = request.form['matricula_tatuador']
    nome = request.form['nome']
    especialidade = request.form['especialidade']

    sql = "INSERT INTO tb_tatuadores (matricula_tatuador, nome, especialidade) VALUES (%s, %s, %s)"
    cursor.execute(sql, (matricula, nome, especialidade))
    conexao.commit()
    return redirect('/tatuadores')

@app.route('/agendamentos')
def agendamentos():
    cursor.execute("""
        SELECT a.id_agendamento, c.nome AS cliente, t.nome AS tatuador, a.data, a.horario, a.descricao
        FROM tb_agendamentos a
        JOIN tb_clientes c ON a.cpf_cliente = c.cpf_cliente
        JOIN tb_tatuadores t ON a.matricula_tatuador = t.matricula_tatuador
    """)
    dados = cursor.fetchall()
    return render_template('agendamentos.html', agendamentos=dados)

@app.route('/add_agendamento', methods=['POST'])
def add_agendamento():
    cpf_cliente = request.form['cpf_cliente']
    matricula_tatuador = request.form['matricula_tatuador']
    data = request.form['data']
    horario = request.form['horario']
    descricao = request.form['descricao']

    sql = """
        INSERT INTO tb_agendamentos (cpf_cliente, matricula_tatuador, data, horario, descricao)
        VALUES (%s, %s, %s, %s, %s)
    """
    cursor.execute(sql, (cpf_cliente, matricula_tatuador, data, horario, descricao))
    conexao.commit()
    return redirect('/agendamentos')

if __name__ == '__main__':
    app.run(debug=True)
