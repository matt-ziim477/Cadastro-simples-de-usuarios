from flask import Flask, render_template, request, redirect, url_for
import sqlite3

app = Flask(__name__)


#conexão com o banco de dados
def get_db_connection():

    conn = sqlite3.connect("usuarios.db")
    conn.row_factory = sqlite3.Row
    return conn

#criar tabela se não existir
with get_db_connection() as conn:
    conn.execute("""
    CREATE TABLE IF NOT EXISTS usuarios(
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        nome TEXT NOT NULL,
        email TEXT NOT NULL
    )
    """)
    conn.commit()


@app.route("/")
def index():
    conn = get_db_connection()
    usuarios = conn.execute("SELECT * FROM usuarios").fetchall()
    conn.close()
    return render_template("index.html", usuarios=usuarios)

@app.route("/cadastrar", methods=["POST"])
def cadastrar():
    nome = request.form["nome"]
    email = request.form["email"]
    
    conn = get_db_connection()
    conn.execute("INSERT INTO usuarios (nome, email) VALUES (?, ?)", (nome, email))
    conn.commit()
    conn.close()
    
    return redirect("/")

@app.route("/buscar", methods=["POST"])
def buscar():
    nome = request.form["nome"]
    conn = get_db_connection()
    usuarios = conn.execute("SELECT * FROM usuarios WHERE nome LIKE ?", (f"%{nome}%",)).fetchall()
    conn.close()
    return render_template("index.html", usuarios=usuarios)

if __name__ == "__main__":
    app.run(debug=True)