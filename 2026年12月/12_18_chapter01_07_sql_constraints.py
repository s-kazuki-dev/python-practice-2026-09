
import sqlite3

conn = sqlite3.connect(':memory:')
cursor = conn.cursor()

#外部キー制約を有効化
cursor.execute("PRAGMA foreign_keys = ON;")

#設定の確認
cursor.execute("PRAGMA foreign_keys;")
rows = cursor.fetchall()
for row in rows:
    print(row)

#商品テーブルの作成
cursor.execute("""
CREATE TABLE products (
    product_id INTEGER PRIMARY KEY,
    name TEXT,
    category TEXT,
    list_price INTEGER
);
""")

#初期データの登録
cursor.execute("""
INSERT INTO products
    (product_id, name, category, list_price)
VALUES
    (1, 'コーヒー', '飲料', 400),
    (2, '紅茶', '飲料', 350),
    (3, 'ケーキ', '食品', 500),
    (4, 'クッキー', '食品', 250);
""")
conn.commit()

print('初期データ')
cursor.execute("""
SELECT *
FROM products
ORDER BY product_id ASC;
""")
rows = cursor.fetchall()
for row in rows:
    print(row)

print('課題1の具体例 主キーの重複')
try:
    cursor.execute("""
    INSERT INTO products
        (product_id, name, category, list_price)
    VALUES
        (1, 'ジュース', '飲料', 300);
    """)
    conn.commit()
    print('登録成功')
except sqlite3.IntegrityError as e:
    conn.rollback()
    print('制約違反:', e)

print('登録処理後のデータ')
cursor.execute("""
SELECT *
FROM products
ORDER BY product_id ASC;
""")
rows = cursor.fetchall()
for row in rows:
    print(row)

print('課題1-1')
try:
    cursor.execute("""
    INSERT INTO products
        (product_id, name, category, list_price)
    VALUES
        (5, 'ジュース', '飲料', 300);
    """)
    conn.commit()
    print('登録成功')
except sqlite3.IntegrityError as e:
    conn.rollback()
    print('制約違反:', e)
cursor.execute("""
SELECT * 
FROM products
ORDER BY product_id ASC;
""")
rows = cursor.fetchall()
for row in rows:
    print(row)

print('課題1-2')
try:
    cursor.execute("""
    INSERT INTO products
        (product_id, name, category, list_price)
    VALUES
        (6, 'コーヒー', '飲料', 600);
    """)
    conn.commit()
    print('登録成功')
except sqlite3.IntegrityError as e:
    conn.rollback()
    print('制約違反:', e)
cursor.execute("""
SELECT * 
FROM products
ORDER BY product_id ASC;
""")
rows = cursor.fetchall()
for row in rows:
    print(row)

print('課題1-3')
try:
    cursor.execute("""
    INSERT INTO products
        (name, category, list_price)
    VALUES
        ('アイス', '食品', 300),
        ('オレンジジュース', '飲料', 450);
    """)
    conn.commit()
    print('登録成功')
except sqlite3.IntegrityError as e:
    conn.rollback()
    print('制約違反:', e)
cursor.execute("""
SELECT * 
FROM products
ORDER BY product_id ASC;
""")
rows = cursor.fetchall()
for row in rows:
    print(row)

print('課題1-4')
cursor.execute("""
CREATE TABLE products_no_pk (
    product_id INTEGER,
    name TEXT,
    category TEXT,
    list_price INTEGER
);
""")

try:
    cursor.execute("""
    INSERT INTO products_no_pk
        (product_id, name, category, list_price)
    VALUES
        (1, 'コーヒー', '飲料', 400),
        (1, '紅茶', '飲料', 350),
        (2, 'ケーキ', '食品', 500),
        (2, 'ケーキ', '食品', 500);
    """)
    conn.commit()
    print('登録成功')
except sqlite3.IntegrityError as e:
    conn.rollback()
    print('制約違反:', e)

print('A')
cursor.execute("""
SELECT * 
FROM products_no_pk
ORDER BY product_id ASC;
""")
rows = cursor.fetchall()
for row in rows:
    print(row)

print('B')
cursor.execute("""
SELECT 
    COUNT(*) AS total_count,
    COUNT(product_id) AS product_id_count,
    COUNT(DISTINCT product_id) AS unique_product_count
FROM products_no_pk;
""")
rows = cursor.fetchall()
for row in rows:
    print(row)

print('C')
cursor.execute("""
SELECT
    product_id,
    COUNT(*) AS record_count,
    COUNT(DISTINCT name) AS name_count
FROM products_no_pk
GROUP BY product_id
ORDER BY product_id ASC;
""")
rows = cursor.fetchall()
for row in rows:
    print(row)

print('課題2の具体例 各種制約')
cursor.execute("""
CREATE TABLE products_constrained (
    product_id INTEGER PRIMARY KEY,
    product_code TEXT NOT NULL UNIQUE,
    name TEXT NOT NULL,
    category TEXT NOT NULL DEFAULT '未分類',
    list_price INTEGER NOT NULL CHECK(list_price >= 0)
);
""")
#正常なデータの登録
cursor.execute("""
INSERT INTO products_constrained
    (product_code, name, list_price)
VALUES
    ('P001', 'コーヒー', 400);
""")
conn.commit()

#制約違反の実験
try:
    cursor.execute("""
    INSERT INTO products_constrained
        (product_code, name, list_price)
    VALUES
        ('P002', '紅茶', -350);
    """)
    conn.commit()
    print('登録成功')
except sqlite3.IntegrityError as e:
    conn.rollback()
    print('制約違反:', e)

#登録結果の確認
cursor.execute("""
SELECT * 
FROM products_constrained
ORDER BY product_id ASC;
""")
rows = cursor.fetchall()
for row in rows:
    print(row)

print('課題2-1')
def execute_test(test_name, sql):
    print(test_name)
    try:
        cursor.execute(sql)
        conn.commit()
        print('処理成功')
    except sqlite3.IntegrityError as e:
        conn.rollback()
        print('制約違反:', e)

execute_test('実験A', """
INSERT INTO products_constrained
    (product_code, name, category, list_price)
VALUES
    ('P002', '紅茶', '飲料', 350);
""")

execute_test('実験B', """
INSERT INTO products_constrained
    (product_code, name, category, list_price)
VALUES
    ('P001', 'ケーキ', '食品', 500);
""")

execute_test('実験C', """
INSERT INTO products_constrained
    (product_code, name, category, list_price)
VALUES
    ('P003', NULL, '食品', 500);
""")

execute_test('実験D', """
INSERT INTO products_constrained
    (product_code, name, category, list_price)
VALUES
    ('P004', 'クッキー', '食品', -250);
""")

