import sqlite3
conn = sqlite3 . connect ('mydatabase.db')

print("\n=== INNER JOIN ===")
cursor = conn.execute("""
SELECT Livro.titulo, Escritor.nome, Editora.nome
FROM Livro
INNER JOIN Escritor ON Livro.escritor_id = Escritor.id
INNER JOIN Editora ON Livro.editora_id = Editora.id
""")
for row in cursor:
    print(row)
    
conn.close()

































































































