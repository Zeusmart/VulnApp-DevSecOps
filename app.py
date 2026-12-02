from flask import Flask, request
import sqlite3
import os

app = Flask(__name__)

DB = "users.db"


def init_db():
    conn = sqlite3.connect(DB)
    conn.execute("CREATE TABLE IF NOT EXISTS users (id INTEGER PRIMARY KEY, name TEXT)")
    conn.execute("INSERT OR IGNORE INTO users VALUES (1, 'Zeus')")
    conn.execute("INSERT OR IGNORE INTO users VALUES (2, 'Admin')")
    conn.commit()
    conn.close()


@app.route("/")
def index():
    return """
    <h1>VulnApp - Laboratorio de Seguridad</h1>
    <ul>
        <li><a href="/search?name=Zeus">SQL Injection</a></li>
        <li><a href="/comment?text=Hola">XSS</a></li>
        <li><a href="/file?name=app.py">Path Traversal</a></li>
    </ul>
    """


@app.route("/search")
def search():
    name = request.args.get("name", "")
    conn = sqlite3.connect(DB)

    query = "SELECT * FROM users WHERE name = '" + name + "'"
    result = conn.execute(query).fetchall()

    conn.close()
    return str(result)


@app.route("/comment")
def comment():
    text = request.args.get("text", "")
    return "<h2>Comentario:</h2>" + text


@app.route("/file")
def read_file():
    filename = request.args.get("name", "")
    return open(filename, "r").read()


if __name__ == "__main__":
    init_db()
    app.run(host="127.0.0.1", port=5000, debug=False)