execute_test('実験E', """
INSERT INTO products_constrained
    (product_code, name, list_price)
VALUES
    ('P005', 'アイス', 300);
""")

execute_test('実験F', """
INSERT INTO products_constrained
    (product_code, name, category, list_price)
VALUES
    ('P006', 'ジュース', NULL, 300);
""")

execute_test('実験G', """
INSERT INTO products_constrained
    (product_code, name, category, list_price)
VALUES
    ('P007', '水', '飲料', 0);
""")

cursor.execute("""
SELECT *
FROM products_constrained
ORDER BY product_id ASC;
""")
rows = cursor.fetchall()
for row in rows:
    print(row)

print('課題2-2')
cursor.execute("""
CREATE TABLE customers (
    customer_id INTEGER PRIMARY KEY,
    name TEXT NOT NULL,
    email TEXT UNIQUE
);
""")

execute_test('実験A', """
INSERT INTO customers 
    (name, email)
VALUES
    ('田中', 'tanaka@example.com');
""")

execute_test('実験B', """
INSERT INTO customers 
    (name, email)
VALUES
    ('佐藤', 'sato@example.com');
""")

execute_test('実験C', """
INSERT INTO customers 
    (name, email)
VALUES
    ('鈴木', 'tanaka@example.com');
""")

execute_test('実験D', """
INSERT INTO customers 
    (name, email)
VALUES
    ('高橋', NULL);
""")

execute_test('実験E', """
INSERT INTO customers 
    (name, email)
VALUES
    ('伊藤', NULL);
""")

execute_test('実験F', """
INSERT INTO customers 
    (name, email)
VALUES
    ('田中', 'tanaka2@example.com');
""")

print('全顧客データ')
cursor.execute("""
SELECT *
FROM customers
ORDER BY customer_id ASC;
""")
rows = cursor.fetchall()
for row in rows:
    print(row)

cursor.execute("""
SELECT 
    COUNT(*) AS customer_count,
    COUNT(email) AS email_count,
    COUNT(DISTINCT email) AS unique_email_count,
    SUM(
        CASE
            WHEN email IS NULL THEN 1
            ELSE 0
        END
    ) AS missing_email_count
FROM customers;
""")
rows = cursor.fetchall()
for row in rows:
    print(row)

print('課題2-3')
cursor.execute("""
CREATE TABLE inventory (
    inventory_id INTEGER PRIMARY KEY,
    product_code TEXT NOT NULL UNIQUE,
    stock_quantity INTEGER NOT NULL DEFAULT 0 CHECK(stock_quantity >= 0),
    warehouse TEXT NOT NULL DEFAULT '東京' CHECK(warehouse IN ('東京', '大阪', '福岡'))
);
""")

execute_test('実験A',"""
INSERT INTO inventory 
    (product_code, stock_quantity, warehouse)
VALUES
    ('P001', 50, '東京');
""")

execute_test('実験B',"""
INSERT INTO inventory 
    (product_code,  warehouse)
VALUES
    ('P002', '大阪');
""")

execute_test('実験C',"""
INSERT INTO inventory 
    (product_code, stock_quantity)
VALUES
    ('P003', 30);
""")

execute_test('実験D',"""
INSERT INTO inventory 
    (product_code)
VALUES
    ('P004');
""")

execute_test('実験E',"""
INSERT INTO inventory 
    (product_code, stock_quantity, warehouse)
VALUES
    ('P005', -10, '福岡');
""")

execute_test('実験F',"""
INSERT INTO inventory 
    (product_code, stock_quantity, warehouse)
VALUES
    ('P006', 20, '名古屋');
""")

execute_test('実験G',"""
INSERT INTO inventory 
    (product_code, stock_quantity, warehouse)
VALUES
    ('P007', NULL, '東京');
""")

execute_test('実験H',"""
INSERT INTO inventory 
    (product_code, stock_quantity, warehouse)
VALUES
    ('P008', 0, '福岡');
""")

print('全在庫データ')
cursor.execute("""
SELECT *
FROM inventory
ORDER BY inventory_id ASC;
""")
rows = cursor.fetchall()
for row in rows:
    print(row)

print('倉庫別の集計')
cursor.execute("""
SELECT
    warehouse,
    COUNT(product_code) AS product_count,
    SUM(stock_quantity) AS total_stock,
    ROUND(AVG(stock_quantity), 2) AS avg_stock
FROM inventory 
GROUP BY warehouse
ORDER BY total_stock DESC;
""")
rows = cursor.fetchall()
for row in rows:
    print(row)

print('課題2-4')
cursor.execute("""
CREATE TABLE discount_products (
    product_id INTEGER PRIMARY KEY,
    name TEXT NOT NULL,
    regular_price INTEGER NOT NULL CHECK(regular_price >= 1),
    sale_price INTEGER NOT NULL CHECK(sale_price >= 0),
    CHECK(regular_price >= sale_price)
);
""")

execute_test('実験A', '''
INSERT INTO discount_products
    (name, regular_price, sale_price)
VALUES
    ('コーヒー', 400, 300);
''')

execute_test('実験B', '''
INSERT INTO discount_products
    (name, regular_price, sale_price)
VALUES
    ('紅茶', 350, 350);
''')

execute_test('実験C', '''
INSERT INTO discount_products
    (name, regular_price, sale_price)
VALUES
    ('ケーキ', 500, 600);
''')

execute_test('実験D', '''
INSERT INTO discount_products
    (name, regular_price, sale_price)
VALUES
    ('クッキー', 250, -50);
''')

execute_test('実験E', '''
INSERT INTO discount_products
    (name, regular_price, sale_price)
VALUES
    ('アイス', 300, 0);
''')

execute_test('実験F', '''
INSERT INTO discount_products
    (name, regular_price, sale_price)
VALUES
    ('ジュース', 0, 0);
''')

cursor.execute("""
SELECT
    product_id,
    name,
    regular_price,
    sale_price,
    (regular_price - sale_price) AS discount_amount,
    ROUND(
        (regular_price - sale_price) * 100.0
        / regular_price,
        2
    ) AS discount_rate,
    CASE
        WHEN sale_price = 0 THEN '無料'
        WHEN sale_price = regular_price THEN '割引なし'
        ELSE '割引あり'
    END AS discount_status
FROM discount_products
ORDER BY discount_rate DESC, product_id ASC;
""")
rows = cursor.fetchall()
for row in rows:
    print(row)

