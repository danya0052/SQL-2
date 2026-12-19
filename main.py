import psycopg2
from psycopg2 import sql
from datetime import datetime

# Подключение к PostgreSQL (подключение к базе данных "postgresSQL")
connection = psycopg2.connect(
    host="localhost",
    database="postgres",
    user="postgres",
    password="1234",
    port="5432"
)
connection.autocommit = True
cursor = connection.cursor()
cursor.execute("SELECT version();")
print("Успешное подключение! Версия БазыДанных:", cursor.fetchone()[0])


# создание табдицы "sales" для информации о продажах
cursor.execute("""
CREATE TABLE IF NOT EXISTS sales (
    id SERIAL PRIMARY KEY,
    product_name VARCHAR(100),
    quantity INT,
    price DECIMAL,
    sale_date DATE
);
""")

# Добавляем данные в таблицу "sales"
sales_data = [
    ("Laptop", 10, 700, datetime(2024, 1, 10)),
    ("Smartphone", 25, 300, datetime(2024, 1, 11)),
    ("Tablet", 15, 250, datetime(2024, 1, 12)),
    ("Headphones", 50, 50, datetime(2024, 1, 13)),
    ("Smartwatch", 30, 150, datetime(2024, 1, 14)),
]

for sale in sales_data:
    cursor.execute("INSERT INTO sales (product_name, quantity, price, sale_date) VALUES (%s, %s, %s, %s)", sale)

connection.commit()
print("Данные добавлены")

cursor.execute("""
SELECT product_name, SUM(quantity * price) AS total_revenue
FROM sales
GROUP BY product_name
ORDER BY total_revenue DESC
""")

revenue_data = cursor.fetchall()
for row in revenue_data:
    print(f"Продукт: {row[0]}, Общая выручка: {row[1]}")

cursor.close()
connection.close()