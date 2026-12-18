
import sqlite3

conn = sqlite3.connect(':memory:')
cursor = conn.cursor()

# 商品テーブルの作成
cursor.execute("""
CREATE TABLE products (
    product_id INTEGER PRIMARY KEY,
    name TEXT,
    category TEXT,
    list_price INTEGER
);
""")

# 商品データの追加
cursor.execute("""
INSERT INTO products
    (product_id, name, category, list_price)
VALUES
    (1, 'コーヒー', '飲料', 400),
    (2, '紅茶', '飲料', 350),
    (3, 'ケーキ', '食品', 500),
    (4, 'クッキー', '食品', 250);
""")

# 販売テーブルの作成
cursor.execute("""
CREATE TABLE sales (
    sale_id INTEGER PRIMARY KEY,
    sale_date TEXT,
    product_id INTEGER,
    unit_price INTEGER,
    quantity INTEGER
);
""")

# 販売データの追加
cursor.execute("""
INSERT INTO sales
    (sale_id, sale_date, product_id, unit_price, quantity)
VALUES
    (1, '2026-11-01', 1, 400, 3),
    (2, '2026-11-02', 2, 350, 4),
    (3, '2026-11-01', 3, 500, 2),
    (4, '2026-11-03', 1, 400, 5),
    (5, '2026-12-01', 1, 400, 2),
    (6, '2026-12-01', 3, 500, 1),
    (7, '2026-12-02', 99, 600, 1);
""")

conn.commit()

print('商品テーブル')

cursor.execute("""
SELECT *
FROM products
ORDER BY product_id ASC;
""")

rows = cursor.fetchall()
for row in rows:
    print(row)

print('販売テーブル')

cursor.execute("""
SELECT *
FROM sales
ORDER BY sale_id ASC;
""")

rows = cursor.fetchall()
for row in rows:
    print(row)

print('課題1の具体例 INNER JOIN')
cursor.execute("""
SELECT
    s.sale_id,
    s.product_id,
    p.name,
    p.category
FROM sales AS s
INNER JOIN products AS p
    ON s.product_id = p.product_id
ORDER BY s.sale_id ASC;
""")
rows = cursor.fetchall()
for row in rows:
    print(row)

print('課題1-1')
cursor.execute("""
SELECT
    s.sale_id,
    s.sale_date,
    p.name,
    s.unit_price,
    s.quantity,
    s.unit_price * s.quantity AS sales_amount
FROM sales AS s
INNER JOIN products AS p
    ON s.product_id = p.product_id
ORDER BY s.sale_id ASC;
""")
rows = cursor.fetchall()
for row in rows:
    print(row)

print('課題1-2')
cursor.execute("""
SELECT
    s.sale_id,
    s.sale_date,
    p.name,
    p.category,
    s.unit_price * s.quantity AS sales_amount
FROM sales AS s
INNER JOIN products AS p
    ON s.product_id = p.product_id
WHERE p.category = '飲料'
ORDER BY sales_amount DESC, s.sale_id ASC;
""")
rows = cursor.fetchall()
for row in rows:
    print(row)

print('課題1-3')
cursor.execute("""
SELECT
    p.product_id,
    p.name,
    COUNT(s.sale_id) AS sales_count,
    SUM(s.quantity) AS total_quantity,
    SUM(s.unit_price * s.quantity) AS total_sales
FROM sales AS s
INNER JOIN products AS p
    ON s.product_id = p.product_id
GROUP BY p.product_id, p.name
ORDER BY p.product_id ASC;
""")
rows = cursor.fetchall()
for row in rows:
    print(row)

print('課題2の具体例 LEFT JOIN')
cursor.execute("""
SELECT
    s.sale_id,
    s.product_id AS sales_product_id,
    p.product_id AS master_product_id,
    p.name,
    s.unit_price * s.quantity AS sales_amount
FROM sales AS s
LEFT JOIN products AS p
    ON s.product_id = p.product_id
ORDER BY s.sale_id ASC;
""")
rows = cursor.fetchall()
for row in rows:
    print(row)