print('\n課題3の具体例 外部キー')
cursor.execute("""
CREATE TABLE sales_fk (
    sale_id INTEGER PRIMARY KEY,
    sale_date TEXT NOT NULL,
    product_id INTEGER NOT NULL,
    unit_price INTEGER NOT NULL CHECK (unit_price >= 0),
    quantity INTEGER NOT NULL CHECK(quantity >= 1),
    FOREIGN KEY(product_id)
        REFERENCES products_constrained(product_id)
);
""")
execute_test('正常な商品ID',"""
INSERT INTO sales_fk
    (sale_date, product_id, unit_price, quantity)
VALUES
    ('2026-12-01', 1, 400, 3);
""")
execute_test('存在しない商品ID', """
INSERT INTO sales_fk
    (sale_date, product_id, unit_price, quantity)
VALUES
    ('2026-12-01', 99, 600, 1);
""")
cursor.execute("""
SELECT * 
FROM sales_fk
ORDER BY sale_id ASC;
""")
rows = cursor.fetchall()
for row in rows:
    print(row)

print('\n課題3-1')
execute_test('\n実験A', """
INSERT INTO sales_fk
    (sale_date, product_id, unit_price, quantity)
VALUES
    ('2026-12-01', 2, 350, 4);
""")
execute_test('\n実験B', """
INSERT INTO sales_fk
    (sale_date, product_id, unit_price, quantity)
VALUES
    ('2026-12-02', 1, 400, 5);
""")
execute_test('\n実験C', """
INSERT INTO sales_fk
    (sale_date, product_id, unit_price, quantity)
VALUES
    ('2026-12-02', 3, 300, 2);
""")
execute_test('\n実験D', """
INSERT INTO sales_fk
    (sale_date, product_id, unit_price, quantity)
VALUES
    ('2026-12-03', 99, 600, 1);
""")
execute_test('\n実験E', """
INSERT INTO sales_fk
    (sale_date, product_id, unit_price, quantity)
VALUES
    ('2026-12-03', NULL, 400, 2);
""")
execute_test('\n実験F', """
INSERT INTO sales_fk
    (sale_date, product_id, unit_price, quantity)
VALUES
    ('2026-12-03', 1, -400, 2);
""")
execute_test('\n実験G', """
INSERT INTO sales_fk
    (sale_date, product_id, unit_price, quantity)
VALUES
    ('2026-12-03', 2, 350, 0);
""")
execute_test('\n実験H', """
INSERT INTO sales_fk
    (sale_date, product_id, unit_price, quantity)
VALUES
    ('2026-12-03', 4, 0, 3);
""")
execute_test('\n実験I', """
INSERT INTO sales_fk
    (sale_date, product_id, unit_price, quantity)
VALUES
    ('2026-12-04', 1, 350, 2);
""")
cursor.execute("""
SELECT *
FROM sales_fk;
""")
rows = cursor.fetchall()
for row in rows:
    print(row)

print('\n課題3-2')
cursor.execute("""
SELECT
    s.sale_id,
    s.sale_date,
    p.product_id,
    p.product_code,
    p.name,
    p.list_price,
    s.unit_price,
    s.quantity,
    s.unit_price * s.quantity AS sales_amount,
    CASE 
        WHEN s.unit_price < p.list_price 
            THEN '割引販売'
        WHEN s.unit_price > p.list_price
            THEN '割増販売'
        ELSE '通常販売'
    END AS price_status
FROM sales_fk AS s
INNER JOIN products_constrained AS p
    ON s.product_id = p.product_id
ORDER BY s.sale_id ASC;
""")
rows = cursor.fetchall()
for row in rows:
    print(row)

print('課題3-3')
cursor.execute("""
WITH sales_product_datas AS (
    SELECT
        product_id,
        COUNT(*) AS sales_count,
        SUM(quantity) AS total_quantity,
        SUM(unit_price * quantity) AS total_sales
    FROM sales_fk 
    GROUP BY product_id
)
SELECT
    p.product_id,
    p.product_code,
    p.name,
    COALESCE(s.sales_count, 0) AS sales_count,
    COALESCE(s.total_quantity, 0) AS total_quantity,
    COALESCE(s.total_sales, 0) AS total_sales,
    ROUND(
        s.total_sales * 1.0
        / NULLIF(s.total_quantity, 0),
        2
    ) AS avg_unit_price,
    COALESCE(
        p.list_price * s.total_quantity - s.total_sales,
        0
    ) AS total_discount,
    ROUND(
        COALESCE(s.total_sales, 0) * 100.0
        / NULLIF(
            SUM(COALESCE(s.total_sales, 0)) OVER(),
            0
        ),
        2
    ) AS sales_ratio,
    RANK() OVER(
        ORDER BY COALESCE(s.total_sales, 0) DESC
    ) AS sales_rank
FROM products_constrained AS p
LEFT JOIN sales_product_datas AS s
    ON p.product_id = s.product_id
ORDER BY sales_rank ASC, p.product_id ASC;
""")
rows = cursor.fetchall()
for row in rows:
    print(row)

print('課題3-4')
cursor.execute("""
CREATE TABLE sales_nullable_fk (
    sale_id INTEGER PRIMARY KEY,
    product_id INTEGER,
    quantity INTEGER NOT NULL CHECK (quantity >= 1),
    FOREIGN KEY(product_id)
        REFERENCES products_constrained(product_id)
);
""")
execute_test('実験A', """
INSERT INTO sales_nullable_fk
    (product_id, quantity)
VALUES
    (1, 3);
""")
execute_test('実験B', """
INSERT INTO sales_nullable_fk
    (product_id, quantity)
VALUES
    (99, 2);
""")
execute_test('実験C', """
INSERT INTO sales_nullable_fk
    (product_id, quantity)
VALUES
    (NULL, 5);
""")
execute_test('実験D', """
INSERT INTO sales_nullable_fk
    (product_id, quantity)
VALUES
    (2, 1);
""")
print('全データ')
cursor.execute("""
SELECT *
FROM sales_nullable_fk;
""")
rows = cursor.fetchall()
for row in rows:
    print(row)
print('B')
cursor.execute("""
SELECT
    s.sale_id,
    s.product_id,
    p.name,
    s.quantity
FROM products_constrained AS p
INNER JOIN sales_nullable_fk AS s
    ON p.product_id = s.product_id;
""")
rows = cursor.fetchall()
for row in rows:
    print(row)
print('C')
cursor.execute("""
SELECT 
    s.sale_id,
    s.product_id,
    p.name,
    s.quantity
FROM sales_nullable_fk AS s
LEFT JOIN products_constrained AS p
    ON p.product_id = s.product_id;
""")
rows = cursor.fetchall()
for row in rows:
    print(row)

print('\n課題4 共通データの準備')

cursor.execute("""
CREATE TABLE sample_products (
    product_id INTEGER PRIMARY KEY,
    name TEXT NOT NULL
);
""")

cursor.execute("""
INSERT INTO sample_products
    (product_id, name)
VALUES
    (1, 'コーヒー'),
    (2, '紅茶'),
    (3, 'ケーキ');
""")

