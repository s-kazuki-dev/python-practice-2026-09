
import sqlite3

conn = sqlite3.connect('sales_dates.db')
cursor = conn.cursor()

cursor.execute("""
SELECT *
FROM sales_dates
""")
rows = cursor.fetchall()
for row in rows:
    print(row)

print('\n===各行の売上金額===')
cursor.execute("""
SELECT id, name, price * quantity AS sales
FROM sales_dates
""")
rows = cursor.fetchall()
for row in rows:
    print(row)

print('\n===全体の売上金額===')
cursor.execute("""
SELECT SUM(price * quantity) AS total_sales
FROM sales_dates
""")
rows = cursor.fetchall()
for row in rows:
    print(row)

print('\n===商品別の売上金額===')
cursor.execute("""
SELECT name, SUM(price * quantity) AS  product_sales
FROM sales_dates
GROUP BY name
""")
rows = cursor.fetchall()
for row in rows:
    print(row)

print('課題１')
cursor.execute("""
SELECT 
    id,
    name,
    price * quantity AS sales,
    SUM(price * quantity) OVER() AS total_sales
FROM sales_dates
ORDER BY id
""")
rows = cursor.fetchall()
for row in rows:
    print(row)

print('課題２')
cursor.execute("""
SELECT 
    id,
    name,
    quantity,
    SUM(quantity) OVER() AS total_quantity
FROM sales_dates
ORDER BY id
""")
rows = cursor.fetchall()
for row in rows:
    print(row)

print('課題３')
cursor.execute("""
SELECT
    id, name, COUNT(*) OVER() AS total_count
FROM sales_dates
ORDER BY id
""")
rows = cursor.fetchall()
for row in rows:
    print(row)

print('実践問題１')
cursor.execute("""
SELECT 
    id,
    sale_date,
    name,
    price * quantity AS sales,
    SUM(price * quantity) OVER() AS monthly_sales
FROM sales_dates
WHERE sale_date BETWEEN '2026-11-01' AND '2026-11-30'
""")
rows = cursor.fetchall()
for row in rows:
    print(row)

print('実践問題２')
cursor.execute("""
SELECT
    id,
    name,
    quantity,
    AVG(quantity) OVER() AS avg_quantity
FROM sales_dates
WHERE name = 'ケーキ'
""")
rows = cursor.fetchall()
for row in rows:
    print(row)

print('実践問題３')
cursor.execute("""
WITH daily_sales AS(
    SELECT sale_date, SUM(price * quantity) AS daily_total
    FROM sales_dates
    GROUP BY sale_date
)
SELECT sale_date, daily_total, SUM(daily_total) OVER() AS total_sales
FROM daily_sales
ORDER BY sale_date ASC;
""")
rows = cursor.fetchall()
for row in rows:
    print(row)

print('課題５－１')
cursor.execute("""
WITH product_sales AS(
    SELECT name, SUM(quantity) AS product_quantity
    FROM sales_dates
    GROUP BY name
)
SELECT
    name,
    product_quantity,
    SUM(product_quantity) OVER() AS total_quantity
FROM product_sales
ORDER BY product_quantity DESC;
""")
rows = cursor.fetchall()
for row in rows:
    print(row)

print('課題5-2')
cursor.execute("""
SELECT
    name,
    SUM(quantity) AS product_quantity,
    SUM(SUM(quantity)) OVER() AS total_quantity
FROM sales_dates
GROUP BY name
ORDER BY product_quantity DESC;
""")
rows = cursor.fetchall()
for row in rows:
    print(row)

print('課題5-3')
cursor.execute("""
SELECT
    sale_date,
    SUM(price * quantity) AS daily_total,
    SUM(SUM(price * quantity)) OVER() AS total_sales
FROM sales_dates
GROUP BY sale_date
ORDER BY sale_date ASC;
""")
rows = cursor.fetchall()
for row in rows:
    print(row)

print('課題5-4')
cursor.execute("""
SELECT
    name,
    SUM(price * quantity) AS product_sales,
    SUM(SUM(price * quantity)) OVER() AS monthly_sales
FROM sales_dates
WHERE sale_date BETWEEN '2026-11-01' AND '2026-11-30'
GROUP BY name
ORDER BY product_sales DESC;
""")
rows = cursor.fetchall()
for row in rows:
    print(row)

print('課題6-1')
cursor.execute("""
SELECT 
    id,
    name,
    quantity,
    AVG(quantity) OVER() AS avg_quantity,
    quantity - AVG(quantity) OVER() AS difference
FROM sales_dates
""")
rows = cursor.fetchall()
for row in rows:
    print(row)

print('課題6-2')
cursor.execute("""
WITH product_sales AS(
    SELECT 
        name,
        SUM(price * quantity) AS product_sales
    FROM sales_dates
    GROUP BY name
)
SELECT
    name,
    product_sales,
    AVG(product_sales) OVER() AS avg_product_sales,
    product_sales - AVG(product_sales) OVER() AS difference
FROM product_sales
ORDER BY product_sales DESC;
""")
rows = cursor.fetchall()
for row in rows:
    print(row)