print('課題2の具体例 COUNTとCOALESCE')
cursor.execute("""
SELECT
    p.product_id,
    p.name,
    COUNT(*) AS joined_row_count,
    COUNT(s.sale_id) AS sales_count,
    SUM(s.quantity) AS original_quantity,
    COALESCE(SUM(s.quantity), 0) AS total_quantity
FROM products AS p
LEFT JOIN sales AS s
    ON p.product_id = s.product_id
GROUP BY p.product_id, p.name
ORDER BY p.product_id ASC;
""")
rows = cursor.fetchall()
for row in rows:
    print(row)

print('課題2-1')
cursor.execute("""
SELECT
    s.sale_id,
    s.sale_date,
    s.product_id,
    p.name,
    p.category,
    s.unit_price * s.quantity AS sales_amount,
    CASE
        WHEN p.product_id is NULL 
            THEN '商品情報なし'
        ELSE '登録済み'
    END AS data_status
FROM sales AS s
LEFT JOIN products AS p
    ON s.product_id = p.product_id
ORDER BY s.sale_id ASC;
""")
rows = cursor.fetchall()
for row in rows:
    print(row)

print('課題2-2')
cursor.execute("""
SELECT
    p.product_id,
    p.name,
    p.category,
    COUNT(s.sale_id) AS sales_count,
    COALESCE(SUM(s.quantity), 0) AS total_quantity,
    COALESCE(SUM(s.unit_price * s.quantity), 0) AS total_sales,
    CASE
        WHEN COUNT(s.sale_id) = 0 
            THEN '販売実績なし'
        ELSE '販売実績あり'
    END AS sales_status
FROM products AS p
LEFT JOIN sales AS s
    ON p.product_id = s.product_id
GROUP BY p.product_id, p.name, p.category
ORDER BY total_sales DESC, p.product_id ASC;
""")
rows = cursor.fetchall()
for row in rows:
    print(row)

print('課題2-3')
print('A')
cursor.execute("""
SELECT
    s.sale_id,
    s.sale_date,
    s.product_id,
    s.unit_price * s.quantity AS sales_amount
FROM sales AS s
LEFT JOIN products AS p
    ON s.product_id = p.product_id
WHERE p.product_id IS NULL
ORDER BY s.sale_id ASC;
""")
rows = cursor.fetchall()
for row in rows:
    print(row)
print('B')
cursor.execute("""
SELECT
    p.product_id,
    p.name,
    p.category,
    p.list_price
FROM products AS p
LEFT JOIN sales AS s
    ON p.product_id = s.product_id
WHERE s.product_id IS NULL
ORDER BY p.product_id ASC;
""")
rows = cursor.fetchall()
for row in rows:
    print(row)

# 課題3の準備
# 在庫テーブルの作成

cursor.execute("""
CREATE TABLE product_stock (
    product_id INTEGER PRIMARY KEY,
    stock_quantity INTEGER
);
""")

cursor.execute("""
INSERT INTO product_stock
    (product_id, stock_quantity)
VALUES
    (1, 50),
    (2, 30),
    (4, 20);
""")

# 商品タグテーブルの作成

cursor.execute("""
CREATE TABLE product_tags (
    tag_id INTEGER PRIMARY KEY,
    product_id INTEGER,
    tag TEXT
);
""")

cursor.execute("""
INSERT INTO product_tags
    (tag_id, product_id, tag)
VALUES
    (1, 1, '定番'),
    (2, 1, '人気'),
    (3, 2, '定番'),
    (4, 3, '人気'),
    (5, 3, 'デザート'),
    (6, 4, 'デザート');
""")

conn.commit()

print('課題3の具体例 JOIN による行数の増加')
cursor.execute("""
SELECT
    s.sale_id,
    s.product_id,
    t.tag,
    s.unit_price * s.quantity AS sales_amount
FROM sales AS s
INNER JOIN product_tags AS t
    ON s.product_id = t.product_id
WHERE s.product_id = 1
ORDER BY s.sale_id ASC, t.tag_id ASC;
""")
rows = cursor.fetchall()
for row in rows:
    print(row)

print('課題3-1')
print('A')
cursor.execute("""
SELECT
    p.product_id,
    p.name,
    p_s.stock_quantity
FROM products AS p
INNER JOIN product_stock AS p_s
    ON p.product_id = p_s.product_id
ORDER BY p.product_id ASC;
""")
rows = cursor.fetchall()
for row in rows:
    print(row)
