
import sqlite3

conn = sqlite3.connect('sales_dates.db')
cursor = conn.cursor()

cursor.execute("""
SELECT *
FROM sales_dates
ORDER BY id
""")
rows = cursor.fetchall()
for row in rows:
    print(row)

print('具体例')
cursor.execute("""
SELECT
    id,
    name,
    price * quantity AS sales,
    ROW_NUMBER() OVER(
        ORDER BY price * quantity DESC
    ) AS sales_rank
FROM sales_dates
ORDER BY sales_rank ASC;
""")
rows = cursor.fetchall()
for row in rows:
    print(row)

print('課題1-1')
cursor.execute("""
SELECT 
    id,
    name,
    quantity,
    ROW_NUMBER() OVER(
        ORDER BY quantity DESC, id ASC
    ) AS quantity_rank
FROM sales_dates
ORDER BY quantity_rank ASC;
""")
rows = cursor.fetchall()
for row in rows:
    print(row)

print('課題1-2')
cursor.execute("""
SELECT 
    id,
    name,
    price * quantity AS sales,
    ROW_NUMBER() OVER(
        ORDER BY price * quantity DESC
    ) AS sales_rank
FROM sales_dates
ORDER BY id ASC;
""")
rows = cursor.fetchall()
for row in rows:
    print(row)

print('課題1-3')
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
    ROW_NUMBER() OVER(
        ORDER BY product_sales DESC
    ) AS sales_rank
FROM product_datas
ORDER BY sales_rank;
""")
rows = cursor.fetchall()
for row in rows:
    print(row)

print('具体例')
cursor. execute("""
SELECT
    id, 
    name,
    price,
    RANK() OVER(
        ORDER BY price DESC
    ) AS price_rank
FROM sales_dates
ORDER BY price_rank ASC, id ASC;
""")
rows = cursor.fetchall()
for row in rows:
    print(row)

print('課題2-1')
cursor.execute("""
SELECT 
    id,
    name,
    quantity,
    RANK() OVER(
        ORDER BY quantity DESC
    ) AS quantity_rank
FROM sales_dates
ORDER BY quantity_rank ASC, id ASC;
""")
rows = cursor.fetchall()
for row in rows:
    print(row)

print('課題2-2')
cursor.execute("""
SELECT 
    id,
    name,
    price,
    RANK() OVER(
        ORDER BY price ASC
    ) AS price_rank
FROM sales_dates
ORDER BY price_rank ASC, id ASC
""")
rows = cursor.fetchall()
for row in rows:
    print(row)

print('課題2-3')
cursor.execute("""
SELECT
    sale_date,
    SUM(quantity) AS daily_quantity,
    RANK() OVER(
        ORDER BY SUM(quantity) DESC
    ) AS quantity_rank
FROM sales_dates
WHERE sale_date BETWEEN '2026-11-01' AND '2026-11-30'
GROUP BY sale_date
ORDER BY quantity_rank ASC, sale_date ASC;
""")
rows = cursor.fetchall()
for row in rows:
    print(row)

print('課題2-3 CTE')
cursor.execute("""
WITH date_datas AS(
    SELECT
        sale_date,
        SUM(quantity) AS daily_quantity
    FROM sales_dates
    WHERE sale_date BETWEEN '2026-11-01' AND '2026-11-30'
    GROUP BY sale_date
)
SELECT
    sale_date,
    daily_quantity,
    RANK() OVER(
        ORDER BY daily_quantity DESC
    ) AS quantity_rank
FROM date_datas
ORDER BY quantity_rank ASC, sale_date ASC;
""")
rows = cursor.fetchall()
for row in rows:
    print(row)

print('課題2-4')
cursor.execute("""
SELECT
    id,
    name,
    quantity,
    ROW_NUMBER() OVER(
        ORDER BY quantity DESC, id ASC
    ) AS row_num,
    RANK() OVER(
        ORDER BY quantity DESC
    ) AS quantity_rank
FROM sales_dates
ORDER BY row_num ASC;
""")
rows = cursor.fetchall()
for row in rows:
    print(row)

print('具体例')
cursor.execute("""
SELECT 
    id,
    name,
    price,
    DENSE_RANK() OVER(
        ORDER BY price DESC
    ) AS price_rank