cursor.execute("""
CREATE TABLE sample_sales (
    sale_id INTEGER PRIMARY KEY,
    product_id INTEGER NOT NULL,
    sales_amount INTEGER NOT NULL
);
""")

cursor.execute("""
INSERT INTO sample_sales
    (sale_id, product_id, sales_amount)
VALUES
    (1, 1, 1200),
    (2, 1, 2000),
    (3, 2, 1400);
""")

conn.commit()

print('\n課題4の具体例 RESTRICT')

cursor.execute("""
CREATE TABLE parent_restrict (
    product_id INTEGER PRIMARY KEY,
    name TEXT NOT NULL
);
""")

cursor.execute("""
CREATE TABLE child_restrict (
    sale_id INTEGER PRIMARY KEY,
    product_id INTEGER NOT NULL,
    sales_amount INTEGER NOT NULL CHECK (sales_amount >= 0),

    FOREIGN KEY (product_id)
        REFERENCES parent_restrict(product_id)
        ON DELETE RESTRICT
);
""")

#親データに初期データをコピー
cursor.execute("""
INSERT INTO parent_restrict
    (product_id, name)
SELECT
    product_id, name
FROM sample_products;
""")

#子テーブルに初期データをコピー
cursor.execute("""
INSERT INTO child_restrict
    (sale_id, product_id, sales_amount)
SELECT
    sale_id, product_id, sales_amount
FROM sample_sales;
""")

conn.commit()

execute_test('商品ID1の削除', """
DELETE FROM parent_restrict
WHERE product_id = 1;
""")

execute_test('商品ID3の削除',"""
DELETE FROM parent_restrict
WHERE product_id = 3;
""")

print('親テーブル')
cursor.execute("""
SELECT * 
FROM parent_restrict
ORDER BY product_id ASC;
""")
rows = cursor.fetchall()
for row in rows:
    print(row)

print('子テーブル')
cursor.execute("""
SELECT * 
FROM child_restrict
ORDER BY sale_id ASC;
""")
rows = cursor.fetchall()
for row in rows:
    print(row)

print('課題4-1')

cursor.execute("""
CREATE TABLE parent_cascade (
    product_id INTEGER PRIMARY KEY,
    name TEXT NOT NULL
);
""")

cursor.execute("""
CREATE TABLE child_cascade (
    sale_id INTEGER PRIMARY KEY,
    product_id INTEGER NOT NULL,
    sales_amount INTEGER NOT NULL CHECK (sales_amount >= 0),

    FOREIGN KEY (product_id)
        REFERENCES parent_cascade(product_id)
        ON DELETE CASCADE
);
""")

cursor.execute("""
INSERT INTO parent_cascade
    (product_id, name)
SELECT
    product_id, name
FROM sample_products;
""")

cursor.execute("""
INSERT INTO child_cascade
    (sale_id, product_id, sales_amount)
SELECT
    sale_id, product_id, sales_amount
FROM sample_sales;
""")

print('A')
cursor.execute("""
SELECT
    COUNT(*) AS sales_count,
    SUM(sales_amount) AS total_sales
FROM child_cascade;
""")
rows = cursor.fetchall()
for row in rows:
    print(row)

print('B')
cursor.execute("""
DELETE FROM parent_cascade
WHERE product_id = 1;
""")

print('C 親テーブル')
cursor.execute("""
SELECT *
FROM parent_cascade;
""")
rows = cursor.fetchall()
for row in rows:
    print(row)
print('C 子テーブル')
cursor.execute("""
SELECT * 
FROM child_cascade;
""")
rows = cursor.fetchall()
for row in rows:
    print(row)

print('D')
cursor.execute("""
SELECT
    COUNT(*) AS sales_count,
    SUM(sales_amount) AS total_sales
FROM child_cascade;
""")
rows = cursor.fetchall()
for row in rows:
    print(row)

print('課題4-2')

cursor.execute("""
CREATE TABLE parent_set_null (
    product_id INTEGER PRIMARY KEY,
    name TEXT NOT NULL
);
""")

cursor.execute("""
CREATE TABLE child_set_null (
    sale_id INTEGER PRIMARY KEY,
    product_id INTEGER,
    sales_amount INTEGER NOT NULL CHECK (sales_amount >= 0),

    FOREIGN KEY (product_id)
        REFERENCES parent_set_null(product_id)
        ON DELETE SET NULL
);
""")

cursor.execute("""
INSERT INTO parent_set_null
    (product_id, name)
SELECT
    product_id, name
FROM sample_products;
""")

cursor.execute("""
INSERT INTO child_set_null
    (sale_id, product_id, sales_amount)
SELECT
    sale_id, product_id, sales_amount
FROM sample_sales;
""")

conn.commit()

print('A')
cursor.execute("""
DELETE FROM parent_set_null
WHERE product_id = 1;
""")
conn.commit()

print('B 親テーブル')
cursor.execute("""
SELECT *
FROM parent_set_null;
""")
rows = cursor.fetchall()
for row in rows:
    print(row)
print('B 子テーブル')
cursor.execute("""
SELECT * 
FROM child_set_null;
""")
rows = cursor.fetchall()
for row in rows:
    print(row)

print('C')
cursor.execute("""
SELECT
    c.sale_id AS sale_id,
    c.product_id AS product_id,
    COALESCE(p.name, '商品情報なし') AS name,
    c.sales_amount AS sales_amount,
    CASE
        WHEN c.product_id IS NULL THEN '参照先なし'
        ELSE '参照先あり'
    END AS product_status
FROM child_set_null AS c
LEFT JOIN parent_set_null AS p
    ON c.product_id = p.product_id;
""")
rows = cursor.fetchall()
for row in rows:
    print(row)

print('D')
cursor.execute("""
SELECT
    COUNT(*) AS total_count,
    SUM(
        COALESCE(
            CASE 
                WHEN product_id IS NOT NULL THEN 1
                ELSE 0
            END,
            0
        )
    ) AS linked_count,
    SUM(
        COALESCE(
            CASE
                WHEN product_id IS NULL THEN 1
                ELSE 0
            END,
            0
        )
    ) AS missing_count,
    SUM(sales_amount) AS total_sales,
    SUM(
        COALESCE(
            CASE 
                WHEN product_id IS NOT NULL THEN sales_amount
                ELSE 0
            END,
            0
        )
    ) AS linked_sales,
    SUM(
        COALESCE(
            CASE
                WHEN product_id IS NULL THEN sales_amount
                ELSE 0
            END,
            0
        )
    ) AS missing_sales
FROM child_set_null;
""")
rows = cursor.fetchall()
for row in rows:
    print(row)

print('課題4-3')