print('B')
cursor.execute("""
SELECT
    p.product_id,
    p.name,
    p_s.stock_quantity
FROM products AS p
LEFT JOIN product_stock AS p_s
    ON p.product_id = p_s.product_id
ORDER BY p.product_id ASC;
""")
rows = cursor.fetchall()
for row in rows:
    print(row)

print('課題3-2')
cursor.execute("""
SELECT
    p.product_id,
    p.name,
    t.tag_id,
    t.tag
FROM products AS p
INNER JOIN product_tags AS t
    ON p.product_id = t.product_id
ORDER BY p.product_id ASC, t.tag_id ASC;
""")
rows = cursor.fetchall()
for row in rows:
    print(row)

print('課題3-3')
print('A')
cursor.execute("""
SELECT
    s.sale_id,
    s.product_id,
    t.tag_id,
    t.tag,
    s.unit_price * s.quantity AS sales_amount
FROM sales AS s
INNER JOIN product_tags AS t
    ON s.product_id = t.product_id
ORDER BY s.sale_id ASC, t.tag_id ASC;
""")
rows = cursor.fetchall()
for row in rows:
    print(row)
print('B')
cursor.execute("""
SELECT
    s.product_id,
    COUNT(*) AS joined_row_count,
    SUM(s.unit_price * s.quantity) AS sales_amount
FROM sales AS s
INNER JOIN product_tags AS t
    ON s.product_id = t.product_id
GROUP BY s.product_id
ORDER BY s.product_id ASC;
""")
rows = cursor.fetchall()
for row in rows:
    print(row)

print('課題4の具体例 複数テーブルのJOIN')
cursor.execute("""
SELECT
    p.product_id,
    p.name,
    s.sale_id,
    st.stock_quantity
FROM products AS p
LEFT JOIN sales AS s
    ON p.product_id = s.product_id
LEFT JOIN product_stock AS st
    ON p.product_id = st.product_id
ORDER BY p.product_id ASC, s.sale_id ASC;
""")
rows = cursor.fetchall()
for row in rows:
    print(row)

print('課題4-1')
cursor.execute("""
SELECT
    s.sale_id,
    s.sale_date,
    s.product_id,
    p.name,
    p.category,
    s.unit_price * s.quantity AS sales_amount,
    st.stock_quantity,
    CASE 
        WHEN p.product_id IS NULL 
            THEN '商品情報なし'
        WHEN st.stock_quantity IS NULL
            THEN '在庫情報なし'
        ELSE '登録済み'
    END AS data_status
FROM sales AS s
LEFT JOIN products AS p
    ON s.product_id = p.product_id
LEFT JOIN product_stock AS st
    ON s.product_id = st.product_id
ORDER BY s.sale_id ASC;
""")
rows = cursor.fetchall()
for row in rows:
    print(row)

print('課題4-2')
cursor.execute("""
SELECT
    p.product_id,
    p.name,
    COUNT(s.sale_id) AS monthly_sales_count,
    COALESCE(SUM(quantity), 0) AS monthly_quantity,
    COALESCE(SUM(s.unit_price * s.quantity), 0) AS monthly_sales,
    CASE
        WHEN COUNT(s.sale_id) = 0
            THEN '販売実績なし'
        ELSE '販売実績あり'
    END AS sales_status
FROM products AS p
LEFT JOIN sales AS s
    ON p.product_id = s.product_id
    AND s.sale_date >= '2026-12-01'
    AND s.sale_date < '2027-01-01'
GROUP BY p.product_id, p.name
ORDER BY p.product_id ASC;
""")
rows = cursor.fetchall()
for row in rows:
    print(row)

print('課題4-3')
cursor.execute("""
SELECT
    p.product_id,
    p.name,
    t.tag,
    st.stock_quantity,
    CASE
        WHEN t.tag IS NULL THEN '人気タグなし'
        ELSE '人気タグあり'
    END AS popularity_status,
    CASE
        WHEN st.stock_quantity IS NULL THEN '在庫不明'
        WHEN st.stock_quantity = 0 THEN '在庫切れ'
        ELSE '在庫あり'
    END AS stock_status
FROM products AS p
LEFT JOIN product_tags AS t
    ON p.product_id = t.product_id
    AND t.tag = '人気'
LEFT JOIN product_stock AS st
    ON p.product_id = st.product_id
ORDER BY p.product_id ASC;
""")
rows = cursor.fetchall()
for row in rows:
    print(row)