print('課題6-3')
cursor.execute("""
SELECT 
    id,
    name,
    price * quantity AS sales,
    SUM(price * quantity) OVER() AS monthly_sales,
    AVG(price * quantity) OVER() AS avg_sales,
    COUNT(*) OVER() AS total_count
FROM sales_dates
WHERE sale_date BETWEEN '2026-11-01' AND '2026-11-30'
ORDER BY id ASC;
""")
rows = cursor.fetchall()
for row in rows:
    print(row)

print('課題6-4')
cursor.execute("""
WITH product_datas AS(
    SELECT
        name,
        SUM(price * quantity) AS product_sales
    FROM sales_dates
    GROUP BY name
)
SELECT
    name,
    product_sales,
    AVG(product_sales) OVER() AS avg_product_sales,
    CASE
        WHEN product_sales >= AVG(product_sales) OVER()
            THEN '平均以上'
        ELSE '平均未満'
    END AS sales_status
FROM product_datas
ORDER BY product_sales DESC;
""")
rows = cursor.fetchall()
for row in rows:
    print(row)

print('課題7-1')
cursor.execute("""
SELECT 
    id,
    name,
    quantity,
    SUM(quantity) OVER() AS total_quantity,
    ROUND(
        quantity * 100.0 
        / SUM(quantity) OVER(),
        2
    ) AS quantity_ratio
FROM sales_dates
ORDER BY id ASC;
""")
rows = cursor.fetchall()
for row in rows:
    print(row)

print('課題7-2')
cursor.execute("""
WITH product_datas AS(
    SELECT 
        name,
        SUM(price * quantity) AS product_sales
    FROM sales_dates
    GROUP BY name
)
SELECT 
    name,
    product_sales,
    SUM(product_sales) OVER() AS total_sales,
    ROUND(
        product_sales * 100.0
        / SUM(product_sales) OVER(),
        2
    ) AS sales_ratio
FROM product_datas
ORDER BY product_sales DESC;
""")
rows = cursor.fetchall()
for row in rows:
    print(row)

print('課題7-3')
cursor.execute("""
SELECT 
    name,
    SUM(price * quantity) AS product_sales,
    SUM(SUM(price * quantity))  OVER() AS total_sales,
    ROUND(
        SUM(price * quantity) * 100.0
        / SUM(SUM(price * quantity)) OVER(),
        2
    ) AS sales_ratio
FROM sales_dates
GROUP BY name
ORDER BY product_sales DESC;
""")
rows = cursor.fetchall()
for row in rows:
    print(row)

print('課題7-4')
cursor.execute("""
SELECT
    name,
    SUM(price * quantity) AS product_sales,
    SUM(quantity) AS product_quantity,
    ROUND(
        SUM(price * quantity) * 100.0
        / SUM(SUM(price * quantity)) OVER(),
        2
    ) AS sales_ratio,
    ROUND(
        SUM(quantity) * 100.0
        / SUM(SUM(quantity)) OVER(),
        2
    ) AS quantity_ratio
FROM sales_dates
WHERE sale_date BETWEEN '2026-11-01' AND '2026-11-30'
GROUP BY name
ORDER BY product_sales DESC;
""")
rows = cursor.fetchall()
for row in rows:
    print(row)

print('課題8-1')
cursor.execute("""
WITH product_datas AS(
    SELECT
        name,
        SUM(price * quantity) AS product_sales,
        SUM(quantity) AS product_quantity,
        COUNT(*) AS record_count
    FROM sales_dates
    GROUP BY name
)
SELECT 
    name,
    product_sales,
    product_quantity,
    record_count,
    SUM(product_sales) OVER() AS total_sales,
    AVG(product_sales) OVER() AS avg_product_sales,
    ROUND(
        product_sales * 100.0
        / SUM(product_sales) OVER(),
        2
    ) AS sales_ratio,
    product_sales - AVG(product_sales) OVER() AS difference,
    CASE
        WHEN product_sales >= AVG(product_sales) OVER()
            THEN '平均以上'
        ELSE '平均未満'
    END AS sales_status
FROM product_datas
ORDER BY product_sales DESC;
""")
rows = cursor.fetchall()
for row in rows:
    print(row)

print('課題8-2')
cursor.execute("""
SELECT 
    sale_date,
    SUM(price * quantity) AS daily_sales,
    SUM(quantity) AS daily_quantity,
    SUM(SUM(price * quantity)) OVER() AS monthly_sales,
    ROUND(
        SUM(SUM(price * quantity)) OVER() * 1.0 / COUNT(*) OVER(),
        2
    ) AS avg_daily_sales,
    ROUND(
        SUM(price * quantity) * 100.0
        / SUM(SUM(price * quantity)) OVER(),
        2
    ) AS sales_ratio,
    ROUND(
        SUM(price * quantity) 
        - 
        SUM(SUM(price * quantity)) OVER() * 1.0 / COUNT(*) OVER(),
        2
        ) AS difference,
    CASE 
        WHEN SUM(price * quantity) >= SUM(SUM(price * quantity)) OVER() * 1.0 / COUNT(*) OVER()
            THEN '平均以上'
        ELSE '平均未満'
    END AS sales_status
FROM sales_dates
WHERE sale_date BETWEEN '2026-11-01' AND '2026-11-30'
GROUP BY sale_date
ORDER BY sale_date ASC;
""")
rows = cursor.fetchall()
for row in rows:
    print(row)



conn.close()