cursor.execute("""
CREATE TABLE parent_update (
    product_id INTEGER PRIMARY KEY,
    name TEXT NOT NULL
);
""")

cursor.execute("""
CREATE TABLE child_update (
    sale_id INTEGER PRIMARY KEY,
    product_id INTEGER NOT NULL,
    sales_amount INTEGER NOT NULL CHECK (sales_amount >= 0),

    FOREIGN KEY (product_id)
        REFERENCES parent_update(product_id)
        ON DELETE RESTRICT
        ON UPDATE CASCADE
);
""")

cursor.execute("""
INSERT INTO parent_update
    (product_id, name)
SELECT
    product_id, name
FROM sample_products;
""")

cursor.execute("""
INSERT INTO child_update
    (sale_id, product_id, sales_amount)
SELECT
    sale_id, product_id, sales_amount
FROM sample_sales;
""")

conn.commit()

print('A')
cursor.execute("""
UPDATE parent_update
SET product_id = 10
WHERE product_id = 1;
""")
conn.commit()

print('B 親テーブル')
cursor.execute("""
SELECT * 
FROM parent_update;
""")
rows = cursor.fetchall()
for row in rows:
    print(row)

print('B 子テーブル')
cursor.execute("""
SELECT * 
FROM child_update;
""")
rows = cursor.fetchall()
for row in rows:
    print(row)

print('C')
cursor.execute("""
UPDATE parent_update
SET name = 'ブレンドコーヒー'
WHERE product_id = 10;
""")
conn.commit()

print('D')
execute_test('商品ID10の削除', """
DELETE FROM parent_update
WHERE product_id = 10;
""")

print('E')
cursor.execute("""
SELECT
    c.sale_id,
    c.product_id,
    p.name,
    c.sales_amount
FROM parent_update AS p
INNER JOIN child_update AS c
    ON p.product_id = c.product_id
ORDER BY c.sale_id ASC;
""")
rows = cursor.fetchall()
for row in rows: 
    print(row)

print('課題4-4')

print('A')
cursor.execute("""
CREATE TABLE parent_conflict (
    product_id INTEGER PRIMARY KEY,
    name TEXT NOT NULL
);
""")

cursor.execute("""
CREATE TABLE child_conflict (
    sale_id INTEGER PRIMARY KEY,
    product_id INTEGER NOT NULL,
    sales_amount INTEGER NOT NULL CHECK (sales_amount >= 0),

    FOREIGN KEY (product_id)
        REFERENCES parent_conflict(product_id)
        ON DELETE SET NULL
);
""")

cursor.execute("""
INSERT INTO parent_conflict
    (product_id, name)
SELECT
    product_id, name
FROM sample_products;
""")

cursor.execute("""
INSERT INTO child_conflict
    (sale_id, product_id, sales_amount)
SELECT
    sale_id, product_id, sales_amount
FROM sample_sales;
""")

conn.commit()

execute_test('B', """
DELETE FROM parent_conflict
WHERE product_id = 1;
""")

execute_test('C', """
DELETE FROM parent_conflict
WHERE product_id = 3;
""")

print('D')
cursor.execute("""
SELECT * 
FROM parent_conflict;
""")
rows = cursor.fetchall()
for row in rows:
    print(row)

cursor.execute("""
SELECT * 
FROM child_conflict;
""")
rows = cursor.fetchall()
for row in rows:
    print(row)

print('課題5の具体例 複合主キー')

cursor.execute("""
CREATE TABLE sample_items (
    order_id INTEGER NOT NULL,
    line_no INTEGER NOT NULL,
    product_name TEXT NOT NULL,
    quantity INTEGER NOT NULL CHECK (quantity >= 1),

    PRIMARY KEY (order_id, line_no)
);
""")

execute_test('正常な登録', """
INSERT INTO sample_items
    (order_id, line_no, product_name, quantity)
VALUES
    (1, 1, 'コーヒー', 2),
    (1, 2, 'ケーキ', 1),
    (2, 1, '紅茶', 3);
""")

execute_test('複合主キーの重複', """
INSERT INTO sample_items
    (order_id, line_no, product_name, quantity)
VALUES 
    (1, 1, 'クッキー', 5);
""")

cursor.execute("""
SELECT * 
FROM sample_items
ORDER BY order_id ASC, line_no ASC;
""")
rows = cursor.fetchall()
for row in rows:
    print(row)

print('課題5-1')

execute_test('A', """
CREATE TABLE categories (
    category_id INTEGER PRIMARY KEY,
    category_name TEXT NOT NULL UNIQUE
);
""")

execute_test('B', """
CREATE TABLE products_normalized (
    product_id INTEGER PRIMARY KEY,
    name TEXT NOT NULL,
    category_id INTEGER NOT NULL,
    list_price INTEGER NOT NULL CHECK (list_price >= 0),
    is_active INTEGER NOT NULL DEFAULT 1 CHECK (is_active IN (0, 1)),

    FOREIGN KEY(category_id)
        REFERENCES categories(category_id)
        ON DELETE RESTRICT
        ON UPDATE CASCADE
);
""")

execute_test('C', """
CREATE TABLE orders (
    order_id INTEGER PRIMARY KEY,
    order_date TEXT NOT NULL
);
""")

execute_test('D', """
CREATE TABLE order_items (
    order_id INTEGER NOT NULL,
    line_no INTEGER NOT NULL CHECK (line_no >= 1),
    product_id INTEGER NOT NULL,
    unit_price INTEGER NOT NULL CHECK (unit_price >= 0),
    quantity INTEGER NOT NULL CHECK (quantity >= 1),

    PRIMARY KEY (order_id, line_no),

    FOREIGN KEY(order_id)
        REFERENCES orders(order_id)
        ON DELETE CASCADE 
        ON UPDATE CASCADE,
    
    FOREIGN KEY(product_id)
        REFERENCES products_normalized(product_id)
        ON DELETE RESTRICT
        ON UPDATE CASCADE
);
""")

cursor.execute("""
INSERT INTO categories
    (category_id, category_name)
VALUES
    (1, '飲料'),
    (2, '食品');
""")

cursor.execute("""
INSERT INTO products_normalized
    (product_id, name, category_id, list_price)
VALUES
    (1, 'コーヒー', 1, 400),
    (2, '紅茶', 1, 350),
    (3, 'ケーキ', 2, 500),
    (4, 'クッキー', 2, 250);
""")

cursor.execute("""
INSERT INTO orders
    (order_id, order_date)
VALUES
    (1, '2026-12-01'),
    (2, '2026-12-02'),
    (3, '2026-12-03'),
    (4, '2026-12-04');
""")

