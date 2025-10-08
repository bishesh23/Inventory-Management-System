import sqlite3
from sqlite3 import Row

DB_FILE = 'inventory.db'

def get_conn():
    conn = sqlite3.connect(DB_FILE)
    conn.row_factory = Row
    return conn

def init_db():
    conn = get_conn()
    cur = conn.cursor()
    cur.execute('''
        CREATE TABLE IF NOT EXISTS products (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT NOT NULL,
            quantity INTEGER NOT NULL,
            price REAL NOT NULL
        )
    ''')
    conn.commit()
    conn.close()

def add_product(name, quantity, price):
    conn = get_conn()
    cur = conn.cursor()
    cur.execute('INSERT INTO products (name, quantity, price) VALUES (?, ?, ?)',
                (name, quantity, price))
    conn.commit()
    conn.close()

def get_products():
    conn = get_conn()
    cur = conn.cursor()
    cur.execute('SELECT * FROM products ORDER BY id')
    rows = cur.fetchall()
    conn.close()
    return [dict(r) for r in rows]

def update_product(pid, quantity, price):
    conn = get_conn()
    cur = conn.cursor()
    cur.execute('UPDATE products SET quantity = ?, price = ? WHERE id = ?',
                (quantity, price, pid))
    conn.commit()
    conn.close()

def delete_product(pid):
    conn = get_conn()
    cur = conn.cursor()
    cur.execute('DELETE FROM products WHERE id = ?', (pid,))
    conn.commit()
    conn.close()

def search_products(term):
    conn = get_conn()
    cur = conn.cursor()
    cur.execute('SELECT * FROM products WHERE name LIKE ? ORDER BY id', (f'%{term}%',))
    rows = cur.fetchall()
    conn.close()
    return [dict(r) for r in rows]
