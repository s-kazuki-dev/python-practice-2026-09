
import sqlite3

conn = sqlite3.connect(":memory:")
conn.execute("PRAGMA foreign_keys = ON;")

conn.execute("""
CREATE TABLE products(
    product_id INTEGER PRIMARY KEY,
    name TEXT NOT NULL UNIQUE,
    price INTEGER NOT NULL
);
""")
conn.execute("""
CREATE TABLE sales_records(
    sale_id INTEGER PRIMARY KEY,
    product_id INTEGER NOT NULL,
    quantity INTEGER NOT NULL,
    unit_price INTEGER NOT NULL,
    FOREIGN KEY(product_id)
        REFERENCES products(product_id)
);
""")

conn.execute("INSERT INTO products VALUES (1, 'コーヒー', 400);")
conn.execute("INSERT INTO products VALUES (2, '紅茶', 350);")
conn.execute("INSERT INTO products VALUES (3, 'ケーキ', 500);")
conn.execute("INSERT INTO products VALUES (4, '水', 200);")
conn.execute("INSERT INTO products VALUES (5, 'サンドイッチ', 650);")

conn.execute("INSERT INTO sales_records VALUES (1, 1, 4, 400);")
conn.execute("INSERT INTO sales_records VALUES (2, 1, 8, 400);")
conn.execute("INSERT INTO sales_records VALUES (3, 2, 5, 350);")
conn.execute("INSERT INTO sales_records VALUES (4, 3, 3, 500);")
conn.execute("INSERT INTO sales_records VALUES (5, 5, 2, 600);")

conn.commit()

print('【1. 外部キー制約の確認】')

try:
    conn.execute("INSERT INTO sales_records VALUES (?, ?, ?, ?);", (6, 999, 3, 400))
    conn.commit()
    print('登録成功')
except sqlite3.IntegrityError as error:
    print('登録失敗:', error)
    conn.rollback()

print('------------------------')

print('【2. NOT NULL制約の確認】')

try:
    conn.execute("""
    INSERT INTO products
    VALUES (?, ?, ?);
    """, (6, None, 300))
    conn.commit()
    print('登録成功')
except sqlite3.IntegrityError as error:
    print('登録失敗')
    conn.rollback()

print('--------------------------')

print('【3. UNIQUE制約の確認】')

try:
    conn.execute("""
    INSERT INTO products
    VALUES (?, ?, ?);
    """, (6, 'コーヒー', 450))
    conn.commit()
    print('登録成功')
except sqlite3.IntegrityError as error:
    print('登録失敗:', error)
    conn.rollback()

print('---------------------------')

print('【4. コーヒーの価格改定】')

try:
    conn.execute("""
    UPDATE products
    SET price = ?
    WHERE product_id = ?;
    """, (500, 1))
    conn.execute("""
    INSERT INTO  sales_records
    VALUES (?, ?, ?, ?)
    """, (6, 1, 2, 500))
    conn.commit()
    print('価格変更と販売記録の追加に成功')
except sqlite3.IntegrityError as error:
    print('処理失敗:', error)
    conn.rollback()

print('----------------------------')

print('【5. トランザクションの確認】')

try:
    conn.execute("""
    UPDATE products
    SET price = ?
    WHERE product_id = ?;
    """, (999, 1))
    conn.execute("""
    INSERT INTO sales_records
    VALUES (?, ?, ?, ?);
    """, (7, 999, 2, 400))
    conn.commit()
except sqlite3.IntegrityError as error:
    print('エラー:', error)
    conn.rollback()
    print('未確定の変更を取り消しました')

cursor = conn.execute("""
SELECT name, price
FROM products
WHERE product_id = ?;
""", (1,))
rows = cursor.fetchall()
for row in rows:
    print(row)

print('----------------------------')

print('【6. 販売記録の詳細】')

cursor = conn.execute("""
SELECT
    products.name,
    sales_records.quantity,
    sales_records.unit_price,
    sales_records.quantity * sales_records.unit_price AS sales_amount
FROM sales_records
INNER JOIN products
ON sales_records.product_id = products.product_id
ORDER BY sales_records.product_id ASC;
""")
rows = cursor.fetchall()
for row in rows:
    print(row)

print('----------------------------')

print('【7. 商品別売上レポート】')

cursor = conn.execute("""
SELECT
    products.name AS product_name,
    COUNT(sales_records.sale_id) AS sale_count,
    COALESCE(SUM(sales_records.quantity), 0) AS total_quantity,
    COALESCE(SUM(sales_records.unit_price * sales_records.quantity), 0) AS total_sales,
    CASE 
        WHEN COUNT(sales_records.sale_id) = 0
            THEN '未販売'
        WHEN COALESCE(SUM(sales_records.unit_price * sales_records.quantity), 0) >= 5000
            THEN '主力商品'
        ELSE '通常商品'
    END AS sales_category
FROM products
LEFT JOIN sales_records
ON products.product_id = sales_records.product_id
GROUP BY products.product_id, products.name
ORDER BY total_sales DESC;
""")
rows = cursor.fetchall()
for row in rows:
    print(row)

print('------------------------------')

print('【8. 売上計算の誤差分析】')

cursor = conn.execute("""
SELECT 
    products.name,
    COALESCE(SUM(sales_records.unit_price * sales_records.quantity), 0) AS actual_sales,
    COALESCE(SUM(products.price * sales_records.quantity), 0) AS incorrect_sales,
    COALESCE(SUM(products.price * sales_records.quantity), 0)
    -
    COALESCE(SUM(sales_records.unit_price * sales_records.quantity), 0) AS difference
FROM products
LEFT JOIN sales_records
ON products.product_id = sales_records.product_id
GROUP BY products.product_id, products.name
ORDER BY difference DESC, products.product_id ASC;
""")
rows = cursor.fetchall()
for row in rows:
    print(row)

print('--------------------------------')

print('【9. 売上1500円以上の商品】')

cursor = conn.execute("""
SELECT 
    products.name,
    SUM(sales_records.unit_price * sales_records.quantity) AS total_sales
FROM products
INNER JOIN sales_records
ON products.product_id = sales_records.product_id
GROUP BY products.product_id, products.name
HAVING SUM(sales_records.unit_price * sales_records.quantity) >= 1500
ORDER BY total_sales DESC;
""")
rows = cursor.fetchall()
for row in rows:
    print(row)

print('--------------------------------')

print('【10. 平均価格より高い商品】')

cursor = conn.execute("""
SELECT name, price
FROM  products
WHERE price > (
    SELECT AVG(price)
    FROM products
)
ORDER BY product_id ASC;
""")
rows = cursor.fetchall()
for row in rows:
    print(row)

print('---------------------------------')

print('【11. 一度に5個以上売れた商品】')

cursor = conn.execute("""
SELECT name, price
FROM products
WHERE product_id IN (
    SELECT product_id
    FROM sales_records
    WHERE quantity >= 5
)
ORDER BY product_id ASC;
""")
rows = cursor.fetchall()
for row in rows:
    print(row)

print('----------------------------------')

print('【12. 未販売の商品】')

cursor = conn.execute("""
SELECT
    products.name,
    products.price
FROM products
LEFT JOIN sales_records
ON products.product_id = sales_records.product_id
WHERE sales_records.sale_id IS NULL
ORDER BY products.product_id ASC;
""")
rows = cursor.fetchall()
for row in rows:
    print(row)

print('-----------------------------------')

conn.close()