cursor.execute("""
INSERT INTO order_items
    (order_id, line_no, product_id, unit_price, quantity)
VALUES
    (1, 1, 1, 400, 2),
    (1, 2, 3, 500, 1),
    (2, 1, 2, 350, 3),
    (2, 2, 1, 350, 2),
    (3, 1, 1, 400, 4),
    (3, 2, 3, 450, 2);
""")

conn.commit()

cursor.execute("""
SELECT * 
FROM categories;
""")
rows = cursor.fetchall()
for row in rows:
    print(row)

cursor.execute("""
SELECT * 
FROM products_normalized;
""")
rows = cursor.fetchall()
for row in rows:
    print(row)

cursor.execute("""
SELECT *
FROM orders;
""")
rows = cursor.fetchall()
for row in rows:
    print(row)

cursor.execute("""
SELECT *
FROM order_items;
""")
rows = cursor.fetchall()
for row in rows:
    print(row)

print('課題5-2')
cursor.execute("""
SELECT
    o.order_id AS order_id,
    o.order_date AS order_date,
    o_i.line_no AS line_no,
    p.product_id AS product_id,
    p.name AS name,
    c.category_name AS category_name,
    p.list_price AS list_price,
    o_i.unit_price AS unit_price,
    o_i.quantity AS quantity,
    o_i.unit_price * o_i.quantity AS sales_amount,
    (p.list_price - o_i.unit_price) * o_i.quantity AS discount_amount,
    CASE
        WHEN o_i.unit_price < p.list_price THEN '割引販売'
        WHEN o_i.unit_price = p.list_price THEN '通常販売'
        ELSE '定価超過'
    END AS price_status
FROM categories AS c
INNER JOIN products_normalized AS p
    ON c.category_id = p.category_id
INNER JOIN order_items AS o_i
    ON p.product_id = o_i.product_id
INNER JOIN orders AS o
    ON o.order_id = o_i.order_id
ORDER BY o_i.order_id ASC, o_i.line_no ASC;
""")
rows = cursor.fetchall()
for row in rows:
    print(row)

print('課題5-3')

cursor.execute("""
WITH order_datas AS (
    SELECT
        order_id,
        COUNT(*) AS item_count,
        COUNT(DISTINCT product_id) AS product_count,
        SUM(quantity) AS total_quantity,
        SUM(unit_price * quantity) AS total_sales,
        SUM(unit_price * quantity) * 1.0 
        / NULLIF(SUM(quantity), 0) AS avg_unit_price
    FROM order_items
    GROUP BY order_id
)
SELECT
    o.order_id AS order_id,
    o.order_date AS order_date,
    COALESCE(o_d.item_count, 0) AS item_count,
    COALESCE(o_d.product_count, 0) AS product_count,
    COALESCE(o_d.total_quantity, 0) AS total_quantity,
    COALESCE(o_d.total_sales, 0) AS total_sales,
    ROUND(o_d.avg_unit_price, 2) AS avg_unit_price,
    ROUND(
        COALESCE(o_d.total_sales, 0) * 100.0
        / NULLIF(
            SUM(COALESCE(o_d.total_sales, 0)) OVER(),
            0
        ),
        2
    ) AS sales_ratio,
    RANK() OVER(
        ORDER BY COALESCE(o_d.total_sales, 0) DESC
    ) AS sales_rank,
    CASE 
        WHEN o_d.item_count IS NULL THEN '明細なし'
        ELSE '明細あり'
    END AS order_status
FROM orders AS o
LEFT JOIN order_datas AS o_d
    ON o.order_id = o_d.order_id
ORDER BY sales_rank ASC, order_id ASC;
""")
rows = cursor.fetchall()
for row in rows:
    print(row)

print('課題5-4')
print('A')
cursor.execute("""
SELECT
    SUM(o.unit_price * o.quantity) AS actual_sales,
    SUM(p.list_price * o.quantity) AS list_price_sales,
    SUM((p.list_price - o.unit_price) * o.quantity) AS difference
FROM order_items AS o
LEFT JOIN products_normalized AS p
    ON o.product_id = p.product_id;
""")
rows = cursor.fetchall()
for row in rows:
    print(row)

execute_test('B', """
UPDATE products_normalized
SET
    name = 'ブレンドコーヒー',
    list_price = 500,
    is_active = 0
WHERE product_id = 1;
""")

print('C')
cursor.execute("""
SELECT
    SUM(o.unit_price * o.quantity) AS actual_sales,
    SUM(p.list_price * o.quantity) AS list_price_sales,
    SUM((p.list_price - o.unit_price) * o.quantity) AS difference
FROM order_items AS o
LEFT JOIN products_normalized AS p
    ON o.product_id = p.product_id;
""")
rows = cursor.fetchall()
for row in rows:
    print(row)

print('D')
cursor.execute("""
SELECT
    p.product_id AS product_id,
    p.name AS name,
    c.category_name AS category_name,
    p.list_price AS list_price
FROM products_normalized AS p
LEFT JOIN categories AS c
    ON p.category_id = c.category_id
WHERE p.is_active = 1;
""")
rows = cursor.fetchall()
for row in rows:
    print(row)

print('E')
cursor.execute("""
SELECT
    p.product_id AS product_id,
    p.name AS name,
    CASE
        WHEN p.is_active = 1 THEN '販売中'
        ELSE '販売終了'
    END AS sales_status,
    COUNT(o.order_id) AS item_count,
    COALESCE(SUM(o.quantity), 0) AS quantity,
    COALESCE(SUM(o.unit_price * o.quantity), 0) AS actual_total_sales
FROM products_normalized AS p
LEFT JOIN order_items AS o
    ON p.product_id = o.product_id
GROUP BY p.product_id, p.name;
""")
rows = cursor.fetchall()
for row in rows:
    print(row)

print('課題6-1')

print('課題6-1 AI生成コード')

cursor.execute("""
CREATE TABLE ai_products (
    product_id INTEGER PRIMARY KEY,
    product_code TEXT UNIQUE,
    name TEXT,
    list_price INTEGER CHECK (list_price > 0),
    is_active INTEGER DEFAULT 0
);
""")

cursor.execute("""
CREATE TABLE ai_orders (
    order_id INTEGER PRIMARY KEY,
    order_date TEXT
);
""")

cursor.execute("""
CREATE TABLE ai_order_items (
    order_id INTEGER PRIMARY KEY,
    line_no INTEGER,
    product_id INTEGER,
    unit_price INTEGER,
    quantity INTEGER CHECK (quantity >= 0),

    FOREIGN KEY (product_id)
        REFERENCES ai_products(product_id)
        ON DELETE CASCADE
);
""")

conn.commit()

