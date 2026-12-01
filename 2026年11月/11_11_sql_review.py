
import sqlite3

conn = sqlite3.connect(":memory:")

conn.execute("""
CREATE TABLE products(
    product_id INTEGER PRIMARY KEY,
    name TEXT,
    price INTEGER
);
""")
conn.execute("""
CREATE TABLE sales_records(
    sale_id INTEGER PRIMARY KEY,
    product_id INTEGER,
    quantity INTEGER
);
""")

conn.execute("INSERT INTO products VALUES (1, 'コーヒー', 400);")
conn.execute("INSERT INTO products VALUES (2, '紅茶', 350);")
conn.execute("INSERT INTO products VALUES (3, 'ケーキ', 500);")
conn.execute("INSERT INTO products VALUES (4, '水', 200);")
conn.execute("INSERT INTO products VALUES (5, 'サンドイッチ', 650);")
conn.execute("INSERT INTO products VALUES (6, 'レモネード', 450);")

conn.execute("INSERT INTO sales_records VALUES (1, 1, 4);")
conn.execute("INSERT INTO sales_records VALUES (2, 1, 8);")
conn.execute("INSERT INTO sales_records VALUES (3, 2, 5);")
conn.execute("INSERT INTO sales_records VALUES (4, 2, 2);")
conn.execute("INSERT INTO sales_records VALUES (5, 3, 3);")
conn.execute("INSERT INTO sales_records VALUES (6, 5, 2);")
conn.execute("INSERT INTO sales_records VALUES (7, 5, 4);")

conn.commit()

print('【1. 商品一覧】')

cursor = conn.execute("""
SELECT product_id, name, price
FROM products
ORDER BY product_id ASC;
""")
rows = cursor.fetchall()
for row in rows:
    print(row)

print('-------------------')

print('【2. 450円以上の商品】')

cursor = conn.execute("""
SELECT name, price
FROM products
WHERE price >= 450
ORDER BY price DESC;
""")
rows = cursor.fetchall()
for row in rows:
    print(row)

print('---------------------')

print('【3. 販売記録の詳細】')

cursor =conn.execute("""
SELECT
    sales_records.sale_id,
    products.name AS product_name,
    products.price,
    sales_records.quantity,
    products.price * sales_records.quantity AS sales_amount
FROM sales_records
INNER JOIN products
ON sales_records.product_id = products.product_id
ORDER BY sales_records.sale_id ASC;
""")
rows = cursor.fetchall()
for row in rows:
    print(row)

print('----------------------')

print('【4. 商品別売上集計】')

cursor = conn.execute("""
SELECT
    products.name AS product_name,
    COUNT(sales_records.sale_id) AS sale_count,
    COALESCE(SUM(sales_records.quantity), 0) AS total_quantity,
    COALESCE(SUM(products.price * sales_records.quantity), 0) AS total_sales
FROM products
LEFT JOIN sales_records
ON products.product_id = sales_records.product_id
GROUP BY products.product_id, products.name, products.price
ORDER BY total_sales DESC, products.product_id ASC;
""")
rows = cursor.fetchall()
for row in rows:
    print(row)

print('----------------------')

print('【5. 売上3000円以上の商品】')

cursor = conn.execute("""
SELECT
    products.name,
    SUM(products.price * sales_records.quantity) AS total_sales
FROM products
INNER JOIN sales_records
ON products.product_id = sales_records.product_id
GROUP BY products.product_id, products.name
HAVING SUM(products.price * sales_records.quantity) >= 3000
ORDER BY total_sales DESC;
""")
rows = cursor.fetchall()
for row in rows:
    print(row)

print('-----------------------')

print('【6. 未販売の商品】')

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

print('--------------------------')

print('【7. 平均価格より高い商品】')

cursor = conn.execute("""
SELECT name, price
FROM products
WHERE price > (
    SELECT AVG(price)
    FROM products
)
ORDER BY product_id ASC;
""")
rows = cursor.fetchall()
for row in rows:
    print(row)

print('---------------------------')

print('【8. 一度に5個以上売れた商品】')

cursor = conn.execute("""
SELECT
    name,
    price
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

print('---------------------------')

print('【9. 水の価格変更】')

cursor = conn.execute("""
SELECT name, price
FROM products
WHERE product_id = ?;
""", (4,))
rows = cursor.fetchall()
for row in rows:
    print('変更前:', row)
conn.execute("""
UPDATE products
SET price = ?
WHERE product_id = ?;
""", (250, 4))
conn.commit()
cursor = conn.execute("""
SELECT name, price
FROM products
WHERE product_id = ?;
""", (4,))
rows = cursor.fetchall()
for row in rows:
    print('変更後:', row)

print('-----------------------------')

print('【10. 水の販売記録を追加】')

conn.execute("""
INSERT INTO sales_records
VALUES (?, ?, ?);
""", (8, 4, 3))
conn.commit()
cursor = conn.execute("""
SELECT *
FROM sales_records
WHERE sale_id = ?;
""", (8,))
rows = cursor.fetchall()
for row in rows:
    print(row)

print('------------------------------')

print('【11. 誤った販売記録を削除】')

cursor = conn.execute("""
SELECT *
FROM sales_records
WHERE sale_id = ?;
""", (4,))
rows = cursor.fetchall()
for row in rows:
    print('削除対象:', row)

conn.execute("""
DELETE FROM sales_records
WHERE sale_id = ?;
""", (4,))
conn.commit()
cursor = conn.execute("""
SELECT *
FROM sales_records
ORDER BY sale_id ASC;
""")
rows = cursor.fetchall()
for row in rows:
    print(row)

print('-------------------------------')

print('【12. 誤更新の取り消し】')

conn.execute("""
UPDATE products
SET price = ?
WHERE product_id = ?;
""", (999, 1))

cursor = conn.execute("""
SELECT name, price
FROM products
WHERE product_id = ?;
""", (1,))
rows = cursor.fetchall()
for row in rows:
    print('取り消し前:', row)
conn.rollback()
cursor = conn.execute("""
SELECT name, price
FROM products
WHERE product_id = ?;
""", (1,))
rows = cursor.fetchall()
for row in rows:
    print('取り消し後:', row)

print('--------------------------------')

print('【13. 最終分析レポート】')

cursor = conn.execute("""
SELECT
    products.name AS product_name,
    COUNT(sales_records.sale_id) AS sale_count,
    COALESCE(SUM(sales_records.quantity), 0) AS total_quantity,
    COALESCE(SUM(products.price * sales_records.quantity), 0) AS total_sales,
    CASE
        WHEN COUNT(sales_records.sale_id) = 0
            THEN '未販売'
        WHEN COALESCE(SUM(products.price * sales_records.quantity), 0) >= 3500
            THEN '主力商品'
        ELSE '通常商品'
    END AS sales_category,
    CASE
        WHEN products.price > (
            SELECT AVG(price)
            FROM products
        )
            THEN '平均超え'
        ELSE '平均以下'
    END AS price_category
FROM products
LEFT JOIN sales_records
ON products.product_id = sales_records.product_id
GROUP BY products.product_id, products.name, products.price
ORDER BY total_sales DESC, products.product_id ASC;
""")
rows = cursor.fetchall()
for row in rows:
    print(row)

print('----------------------------------')

conn.close()

