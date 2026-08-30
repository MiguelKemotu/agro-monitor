import sqlite3
import os

DB_PATH = os.path.join(os.path.dirname(__file__), "..", "data", "safra.db")

def get_connection():
    os.makedirs(os.path.dirname(DB_PATH), exist_ok=True)
    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row
    conn.execute("PRAGMA foreign_keys = ON")
    return conn

def criar_tabelas():
    conn = get_connection()
    cursor = conn.cursor()
    cursor.executescript("""
        CREATE TABLE IF NOT EXISTS talhoes (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            nome TEXT NOT NULL,
            area_hectares REAL NOT NULL,
            cultura TEXT NOT NULL,
            latitude REAL,
            longitude REAL
        );

        CREATE TABLE IF NOT EXISTS eventos (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            talhao_id INTEGER NOT NULL,
            tipo TEXT NOT NULL CHECK(tipo IN ('plantio', 'insumo', 'colheita')),
            data TEXT NOT NULL,
            descricao TEXT,
            FOREIGN KEY (talhao_id) REFERENCES talhoes(id)
        );

        CREATE TABLE IF NOT EXISTS colheitas (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            talhao_id INTEGER NOT NULL,
            data TEXT NOT NULL,
            quantidade_kg REAL NOT NULL,
            FOREIGN KEY (talhao_id) REFERENCES talhoes(id)
        );
    """)
    conn.commit()
    conn.close()