cursor.execute("""
CREATE TABLE fixed_products (
    product_id INTEGER PRIMARY KEY,
    product_code TEXT NOT NULL UNIQUE,
    name TEXT NOT NULL,
    list_price INTEGER NOT NULL CHECK (list_price >= 0),
    is_active INTEGER NOT NULL DEFAULT 1 CHECK (is_active IN (0, 1))
);
""")

cursor.execute("""
CREATE TABLE fixed_orders (
    order_id INTEGER PRIMARY KEY,
    order_date TEXT NOT NULL
);
""")

cursor.execute("""
CREATE TABLE fixed_order_items (
    order_id INTEGER NOT NULL,
    line_no INTEGER NOT NULL,
    product_id INTEGER NOT NULL,
    unit_price INTEGER NOT NULL CHECK (unit_price >= 0),
    quantity INTEGER NOT NULL CHECK (quantity >= 1),

    PRIMARY KEY (order_id, line_no),

    FOREIGN KEY (product_id)
        REFERENCES fixed_products(product_id)
        ON DELETE RESTRICT,

    FOREIGN KEY (order_id)
        REFERENCES fixed_orders(order_id)
        ON DELETE CASCADE
)
""")

print('課題6-2')

cursor.execute("""
INSERT INTO fixed_products
    (product_id, product_code, name, list_price)
VALUES
    (1, 'P001', 'コーヒー', 400),
    (2, 'P002', '紅茶', 350),
    (3, 'P003', '水', 0);
""")

cursor.execute("""
INSERT INTO fixed_orders
    (order_id, order_date)
VALUES
    (1, '2026-12-01'),
    (2, '2026-12-02');
""")

cursor.execute("""
INSERT INTO fixed_order_items
    (order_id, line_no, product_id, unit_price, quantity)
VALUES
    (1, 1, 1, 400, 2),
    (1, 2, 2, 350, 3),
    (2, 1, 1, 350, 1);
""")

conn.commit()

execute_test('A', """
INSERT INTO fixed_products
    (product_code, name, list_price)
VALUES
    ('P001', '商品', 100);
""")
execute_test('B', """
INSERT INTO fixed_products
    (product_code, name, list_price)
VALUES
    (NULL, '商品', 100);
""")
execute_test('C', """
INSERT INTO fixed_products
    (product_code, name, list_price)
VALUES
    ('P004', '新商品', 0);
""")
execute_test('D', """
INSERT INTO fixed_products
    (product_code, name, list_price, is_active)
VALUES
    ('P005', '商品', 100, 2);
""")
execute_test('E', """
INSERT INTO fixed_order_items
    (order_id, line_no, product_id, unit_price, quantity)
VALUES
    (1, 3, 1, 500, 2);
""")
execute_test('F', """
INSERT INTO fixed_order_items
    (order_id, line_no, product_id, unit_price, quantity)
VALUES
    (1, 1, 1, 500, 1);
""")
execute_test('G', """
INSERT INTO fixed_order_items
    (order_id, line_no, product_id, unit_price, quantity)
VALUES
    (99, 2, 1, 500, 1);
""")
execute_test('H', """
INSERT INTO fixed_order_items
    (order_id, line_no, product_id, unit_price, quantity)
VALUES
    (2, 2, 99, 500, 1);
""")
execute_test('I', """
INSERT INTO fixed_order_items
    (order_id, line_no, product_id, unit_price, quantity)
VALUES
    (2, 2, 1, 500, 0);
""")
execute_test('J', """
DELETE FROM fixed_products
WHERE product_id = 1;
""")
execute_test('K', """
DELETE FROM fixed_orders
WHERE order_id = 1;
""")

cursor.execute("""
SELECT *
FROM fixed_products;
""")
rows = cursor.fetchall()
for row in rows:
    print(row)

cursor.execute("""
SELECT * 
FROM fixed_orders;
""")
rows = cursor.fetchall()
for row in rows:
    print(row)

cursor.execute("""
SELECT *
FROM fixed_order_items;
""")
rows = cursor.fetchall()
for row in rows:
    print(row)

print('課題6-3')

print('課題6-3 AI生成コード 修正前')

cursor.execute("""
SELECT
    p.product_id,
    p.name,
    COUNT(*) AS order_count,
    SUM(oi.quantity) AS total_quantity,
    SUM(p.list_price * oi.quantity) AS total_sales,
    ROUND(AVG(oi.unit_price), 2) AS avg_unit_price,
    ROUND(
        SUM(p.list_price * oi.quantity) * 100.0
        / SUM(SUM(p.list_price * oi.quantity)) OVER(),
        2
    ) AS sales_ratio,
    RANK() OVER(
        ORDER BY SUM(p.list_price * oi.quantity) DESC
    ) AS sales_rank
FROM products_normalized AS p
INNER JOIN order_items AS oi
    ON p.product_id = oi.product_id
WHERE p.is_active = 1
GROUP BY p.product_id, p.name
ORDER BY sales_rank ASC;
""")

rows = cursor.fetchall()
for row in rows:
    print(row)

print('課題6-3 B')

product_analysis_sql = """
WITH product_order_datas AS (
    SELECT
        product_id,
        COUNT(DISTINCT order_id) AS order_count,
        SUM(quantity) AS total_quantity,
        SUM(unit_price * quantity) AS total_sales,
        SUM(unit_price * quantity) * 1.0
        / NULLIF(SUM(quantity), 0) AS avg_unit_price
    FROM order_items 
    GROUP BY product_id
)
SELECT
    p.product_id AS product_id,
    p.name As name,
    COALESCE(o.order_count, 0) AS order_count,
    COALESCE(o.total_quantity, 0) AS total_quantity,
    COALESCE(o.total_sales, 0) AS total_sales,
    ROUND(o.avg_unit_price, 2) AS avg_unit_price,
    ROUND(
        COALESCE(o.total_sales, 0) * 100.0
        / NULLIF(
            COALESCE(SUM(o.total_sales) OVER(), 0),
            0
        ),
        2
    ) AS sales_ratio,
    RANK() OVER(
        ORDER BY COALESCE(o.total_sales, 0) DESC
    ) AS sales_rank
FROM products_normalized AS p
LEFT JOIN product_order_datas AS o
    ON p.product_id = o.product_id
ORDER BY sales_rank ASC, p.product_id ASC;
"""
cursor.execute(product_analysis_sql)
rows = cursor.fetchall()
for row in rows:
    print(row)

print('課題6-4')

print('課題6-4 追加データ')

execute_test('追加明細', """
INSERT INTO order_items
    (order_id, line_no, product_id, unit_price, quantity)
VALUES
    (1, 3, 3, 500, 2),
    (2, 3, 2, 350, 1),
    (4, 1, 4, 0, 2);
""")

cursor.execute(product_analysis_sql)
rows = cursor.fetchall()
for row in rows:
    print(row)


print('課題7-1')

