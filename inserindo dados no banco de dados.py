
import sqlite3
conn = sqlite3 . connect ('mydatabase.db')
cursor = conn.cursor()

# insere escritor
cursor.executemany("INSERT INTO Escritor (nome) VALUES (?)", [
    ("Machado de Assis",),
    ("Clarice Lispector",),
    ("J. K. Rowling",)
])

# Insere editora
cursor = conn.cursor()
cursor.executemany("INSERT INTO Editora (nome) VALUES (?)", [
    ("Companhia das Letras",),
    ("Rocco",)
])

# Insere livro
cursor.executemany("INSERT INTO Livro (titulo, escritor_id, editora_id) VALUES (?, ?, ?)", [
    ("Dom Casmurro", 1, 1),
    ("A Hora da Estrela", 2, 1),
    ("Harry Potter", 3, 2)
])

conn.commit()

conn.close()































































