print('課題5の具体例 事前集約')
cursor.execute("""
WITH sales_summary AS (
    SELECT
        product_id,
        SUM(unit_price * quantity) AS total_sales
    FROM sales
    GROUP BY product_id
),
tag_summary AS (
    SELECT
        product_id,
        COUNT(*) AS tag_count
    FROM product_tags
    GROUP BY product_id
)
SELECT
    p.product_id,
    p.name,
    COALESCE(ss.total_sales, 0) AS total_sales,
    COALESCE(ts.tag_count, 0) AS tag_count
FROM products AS p
LEFT JOIN sales_summary AS ss
    ON p.product_id = ss.product_id
LEFT JOIN tag_summary AS ts
    ON p.product_id = ts.product_id
ORDER BY p.product_id ASC;
""")
rows = cursor.fetchall()
for row in rows:
    print(row)

# 課題5の準備
# 入荷テーブルの作成

cursor.execute("""
CREATE TABLE restocks (
    restock_id INTEGER PRIMARY KEY,
    product_id INTEGER,
    restock_date TEXT,
    restock_quantity INTEGER
);
""")

cursor.execute("""
INSERT INTO restocks
    (restock_id, product_id, restock_date, restock_quantity)
VALUES
    (1, 1, '2026-11-01', 20),
    (2, 1, '2026-12-01', 30),
    (3, 2, '2026-11-01', 10),
    (4, 2, '2026-12-01', 15),
    (5, 4, '2026-12-01', 20);
""")

conn.commit()

print('課題5-1')
cursor.execute("""
SELECT
    p.product_id,
    p.name,
    COUNT(p.product_id) AS joined_row_count,
    COUNT(s.sale_id) AS sales_count,
    COALESCE(SUM(s.unit_price * s.quantity), 0) AS total_sales,
    COUNT(rs.restock_id) AS restock_count,
    COALESCE(SUM(rs.restock_quantity), 0) AS total_restock_quantity
FROM products AS p
LEFT JOIN sales AS s
    ON p.product_id = s.product_id
LEFT JOIN restocks AS rs
    ON p.product_id = rs.product_id
GROUP BY p.product_id, p.name
ORDER BY p.product_id ASC;
""")
rows = cursor.fetchall()
for row in rows:
    print(row)

print('課題5-2')
cursor.execute("""
WITH sales_summary AS (
    SELECT
        product_id,
        COUNT(sale_id) AS sales_count,
        SUM(quantity) AS total_quantity,
        SUM(unit_price * quantity) AS total_sales
    FROM sales 
    GROUP BY product_id
),
restock_summary AS (
    SELECT
        product_id,
        COUNT(restock_id) AS restock_count,
        SUM(restock_quantity) AS total_restock_quantity
    FROM restocks
    GROUP BY product_id
)
SELECT
    p.product_id,
    p.name,
    COALESCE(ss.sales_count, 0) AS sales_count,
    COALESCE(ss.total_quantity, 0) AS total_quantity,
    COALESCE(ss.total_sales, 0) AS total_sales,
    COALESCE(rs.restock_count, 0) AS restock_count,
    COALESCE(rs.total_restock_quantity, 0) AS total_restock_quantity,
    st.stock_quantity,
    CASE 
        WHEN st.stock_quantity IS NULL THEN '在庫不明'
        WHEN st.stock_quantity = 0 THEN '在庫切れ'
        ELSE '在庫あり'
    END AS stock_status
FROM products AS p
LEFT JOIN sales_summary AS ss
    ON p.product_id = ss.product_id
LEFT JOIN restock_summary AS rs
    ON p.product_id = rs.product_id
LEFT JOIN product_stock AS st
    ON p.product_id = st.product_id
ORDER BY p.product_id ASC;
""")
rows = cursor.fetchall()
for row in rows:
    print(row)

