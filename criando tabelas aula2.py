
import sqlite3

conn = sqlite3.connect('mydatabase.db')
cursor = conn.cursor()

# Criar tabelas
cursor.execute('''
CREATE TABLE IF NOT EXISTS Escritor (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    nome TEXT
)
''')

cursor.execute('''
CREATE TABLE IF NOT EXISTS Editora (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    nome TEXT
)
''')

cursor.execute('''
CREATE TABLE IF NOT EXISTS Livro (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    titulo TEXT,
    escritor_id INTEGER,
    editora_id INTEGER,
    FOREIGN KEY (escritor_id) REFERENCES Escritor(id),
    FOREIGN KEY (editora_id) REFERENCES Editora(id)
)
''')

conn.commit()
conn.close()

































































