cursor.execute("""
CREATE TABLE payments (
    payment_id INTEGER PRIMARY KEY,
    order_id INTEGER NOT NULL,
    payment_method TEXT NOT NULL CHECK (
        payment_method IN ('現金', 'クレジットカード', '電子マネー')
    ),
    payment_amount INTEGER NOT NULL CHECK (payment_amount >= 1),

    FOREIGN KEY(order_id)
        REFERENCES orders(order_id)
        ON DELETE RESTRICT
        ON UPDATE CASCADE
);
""")

print('課題7-1 B')

cursor.execute("""
INSERT INTO payments
    (payment_id, order_id, payment_method, payment_amount)
VALUES
    (1, 1, '現金', 1000),
    (2, 1, 'クレジットカード', 1300),
    (3, 2, '現金', 1000),
    (4, 2, '電子マネー', 500),
    (5, 3, 'クレジットカード', 2600);
""")

conn.commit()

cursor.execute("""
SELECT *
FROM payments
ORDER BY payment_id ASC;
""")
rows = cursor.fetchall()
for row in rows:
    print(row)

execute_test('A', """
INSERT INTO payments 
    (order_id, payment_method, payment_amount)
VALUES
    (99, '現金', 500);
""")
execute_test('B', """
INSERT INTO payments
    (order_id, payment_method, payment_amount)
VALUES
    (1, '銀行振込', 500);
""")
execute_test('C', """
INSERT INTO payments
    (order_id, payment_method, payment_amount)
VALUES
    (1, '現金', 0);
""")
execute_test('D', """
INSERT INTO payments
    (order_id, payment_method, payment_amount)
VALUES
    (1, NULL, 500);
""")
execute_test('E', """
DELETE FROM orders
WHERE order_id = 1;
""")

print('課題7-2')

print('課題7-2 修正前')

cursor.execute("""
SELECT
    o.order_id,
    COUNT(*) AS joined_row_count,
    COUNT(oi.line_no) AS item_count,
    COUNT(p.payment_id) AS payment_count,
    SUM(oi.unit_price * oi.quantity) AS total_sales,
    SUM(p.payment_amount) AS total_payment
FROM orders AS o
LEFT JOIN order_items AS oi
    ON o.order_id = oi.order_id
LEFT JOIN payments AS p
    ON o.order_id = p.order_id
GROUP BY o.order_id
ORDER BY o.order_id ASC;
""")

rows = cursor.fetchall()
for row in rows:
    print(row)

cursor.execute("""
WITH order_summary AS (
    SELECT
        order_id,
        COUNT(*) AS item_count,
        SUM(quantity) AS total_quantity,
        SUM(unit_price * quantity) AS total_sales
    FROM order_items
    GROUP BY order_id
),
payment_summary AS (
    SELECT
        order_id,
        COUNT(*) AS payment_count,
        SUM(payment_amount) AS total_payment
    FROM payments
    GROUP BY order_id
)
SELECT
    o.order_id AS order_id,
    o.order_date AS order_date,
    COALESCE(os.item_count, 0) AS item_count,
    COALESCE(os.total_quantity, 0) AS total_quantity,
    COALESCE(os.total_sales, 0) AS total_sales,
    COALESCE(ps.payment_count, 0) AS payment_count,
    COALESCE(ps.total_payment, 0) AS total_payment
FROM orders AS o
LEFT JOIN order_summary AS os
    ON o.order_id = os.order_id
LEFT JOIN payment_summary AS ps
    ON o.order_id = ps.order_id
ORDER BY o.order_id ASC;
""")
rows = cursor.fetchall()
for row in rows:
    print(row)

print('課題7-3')
payment_analysis_sql = """
WITH order_summary AS (
    SELECT
        order_id,
        COUNT(*) AS item_count,
        SUM(quantity) AS total_quantity,
        SUM(unit_price * quantity) AS total_sales
    FROM order_items
    GROUP BY order_id
),
payment_summary AS (
    SELECT
        order_id,
        COUNT(*) AS payment_count,
        SUM(payment_amount) AS total_payment
    FROM payments
    GROUP BY order_id
),
summary_datas AS (
SELECT
    o.order_id AS order_id,
    o.order_date AS order_date,
    COALESCE(os.item_count, 0) AS item_count,
    COALESCE(os.total_quantity, 0) AS total_quantity,
    COALESCE(os.total_sales, 0) AS total_sales,
    COALESCE(ps.payment_count, 0) AS payment_count,
    COALESCE(ps.total_payment, 0) AS total_payment
FROM orders AS o
LEFT JOIN order_summary AS os
    ON o.order_id = os.order_id
LEFT JOIN payment_summary AS ps
    ON o.order_id = ps.order_id
)
SELECT
    order_id,
    order_date,
    item_count,
    total_quantity,
    total_sales,
    payment_count,
    total_payment,
    (total_payment - total_sales) AS payment_difference,
    ROUND(
        total_payment * 100.0
        / NULLIF(total_sales, 0),
        2
    ) AS payment_ratio,
    ROUND(
        total_sales * 100.0
        / NULLIF(
            SUM(total_sales) OVER(), 0
        ),
        2
    ) AS sales_ratio,
    RANK() OVER(
        ORDER BY total_sales DESC
    ) AS sales_rank,
    CASE 
        WHEN total_sales = 0 AND total_payment = 0
            THEN '無料注文'
        WHEN total_sales = 0 AND total_payment >= 1
            THEN '過払い'
        WHEN total_sales >= 1 AND total_payment = 0
            THEN '未払い'
        WHEN total_payment < total_sales
            THEN '一部未払い'
        WHEN total_payment = total_sales
            THEN '決済完了'
        ELSE '過払い'
    END AS payment_status
FROM summary_datas
ORDER BY sales_rank ASC, order_id ASC;
"""

cursor.execute(payment_analysis_sql)
rows = cursor.fetchall()
for row in rows:
    print(row)

print('課題7-4')

execute_test('追加決済', """
INSERT INTO payments
    (payment_id, order_id, payment_method, payment_amount)
VALUES
    (6, 2, '現金', 600);
""")

cursor.execute(payment_analysis_sql)
rows = cursor.fetchall()
for row in rows:
    print(row)

print('C-1')
cursor.execute("""
SELECT 
    COUNT(*) AS total_count,
    SUM(quantity) AS total_quantity,
    SUM(unit_price * quantity) AS total_sales
FROM order_items;
""")
rows = cursor.fetchall()
for row in rows:
    print(row)

print('C-2')
cursor.execute("""
SELECT
    COUNT(*) AS total_count,
    SUM(payment_amount) AS total_payment
FROM payments ;
""")
rows = cursor.fetchall()
for row in rows:
    print(row)








conn.close()