print('課題5-3')
cursor.execute("""
WITH test_sales AS (
    SELECT 1 AS sale_id, 1 AS product_id, 1200 AS sales_amount
    UNION ALL
    SELECT 2, 1, 1200
    UNION ALL
    SELECT 3, 1, 800
)
SELECT
    test.product_id,
    COUNT(*) AS joined_row_count,
    COUNT(test.sale_id) AS sales_count,
    COUNT(DISTINCT test.sale_id) AS distinct_sales_count,
    SUM(test.sales_amount) AS total_sales,
    SUM(DISTINCT test.sales_amount) AS distinct_total_sales
FROM test_sales AS test
INNER JOIN product_tags AS t
    ON test.product_id = t.product_id
GROUP BY test.product_id
""")
rows = cursor.fetchall()
for row in rows: 
    print(row)

print('課題6-1 AI生成コード 修正前')

cursor.execute("""
SELECT
    p.product_id,
    p.name,
    COUNT(DISTINCT s.sale_id) AS monthly_sales_count,
    COALESCE(
        SUM(DISTINCT s.unit_price * s.quantity), 0
    ) AS monthly_sales,
    COUNT(DISTINCT r.restock_id) AS monthly_restock_count,
    COALESCE(
        SUM(DISTINCT r.restock_quantity), 0
    ) AS monthly_restock_quantity,
    COALESCE(st.stock_quantity, 0) AS stock_quantity
FROM products AS p
LEFT JOIN sales AS s
    ON p.product_id = s.product_id
LEFT JOIN restocks AS r
    ON p.product_id = r.product_id
    AND r.restock_date >= '2026-12-01'
    AND r.restock_date < '2027-01-01'
LEFT JOIN product_stock AS st
    ON p.product_id = st.product_id
WHERE s.sale_date >= '2026-12-01'
    AND s.sale_date < '2027-01-01'
GROUP BY p.product_id, p.name
ORDER BY p.product_id ASC;
""")

rows = cursor.fetchall()
for row in rows:
    print(row)

print('課題6-1 AI生成コード 修正後')
cursor.execute("""
WITH monthly_sales_summary AS (
    SELECT
        product_id,
        COUNT(sale_id) AS monthly_sales_count,
        SUM(unit_price * quantity) AS monthly_sales
    FROM sales 
    WHERE sale_date >= '2026-12-01'
        AND sale_date < '2027-01-01'
    GROUP BY product_id
),
monthly_restock_summary AS (
    SELECT
        product_id,
        COUNT(restock_id) AS monthly_restock_count,
        SUM(restock_quantity) AS monthly_restock_quantity
    FROM restocks
    WHERE restock_date >= '2026-12-01'
        AND restock_date < '2027-01-01'
    GROUP BY product_id
)
SELECT
    p.product_id,
    p.name,
    COALESCE(ss.monthly_sales_count, 0) AS monthly_sales_count,
    COALESCE(ss.monthly_sales, 0) AS monthly_sales,
    COALESCE(rs.monthly_restock_count, 0) AS monthly_restock_count,
    COALESCE(rs.monthly_restock_quantity, 0) AS monthly_restock_quantity,
    st.stock_quantity
FROM products AS p
LEFT JOIN monthly_sales_summary AS ss
    ON p.product_id = ss.product_id
LEFT JOIN monthly_restock_summary AS rs
    ON p.product_id = rs.product_id
LEFT JOIN product_stock AS st
    ON p.product_id = st.product_id
ORDER BY p.product_id ASC;
""")
rows = cursor.fetchall()
for row in rows:
    print(row)

