import sqlite3
from db import init_db

def add_test_data():
    conn = sqlite3.connect('jdm_parts.db')
    cursor = conn.cursor()

    # Добавляем тестового клиента
    cursor.execute("INSERT OR IGNORE INTO clients (name, phone, email) VALUES (?, ?, ?)", 
                   ('Иван Иванов', '+79991234567', 'ivan@example.com'))

    # Добавляем тестовые запчасти (с указанием остатков в Японии и РФ)
    cursor.execute("INSERT OR IGNORE INTO parts (name, article, price, stock_japan, stock_russia) VALUES (?, ?, ?, ?, ?)", 
                   ('Двигатель Toyota 2JZ-GTE', 'TOY-2JZ-001', 250000.0, 5, 2))
    cursor.execute("INSERT OR IGNORE INTO parts (name, article, price, stock_japan, stock_russia) VALUES (?, ?, ?, ?, ?)", 
                   ('Коробка передач Nissan RB26', 'NIS-RB26-002', 180000.0, 3, 0))

    # Создаем тестовый заказ
    cursor.execute("INSERT INTO orders (client_id, part_id, status) VALUES (?, ?, ?)", 
                   (1, 1, 'Ожидает доставки из Японии'))

    conn.commit()
    conn.close()
    print("✅ Тестовые данные успешно добавлены.")

def show_data():
    conn = sqlite3.connect('jdm_parts.db')
    cursor = conn.cursor()

    print("\n--- 📋 СПИСОК ТЕКУЩИХ ЗАКАЗОВ ---")
    # Объединяем таблицы, чтобы вывести имя клиента и название запчасти
    cursor.execute('''
        SELECT clients.name, parts.name, parts.price, orders.status 
        FROM orders
        JOIN clients ON orders.client_id = clients.id
        JOIN parts ON orders.part_id = parts.id
    ''')
    orders = cursor.fetchall()

    if not orders:
        print("Заказов пока нет.")
    else:
        for order in orders:
            print(f"Клиент: {order[0]} | Товар: {order[1]} | Цена: {order[2]} руб. | Статус: {order[3]}")
    
    conn.close()

if __name__ == "__main__":
    print("🚀 Запуск ИС отдела продаж JDM Parts...\n")
    init_db()
    add_test_data()
    show_data()
    print("\n✅ Работа программы завершена.")