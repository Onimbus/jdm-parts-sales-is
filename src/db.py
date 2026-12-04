import sqlite3

def init_db():
    conn = sqlite3.connect('jdm_parts.db')
    cursor = conn.cursor()

    # Таблица Клиенты
    cursor.execute('''
    CREATE TABLE IF NOT EXISTS clients (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        name TEXT NOT NULL,
        phone TEXT NOT NULL,
        email TEXT
    )
    ''')

    # Таблица Запчасти (Каталог)
    cursor.execute('''
    CREATE TABLE IF NOT EXISTS parts (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        name TEXT NOT NULL,
        article TEXT UNIQUE NOT NULL,
        price REAL NOT NULL,
        stock_japan INTEGER DEFAULT 0,
        stock_russia INTEGER DEFAULT 0
    )
    ''')

    # Таблица Заказы
    cursor.execute('''
    CREATE TABLE IF NOT EXISTS orders (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        client_id INTEGER,
        part_id INTEGER,
        status TEXT DEFAULT 'Новый',
        order_date TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
        FOREIGN KEY (client_id) REFERENCES clients (id),
        FOREIGN KEY (part_id) REFERENCES parts (id)
    )
    ''')

    conn.commit()
    conn.close()
    print("База данных успешно инициализирована.")

if __name__ == "__main__":
    init_db()