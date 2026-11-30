
import os

import pymysql
from dotenv import load_dotenv
from flask import Flask, render_template, request, redirect, url_for

load_dotenv()

app = Flask(__name__)


def conectar_banco():
    return pymysql.connect(
        host=os.getenv("DB_HOST"),
        port=int(os.getenv("DB_PORT", "3306")),
        user=os.getenv("DB_USER"),
        password=os.getenv("DB_PASSWORD"),
        database=os.getenv("DB_NAME"),
        charset="utf8mb4",
        cursorclass=pymysql.cursors.DictCursor,
        connect_timeout=5,
    )


@app.route("/")
def home():
    return render_template("index.html")


@app.route("/trabalhos")
def trabalhos():
    return render_template("trabalhos.html")


@app.route("/contato")
def contato():
    return render_template("contato.html")


@app.route("/cadastro", methods=["GET", "POST"])
def cadastro():
    if request.method == "POST":
        nome = request.form.get("nome", "").strip()
        categoria = request.form.get("categoria", "").strip()
        descricao = request.form.get("descricao", "").strip()

        if not nome or not categoria or not descricao:
            return "Preencha todos os campos.", 400

        conexao = conectar_banco()

        try:
            with conexao.cursor() as cursor:
                cursor.execute(
                    """
                    INSERT INTO projetos (nome, categoria, descricao)
                    VALUES (%s, %s, %s)
                    """,
                    (nome, categoria, descricao),
                )
            conexao.commit()
        finally:
            conexao.close()

        return redirect(url_for("listar"))

    return render_template("cadastro.html")


@app.route("/listar")
def listar():
    conexao = conectar_banco()

    try:
        with conexao.cursor() as cursor:
            cursor.execute(
                "SELECT id, nome, categoria, descricao, criado_em "
                "FROM projetos ORDER BY id DESC"
            )
            projetos = cursor.fetchall()
    finally:
        conexao.close()

    return render_template("listar.html", projetos=projetos)


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000, debug=False)

import os

import pymysql
from dotenv import load_dotenv
from flask import Flask, render_template, request, redirect, url_for

load_dotenv()

app = Flask(__name__)


def conectar_banco():
    return pymysql.connect(
        host=os.getenv("DB_HOST"),
        port=int(os.getenv("DB_PORT", "3306")),
        user=os.getenv("DB_USER"),
        password=os.getenv("DB_PASSWORD"),
        database=os.getenv("DB_NAME"),
        charset="utf8mb4",
        cursorclass=pymysql.cursors.DictCursor,
        connect_timeout=5,
    )


@app.route("/")
def home():
    return render_template("index.html")


@app.route("/trabalhos")
def trabalhos():
    return render_template("trabalhos.html")


@app.route("/contato")
def contato():
    return render_template("contato.html")


@app.route("/cadastro", methods=["GET", "POST"])
def cadastro():
    if request.method == "POST":
        nome = request.form.get("nome", "").strip()
        categoria = request.form.get("categoria", "").strip()
        descricao = request.form.get("descricao", "").strip()

        if not nome or not categoria or not descricao:
            return "Preencha todos os campos.", 400

        conexao = conectar_banco()

        try:
            with conexao.cursor() as cursor:
                cursor.execute(
                    """
                    INSERT INTO projetos (nome, categoria, descricao)
                    VALUES (%s, %s, %s)
                    """,
                    (nome, categoria, descricao),
                )
            conexao.commit()
        finally:
            conexao.close()

        return redirect(url_for("listar"))

    return render_template("cadastro.html")


@app.route("/listar")
def listar():
    conexao = conectar_banco()

    try:
        with conexao.cursor() as cursor:
            cursor.execute(
                "SELECT id, nome, categoria, descricao, criado_em "
                "FROM projetos ORDER BY id DESC"
            )
            projetos = cursor.fetchall()
    finally:
        conexao.close()

    return render_template("listar.html", projetos=projetos)


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000, debug=False)