print('課題6-2')
cursor.execute("""
WITH test_sales AS (
    SELECT *
    FROM sales

    UNION ALL

    SELECT 8, '2026-12-03', 1, 400, 2

    UNION ALL

    SELECT 9, '2027-01-01', 1, 400, 1
),
test_restocks AS (
    SELECT *
    FROM restocks

    UNION ALL

    SELECT 6, 1, '2026-12-03', 30

    UNION ALL

    SELECT 7, 1, '2027-01-01', 99
),
monthly_sales_summary AS (
    SELECT
        product_id,
        COUNT(sale_id) AS monthly_sales_count,
        SUM(unit_price * quantity) AS monthly_sales
    FROM test_sales 
    WHERE sale_date >= '2026-12-01'
        AND sale_date < '2027-01-01'
    GROUP BY product_id
),
monthly_restock_summary AS (
    SELECT
        product_id,
        COUNT(restock_id) AS monthly_restock_count,
        SUM(restock_quantity) AS monthly_restock_quantity
    FROM test_restocks
    WHERE restock_date >= '2026-12-01'
        AND restock_date < '2027-01-01'
    GROUP BY product_id
)
SELECT
    p.product_id,
    p.name,
    COALESCE(ss.monthly_sales_count, 0) AS monthly_sales_count,
    COALESCE(ss.monthly_sales, 0) AS monthly_sales,
    COALESCE(rs.monthly_restock_count, 0) AS monthly_restock_count,
    COALESCE(rs.monthly_restock_quantity, 0) AS monthly_restock_quantity,
    st.stock_quantity
FROM products AS p
LEFT JOIN monthly_sales_summary AS ss
    ON p.product_id = ss.product_id
LEFT JOIN monthly_restock_summary AS rs
    ON p.product_id = rs.product_id
LEFT JOIN product_stock AS st
    ON p.product_id = st.product_id
ORDER BY p.product_id ASC;
""")
rows = cursor.fetchall()
for row in rows:
    print(row)

print('課題7-1')
cursor.execute("""
WITH november_datas AS (
    SELECT
        product_id,
        SUM(unit_price * quantity) AS november_sales
    FROM sales
    WHERE sale_date >= '2026-11-01'
        AND sale_date < '2026-12-01'
    GROUP BY product_id
),
december_datas AS (
    SELECT
        product_id,
        SUM(unit_price * quantity) AS december_sales
    FROM sales
    WHERE sale_date >= '2026-12-01'
        AND sale_date < '2027-01-01'
    GROUP BY product_id
)
SELECT
    p.product_id,
    p.name,
    COALESCE(n_d.november_sales, 0) AS november_sales,
    COALESCE(d_d.december_sales, 0) AS december_sales,
    (COALESCE(d_d.december_sales, 0) - COALESCE(n_d.november_sales, 0)) AS sales_difference,
    ROUND(
        (COALESCE(d_d.december_sales, 0) - COALESCE(n_d.november_sales, 0)) * 100.0
        / NULLIF(n_d.november_sales, 0),
        2
    ) AS growth_rate,
    ROUND(
        COALESCE(d_d.december_sales, 0) * 100.0
        / NULLIF(SUM(d_d.december_sales) OVER(), 0),
        2
    ) AS december_share,
    RANK() OVER(
        ORDER BY COALESCE(d_d.december_sales, 0) DESC
    ) AS december_rank,
    st.stock_quantity AS stock_quantity,
    CASE
        WHEN COALESCE(d_d.december_sales, 0)
            > COALESCE(n_d.november_sales, 0)
            THEN '増加'
        WHEN COALESCE(d_d.december_sales, 0)
            < COALESCE(n_d.november_sales, 0)
            THEN '減少'
        ELSE '変化なし'
    END AS sales_status
FROM products AS p
LEFT JOIN november_datas AS n_d
    ON p.product_id = n_d.product_id
LEFT JOIN december_datas AS d_d
    ON p.product_id = d_d.product_id
LEFT JOIN product_stock AS st
    ON p.product_id = st.product_id
ORDER BY p.product_id ASC;
""")
rows = cursor.fetchall()
for row in rows:
    print(row)

print('課題7-2')
cursor.execute("""
SELECT
    COUNT(s.sale_id) AS sales_count,
    SUM(s.unit_price * s.quantity) AS total_sales,
    SUM(
        CASE
            WHEN p.product_id IS NOT NULL THEN 1
            ELSE 0
        END
    ) AS registered_sales_count,
    SUM(
        CASE
            WHEN p.product_id IS NOT NULL THEN s.unit_price * s.quantity
            ELSE 0
        END
    ) AS registered_sales,
    SUM(
        CASE
            WHEN p.product_id IS NULL THEN 1
            ELSE 0
        END
    ) AS unregistered_sales_count,
    SUM(
        CASE
            WHEN p.product_id IS NULL THEN s.unit_price * s.quantity
            ELSE 0
        END
    ) AS unregistered_sales
FROM sales AS s
LEFT JOIN products AS p
    ON s.product_id = p.product_id
WHERE s.sale_date >= '2026-12-01'
    AND s.sale_date < '2027-01-01'
""")
rows = cursor.fetchall()
for row in rows:
    print(row)





conn.close()