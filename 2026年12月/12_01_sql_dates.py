
import sqlite3

conn = sqlite3.connect('sales_dates.db')
cursor = conn.cursor()

cursor.execute("""
CREATE TABLE IF NOT EXISTS sales_dates(
    id INTEGER PRIMARY KEY,
    sale_date TEXT,
    name TEXT,
    price INTEGER,
    quantity INTEGER
)
""")

cursor.execute("""
DELETE FROM sales_dates
""")

cursor.execute("""
INSERT INTO sales_dates VALUES
    (1, '2026-11-01', 'コーヒー', 400, 3),
    (2, '2026-11-02', '紅茶', 350, 4),
    (3, '2026-11-01', 'ケーキ', 500, 2),
    (4, '2026-11-03', 'コーヒー', 400, 5),
    (5, '2026-12-01', 'コーヒー', 400, 2),
    (6, '2026-12-01', 'ケーキ', 500, 1)
""")

conn.commit()

cursor.execute("""
SELECT *
FROM sales_dates
""")
rows = cursor.fetchall()
for row in rows:
    print(row)

print('11月1日～11月3日の売上')
cursor.execute("""
SELECT *
FROM sales_dates
WHERE sale_date BETWEEN '2026-11-01' AND '2026-11-03'
""")
rows = cursor.fetchall()
for row in rows:
    print(row)

print('11月2日～12月1日の売上')
cursor.execute("""
SELECT *
FROM sales_dates
WHERE sale_date BETWEEN '2026-11-02' AND '2026-12-01'
""")
rows = cursor.fetchall()
for row in rows:
    print(row)

print('11月1日～11月30日の売上')
cursor.execute("""
SELECT *
FROM sales_dates
WHERE sale_date BETWEEN '2026-11-01' AND '2026-11-30'
""")
rows = cursor.fetchall()
for row in rows:
    print(row)

print('日別販売数量')
cursor.execute("""
SELECT sale_date, SUM(quantity)
FROM sales_dates
GROUP BY sale_date
ORDER BY sale_date
""")
rows = cursor.fetchall()
for row in rows:
    print(row)
print('日別売上金額')
cursor.execute("""
SELECT sale_date, SUM(price * quantity)
FROM sales_dates
GROUP BY sale_date
ORDER BY sale_date
""")
rows = cursor.fetchall()
for row in rows:
    print(row)
print('日別販売数量と売上金額')
cursor.execute("""
SELECT sale_date, SUM(quantity), SUM(price * quantity)
FROM sales_dates
GROUP BY sale_date
ORDER BY sale_date
""")
rows = cursor.fetchall()
for row in rows:
    print(row)
print('月別販売数量')
cursor.execute("""
SELECT strftime('%Y-%m', sale_date), SUM(quantity)
FROM sales_dates
GROUP BY strftime('%Y-%m', sale_date)
ORDER BY strftime('%Y-%m', sale_date)
""")
rows = cursor.fetchall()
for row in rows:
    print(row)
print('月別売上金額')
cursor.execute("""
SELECT strftime('%Y-%m', sale_date), SUM(price * quantity)
FROM sales_dates
GROUP BY strftime('%Y-%m', sale_date)
ORDER BY strftime('%Y-%m', sale_date)
""")
rows = cursor.fetchall()
for row in rows:
    print(row)
print('月別販売数量と月別売上金額')
cursor.execute("""
SELECT strftime('%Y-%m', sale_date), SUM(quantity), SUM(price * quantity)
FROM sales_dates
GROUP BY strftime('%Y-%m', sale_date)
ORDER BY strftime('%Y-%m', sale_date)
""")
rows = cursor.fetchall()
for row in rows:
    print(row)



conn.close()

