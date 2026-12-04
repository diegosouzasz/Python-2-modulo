"""Biblioteca em SQLite: cria as tabelas, insere dados e consulta com INNER JOIN."""
import sqlite3
from pathlib import Path

BANCO = Path(__file__).with_name("biblioteca.db")

ESCRITORES = ["Machado de Assis", "Clarice Lispector", "J. K. Rowling"]
EDITORAS = ["Companhia das Letras", "Rocco"]
LIVROS = [
    ("Dom Casmurro", "Machado de Assis", "Companhia das Letras"),
    ("A Hora da Estrela", "Clarice Lispector", "Companhia das Letras"),
    ("Harry Potter", "J. K. Rowling", "Rocco"),
]


def criar_tabelas(conn):
    conn.executescript("""
    CREATE TABLE IF NOT EXISTS Escritor (
        id INTEGER PRIMARY KEY,
        nome TEXT NOT NULL UNIQUE
    );
    CREATE TABLE IF NOT EXISTS Editora (
        id INTEGER PRIMARY KEY,
        nome TEXT NOT NULL UNIQUE
    );
    CREATE TABLE IF NOT EXISTS Livro (
        id INTEGER PRIMARY KEY,
        titulo TEXT NOT NULL,
        escritor_id INTEGER NOT NULL REFERENCES Escritor(id),
        editora_id INTEGER NOT NULL REFERENCES Editora(id),
        UNIQUE (titulo, escritor_id, editora_id)
    );
    """)


def inserir_dados(conn):
    """Pode ser executada várias vezes sem duplicar registros."""
    conn.executemany("INSERT OR IGNORE INTO Escritor (nome) VALUES (?)", [(n,) for n in ESCRITORES])
    conn.executemany("INSERT OR IGNORE INTO Editora (nome) VALUES (?)", [(n,) for n in EDITORAS])
    conn.executemany("""
        INSERT OR IGNORE INTO Livro (titulo, escritor_id, editora_id)
        SELECT ?, Escritor.id, Editora.id FROM Escritor, Editora
        WHERE Escritor.nome = ? AND Editora.nome = ?
    """, LIVROS)


def listar_livros(conn):
    return conn.execute("""
        SELECT Livro.titulo, Escritor.nome, Editora.nome
        FROM Livro
        INNER JOIN Escritor ON Livro.escritor_id = Escritor.id
        INNER JOIN Editora ON Livro.editora_id = Editora.id
        ORDER BY Livro.titulo
    """).fetchall()


def main():
    conn = sqlite3.connect(BANCO)
    try:
        conn.execute("PRAGMA foreign_keys = ON")
        with conn:
            criar_tabelas(conn)
            inserir_dados(conn)
        for titulo, escritor, editora in listar_livros(conn):
            print(f"{titulo:<20} {escritor:<20} {editora}")
    finally:
        conn.close()


if __name__ == "__main__":
    main()