FROM sales_dates
ORDER BY price_rank ASC, id ASC;
""")
rows = cursor.fetchall()
for row in rows:
    print(row)

print('課題3-1')
cursor.execute("""
SELECT
    id,
    name,
    quantity,
    DENSE_RANK() OVER(
        ORDER BY quantity DESC
    ) AS quantity_rank
FROM sales_dates
ORDER BY quantity_rank ASC, id ASC;
""")
rows = cursor.fetchall()
for row in rows:
    print(row)

print('課題3-2')
cursor.execute("""
SELECT
    id,
    name,
    price,
    DENSE_RANK() OVER(
        ORDER BY price ASC
    ) AS price_rank
FROM sales_dates
ORDER BY price_rank ASC, id ASC
""")
rows = cursor.fetchall()
for row in rows:
    print(row)

print('課題3-3')
cursor.execute("""
WITH date_datas AS (
    SELECT
        sale_date,
        SUM(quantity) AS daily_quantity
    FROM sales_dates
    GROUP BY sale_date
)
SELECT 
    sale_date,
    daily_quantity,
    RANK() OVER(
        ORDER BY daily_quantity DESC
    ) AS quantity_rank,
    DENSE_RANK() OVER(
        ORDER BY daily_quantity DESC
    ) AS dense_quantity_rank
FROM date_datas
ORDER BY quantity_rank ASC, sale_date ASC;
""")
rows = cursor.fetchall()
for row in rows:
    print(row)

print('課題3-4')
cursor.execute("""
SELECT
    id,
    name,
    price,
    ROW_NUMBER() OVER(
        ORDER BY price DESC, id ASC
    ) AS row_num,
    RANK() OVER(
        ORDER BY price DESC
    ) AS price_rank,
    DENSE_RANK() OVER(
        ORDER BY price DESC
    ) AS dense_price_rank
FROM sales_dates
ORDER BY row_num ASC;
""")
rows = cursor.fetchall()
for row in rows:
    print(row)

print('課題4-1')
cursor.execute("""
WITH date_datas AS(
    SELECT 
        sale_date,
        SUM(quantity) AS daily_quantity
    FROM sales_dates
    WHERE sale_date BETWEEN '2026-11-01' AND '2026-11-30'
    GROUP BY sale_date
)
SELECT
    sale_date,
    daily_quantity,
    ROW_NUMBER() OVER(
        ORDER BY daily_quantity DESC, sale_date ASC
    ) AS row_num,
    RANK() OVER(
        ORDER BY daily_quantity DESC
    ) AS quantity_rank,
    DENSE_RANK() OVER(
        ORDER BY daily_quantity DESC
    ) AS dense_quantity_rank
