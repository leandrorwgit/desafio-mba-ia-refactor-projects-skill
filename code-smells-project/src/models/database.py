import sqlite3
from contextlib import contextmanager

from src.config.settings import DATABASE_PATH

SCHEMA = [
    """CREATE TABLE IF NOT EXISTS produtos (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        nome TEXT NOT NULL,
        preco REAL NOT NULL CHECK(preco >= 0),
        estoque INTEGER NOT NULL CHECK(estoque >= 0)
    )""",
    """CREATE TABLE IF NOT EXISTS usuarios (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        nome TEXT NOT NULL,
        email TEXT NOT NULL UNIQUE
    )""",
    """CREATE TABLE IF NOT EXISTS pedidos (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        usuario_id INTEGER NOT NULL,
        total REAL NOT NULL,
        status TEXT NOT NULL,
        FOREIGN KEY(usuario_id) REFERENCES usuarios(id)
    )""",
]

@contextmanager
def get_connection():
    connection = sqlite3.connect(DATABASE_PATH)
    connection.row_factory = sqlite3.Row
    try:
        yield connection
        connection.commit()
    finally:
        connection.close()

def init_db():
    with get_connection() as connection:
        for statement in SCHEMA:
            connection.execute(statement)
        connection.execute("INSERT OR IGNORE INTO usuarios (id, nome, email) VALUES (?, ?, ?)", (1, "Maria", "maria@example.com"))
        connection.execute("INSERT OR IGNORE INTO produtos (id, nome, preco, estoque) VALUES (?, ?, ?, ?)", (1, "Teclado", 120.0, 10))
        connection.execute("INSERT OR IGNORE INTO produtos (id, nome, preco, estoque) VALUES (?, ?, ?, ?)", (2, "Mouse", 80.0, 8))
