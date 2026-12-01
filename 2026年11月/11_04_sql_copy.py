
import sqlite3

conn = sqlite3.connect("sales.db")

cursor = conn.execute("""
SELECT name, price, quantity
FROM sales
ORDER BY price DESC;
""")
rows = cursor.fetchall()
print("【商品一覧】")
for row in rows:
    print(row)

cursor = conn.execute("""
SELECT name, SUM(quantity), SUM(price * quantity)
FROM sales
WHERE price >= 400
GROUP BY name
HAVING SUM(quantity) >= 6
ORDER BY SUM(price * quantity) DESC;
""")
rows = cursor.fetchall()
print('【条件付き売上分析】')
for row in rows:
    print(row)

conn.close()