FROM date_datas
ORDER BY row_num ASC;
""")
rows = cursor.fetchall()
for row in rows:
    print(row)

print('課題4-2')
cursor.execute("""
WITH product_datas AS (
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
    RANK() OVER(
        ORDER BY product_sales DESC
    ) AS sales_rank,
    RANK() OVER(
        ORDER BY product_quantity DESC
    ) AS quantity_rank,
    RANK() OVER(
        ORDER BY record_count DESC
    ) AS count_rank
FROM product_datas
ORDER BY sales_rank ASC;
""")
rows = cursor.fetchall()
for row in rows:
    print(row)

print('課題4-3')
cursor.execute("""
WITH date_datas AS(
    SELECT 
        sale_date,
        SUM(price * quantity) AS daily_sales
    FROM sales_dates
    GROUP BY sale_date
)
SELECT 
    sale_date,
    daily_sales,
    SUM(daily_sales) OVER() AS total_sales,
    ROUND(
        daily_sales * 100.0
        / SUM(daily_sales) OVER(),
        2
    ) AS sales_ratio,
    RANK() OVER(
        ORDER BY daily_sales DESC
    ) AS sales_rank,
    DENSE_RANK() OVER(
        ORDER BY daily_sales DESC
    ) AS dense_sales_rank
FROM date_datas
ORDER BY sales_rank ASC;
""")
rows = cursor.fetchall()
for row in rows:
    print(row)

print('課題4-4')
cursor.execute("""
SELECT 
    sale_date,
    SUM(price * quantity) AS daily_sales,
    SUM(quantity) AS daily_quantity,
    ROUND(AVG(SUM(price * quantity)) OVER(), 2) AS avg_daily_sales,
    RANK() OVER(
        ORDER BY SUM(price * quantity) DESC
    ) AS sales_rank,
    RANK() OVER(
        ORDER BY SUM(quantity) DESC
    ) AS quantity_rank,
    CASE
        WHEN SUM(price * quantity) >= AVG(SUM(price * quantity)) OVER()
            THEN '平均以上'
        ELSE '平均未満'
    END AS sales_status
FROM sales_dates
WHERE sale_date BETWEEN '2026-11-01' AND '2026-11-30'
GROUP BY sale_date
ORDER BY sales_rank ASC;
""")
rows = cursor.fetchall()
for row in rows:
    print(row)

print('具体例')
cursor.execute("""
WITH ranked_sales AS (
    SELECT
        id,
        name,
        price * quantity AS sales,
        ROW_NUMBER() OVER(
            ORDER BY price * quantity DESC, id ASC
        ) AS sales_rank
    FROM sales_dates
)
SELECT 
    id,
    name,
    sales,
    sales_rank
FROM ranked_sales
WHERE sales_rank <= 3
ORDER BY sales_rank ASC;
""")
rows = cursor.fetchall()
for row in rows:
    print(row)

print('課題5-1')
cursor.execute("""
WITH ranked_sales AS (
    SELECT
        id,
        name,
        quantity,
        ROW_NUMBER() OVER(
            ORDER BY quantity DESC, id ASC
        ) AS quantity_rank
    FROM sales_dates
)
SELECT
    id,
    name,
    quantity,
    quantity_rank
FROM ranked_sales
WHERE quantity_rank <= 4
ORDER BY quantity_rank ASC;
""")
rows = cursor.fetchall()
for row in rows:
    print(row)

print('課題5-2')
cursor.execute("""
WITH ranked_sales AS (
    SELECT
        id,
        name,
        quantity,
        RANK() OVER(
            ORDER BY quantity DESC
        ) AS quantity_rank
    FROM sales_dates
)
SELECT
    id,
    name,
    quantity,
    quantity_rank
FROM ranked_sales
WHERE quantity_rank <= 4
ORDER BY quantity_rank ASC, id ASC
""")
rows = cursor.fetchall()
for row in rows:
    print(row)

print('課題5-3')
cursor.execute("""
WITH ranked_sales AS (
    SELECT
        id,
        name,
        price,
        DENSE_RANK() OVER(
            ORDER BY price DESC
        ) AS price_rank
    FROM sales_dates
)
SELECT 
    id,
    name,
    price,
    price_rank
FROM ranked_sales
WHERE price_rank <= 2
ORDER BY price_rank ASC, id ASC
""")
rows = cursor.fetchall()
for row in rows:
    print(row)

print('課題5-4')
cursor.execute("""
WITH ranked_sales AS (
    SELECT
        name,
        SUM(price * quantity) AS product_sales,
        SUM(quantity) AS product_quantity,
        ROW_NUMBER() OVER(
            ORDER BY SUM(price * quantity) DESC, name ASC
        ) AS sales_rank
    FROM sales_dates
    GROUP BY name
)
SELECT 
    name,
    product_sales,
    product_quantity,
    sales_rank
FROM ranked_sales
WHERE sales_rank <= 2
ORDER BY sales_rank ASC;
""")
rows = cursor.fetchall()
for row in rows:
    print(row)

print('課題5-5')
cursor.execute("""
WITH product_datas AS (
    SELECT 
        name,
        SUM(price * quantity) AS product_sales,
        SUM(SUM(price * quantity)) OVER() AS total_sales,
        ROUND(
            SUM(price * quantity) * 100.0
            / SUM(SUM(price * quantity)) OVER(),
            2
        ) AS sales_ratio,
        ROW_NUMBER() OVER(
            ORDER BY SUM(price * quantity) DESC, name ASC
        ) AS sales_rank
    FROM sales_dates
    GROUP BY name
)
SELECT 
    name,
    product_sales,
    total_sales,
    sales_ratio,
    sales_rank
FROM product_datas
WHERE sales_rank <= 2
ORDER BY sales_rank ASC;
""")
rows = cursor.fetchall()
for row in rows:
    print(row)

print('具体例')
cursor.execute("""
WITH product_datas AS (
    SELECT
        name,
        SUM(quantity) AS product_quantity,
        COUNT(*) AS record_count,
        AVG(quantity) AS avg_quantity
    FROM sales_dates
    GROUP BY name
)
SELECT 
    name,
    product_quantity,
    record_count,
    ROUND(avg_quantity, 2) AS avg_quantity,
    RANK() OVER(
        ORDER BY product_quantity DESC
    ) AS quantity_rank,
    RANK() OVER(
        ORDER BY avg_quantity DESC
    ) AS avg_quantity_rank
FROM product_datas
ORDER BY quantity_rank ASC;
""")
rows = cursor.fetchall()
for row in rows:
    print(row)

print('課題6-1')
cursor.execute("""
WITH product_datas AS (
    SELECT
        name,
        SUM(price * quantity) AS product_sales,
        COUNT(*) AS record_count,
        AVG(price * quantity) AS avg_record_sales
    FROM sales_dates
    GROUP BY name
)
SELECT
    name,
    product_sales,
    record_count,
    ROUND(avg_record_sales, 2) AS avg_record_sales,
    RANK() OVER(
        ORDER BY product_sales DESC
    ) AS sales_rank,
    RANK() OVER(
        ORDER BY avg_record_sales DESC
    ) AS avg_sales_rank
FROM product_datas
ORDER BY sales_rank ASC;
""")
rows = cursor.fetchall()
for row in rows:
    print(row)

print('課題6-2')
cursor.execute("""
WITH monthly_datas AS (
    SELECT 
        strftime('%Y-%m', sale_date) AS sale_month,
        SUM(price * quantity) AS monthly_sales,
        sUM(quantity) AS monthly_quantity,
        COUNT(*) AS record_count
    FROM sales_dates
    GROUP BY strftime('%Y-%m', sale_date)
)
SELECT 
    sale_month,
    monthly_sales,
    monthly_quantity,
    record_count,
    RANK() OVER(
        ORDER BY monthly_sales DESC
    ) AS sales_rank,
    RANK() OVER(
        ORDER BY monthly_quantity DESC
    ) AS quantity_rank,
    ROUND(
        monthly_sales * 100.0
        / SUM(monthly_sales) OVER(),
        2
    ) AS sales_ratio
FROM monthly_datas
ORDER BY sales_rank ASC;
""")
rows = cursor.fetchall()
for row in rows:
    print(row)

print('課題6-3')
cursor.execute("""
WITH daily_and_product_datas AS (
    SELECT
        sale_date,
        name,
        sUM(price * quantity) AS daily_product_sales,
        SUM(quantity) AS daily_product_quantity
    FROM sales_dates
    GROUP BY sale_date, name
)
SELECT 
    sale_date,
    name,
    daily_product_sales,
    daily_product_quantity,
    RANK() OVER(
        ORDER BY daily_product_sales DESC
    ) AS sales_rank
FROM daily_and_product_datas
ORDER BY sales_rank ASC;
""")
rows = cursor.fetchall()
for row in rows:
    print(row)

print('課題6-4')
cursor.execute("""
WITH daily_datas AS (
    SELECT 
        sale_date,
        SUM(price * quantity) AS daily_sales,
        SUM(quantity) AS daily_quantity,
        SUM(price * quantity) * 1.0 / SUM(quantity) AS avg_unit_price
    FROM sales_dates
    GROUP BY sale_date
)
SELECT
    sale_date,
    daily_sales,
    daily_quantity,
    ROUND(avg_unit_price, 2) AS avg_unit_price,
    RANK() OVER(
        ORDER BY daily_sales DESC
    ) AS sales_rank,
    RANK() OVER(
        ORDER BY avg_unit_price DESC
    ) AS unit_price_rank
FROM daily_datas
ORDER BY sales_rank ASC;
""")
rows = cursor.fetchall()
for row in rows:
    print(row)

print('課題7-1')
cursor.execute("""
WITH product_datas AS (
    SELECT
        name,
        SUM(price * quantity) AS product_sales,
        SUM(quantity) AS product_quantity,
        COUNT(*) AS record_count,
        AVG(price * quantity) AS avg_record_sales,
        SUM(price * quantity) * 1.0 / SUM(quantity) AS avg_unit_price
    FROM sales_dates
    GROUP BY name
),
product_datas_new AS(
    SELECT 
        name,
        product_sales,
        product_quantity,
        record_count,
        avg_record_sales,
        avg_unit_price,
        SUM(product_sales)  OVER() AS total_sales,
        ROUND(
            product_sales * 100.0
            / SUM(product_sales) OVER(),
            2
        ) AS sales_ratio,
        AVG(product_sales) OVER() AS avg_product_sales
    FROM product_datas
)
SELECT 
    name,
    product_sales,
    product_quantity,
    record_count,
    ROUND(avg_record_sales, 2) AS avg_record_sales,
    ROUND(avg_unit_price, 2) AS avg_unit_price,
    total_sales,
    sales_ratio,
    ROUND(avg_product_sales, 2) AS avg_prodcut_sales,
    ROUND(product_sales - avg_product_sales, 2) AS sales_difference,
    RANK() OVER(
        ORDER BY product_sales DESC
    ) AS sales_rank,
    RANK() OVER(
        ORDER BY product_quantity DESC
    ) AS quantity_rank,
    RANK() OVER(
        ORDER BY avg_record_sales DESC
    ) AS avg_sales_rank,
    CASE
        WHEN product_sales >= avg_product_sales
            THEN '平均以上'
        ELSE '平均未満'
    END AS sales_status
FROM product_datas_new
ORDER BY sales_rank ASC;
""")
rows = cursor.fetchall()
for row in rows:
    print(row)

print('課題7-2')
cursor.execute("""
WITH product_datas AS (
    SELECT 
        name,
        SUM(price * quantity) AS product_sales,
        SUM(quantity) AS product_quantity,
        COUNT(*) AS record_count
    FROM sales_dates
    WHERE sale_date BETWEEN '2026-11-01' AND '2026-11-30'
    GROUP BY name
),
product_datas_new AS (
    SELECT
        name,
        product_sales,
        product_quantity,
        record_count,
        SUM(product_sales) OVER() AS monthly_sales,
        ROUND(
            product_sales * 100.0
            / SUM(product_sales) OVER(),
            2
        ) AS sales_ratio,
        ROW_NUMBER() OVER(
            ORDER BY product_sales DESC, name ASC
        ) AS sales_rank,
        RANK() OVER(
            ORDER BY product_quantity DESC
        ) AS quantity_rank
    FROM product_datas
)
SELECT 
    name,
    product_sales,
    product_quantity,
    record_count,
    monthly_sales,
    sales_ratio,
    sales_rank,
    quantity_rank
FROM product_datas_new
WHERE sales_rank <= 2
ORDER BY sales_rank ASC;
""")
rows = cursor.fetchall()
for row in rows:
    print(row)

print('課題7-3')
cursor.execute("""
WITH record_datas AS (
    SELECT 
        id,
        name,
        quantity,
        price * quantity AS sales,
        SUM(quantity) OVER() AS total_quantity,
        ROUND(
            quantity * 100.0
            / SUM(quantity) OVER(),
            2
        ) AS quantity_ratio,
        ROW_NUMBER() OVER(
            ORDER BY quantity DESC, id ASC
        ) AS row_num,
        RANK() OVER(
            ORDER BY quantity DESC
        ) AS quantity_rank,
        DENSE_RANK() OVER(
            ORDER BY quantity DESC
        ) AS dense_quantity_rank
    FROM sales_dates
)
SELECT 
    id,
    name,
    quantity,
    sales,
    total_quantity,
    quantity_ratio,
    row_num,
    quantity_rank,
    dense_quantity_rank,
    CASE 
        WHEN row_num <= 4 
            THEN '上位4件'
        ELSE '同率追加'
    END AS selection_status
FROM record_datas
WHERE quantity_rank <= 4
ORDER BY row_num ASC;
""")
rows = cursor.fetchall()
for row in rows:
    print(row)




conn.close()

