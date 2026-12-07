
import sqlite3

conn = sqlite3.connect('sales_dates.db')
cursor = conn.cursor()

cursor.execute("""
SELECT *
FROM sales_dates
ORDER BY id ASC;
""")
rows = cursor.fetchall()
for row in rows:
    print(row)

print('PARTITION BYの具体例')
cursor.execute("""
SELECT
    id,
    name,
    quantity,
    SUM(quantity) OVER() AS total_quantity,
    SUM(quantity) OVER(
        PARTITION BY name
    ) AS product_quantity
FROM sales_dates
ORDER BY id ASC;
""")
rows = cursor.fetchall()
for row in rows:
    print(row)

print('課題1-1')
cursor.execute("""
SELECT
    id,
    name,
    price * quantity AS sales,
    SUM(price * quantity) OVER(
        PARTITION BY name
    ) AS product_sales
FROM sales_dates
ORDER BY id ASC;
""")
rows = cursor.fetchall()
for row in rows:
    print(row)

print('課題1-2')
cursor.execute("""
SELECT
    id,
    sale_date,
    name,
    quantity,
    SUM(quantity) OVER(
        PARTITION BY sale_date
    ) AS daily_quantity
FROM sales_dates
ORDER BY id ASC;
""")
rows = cursor.fetchall()
for row in rows:
    print(row)

print('課題1-3')
cursor.execute("""
SELECT
    id,
    sale_date,
    name,
    price * quantity AS sales,
    SUM(price * quantity) OVER() AS total_sales,
    SUM(price * quantity) OVER(
        PARTITION BY name
    ) AS product_sales,
    SUM(price * quantity) OVER(
        PARTITION BY sale_date
    ) AS daily_sales
FROM sales_dates
ORDER BY id ASC;
""")
rows = cursor.fetchall()
for row in rows:
    print(row)

print('課題2の具体例')
cursor.execute("""
SELECT
    id,
    name,
    quantity,
    SUM(quantity) OVER(
        PARTITION BY name
    ) AS product_quantity,
    ROUND(
        AVG(quantity) OVER(
            PARTITION BY name
        ),
        2
    ) AS avg_quantity,
    COUNT(*) OVER(
        PARTITION BY name
    ) AS record_count
FROM sales_dates
ORDER BY id ASC;
""")
rows = cursor.fetchall()
for row in rows:
    print(row)

print('課題2-1')
cursor.execute("""
SELECT 
    id,
    name,
    price * quantity AS sales,
    ROUND(
        AVG(price * quantity) OVER(
            PARTITION BY name
        ),
        2
    ) AS avg_product_sales,
    COUNT(*) OVER(
        PARTITION BY name
    ) AS product_record_count
FROM sales_dates
ORDER BY id ASC;
""")
rows = cursor.fetchall()
for row in rows:
    print(row)

print('課題2-2')
cursor.execute("""
SELECT
    id,
    sale_date,
    name,
    price * quantity AS sales,
    SUM(price * quantity) OVER(
        PARTITION BY sale_date
    ) AS daily_sales,
    ROUND(
        AVG(price * quantity) OVER(
            PARTITION BY sale_date
        ),
        2
    ) AS avg_daily_sales,
    COUNT(*) OVER(
        PARTITION BY sale_date
    ) AS daily_record_count
FROM sales_dates
ORDER BY id ASC;
""")
rows = cursor.fetchall()
for row in rows:
    print(row)

print('課題2-3')
cursor.execute("""
SELECT
    id,
    name,
    price * quantity AS sales,
    MAX(price * quantity) OVER(
        PARTITION BY name
    ) AS max_product_sales,
    MIN(price * quantity) OVER(
        PARTITION BY name
    ) AS min_product_sales
FROM sales_dates
ORDER BY id ASC;
""")
rows = cursor.fetchall()
for row in rows:
    print(row)

print('課題2-4')
cursor.execute("""
SELECT
    id,
    strftime('%Y-%m', sale_date) AS sale_month,
    name,
    price * quantity AS sales,
    SUM(price * quantity) OVER(
        PARTITION BY strftime('%Y-%m', sale_date)
    ) AS monthly_sales,
    ROUND(
        AVG(price * quantity) OVER(
            PARTITION BY strftime('%Y-%m', sale_date)
        ),
        2
    ) AS avg_monthly_sales,
    COUNT(*) OVER(
        PARTITION BY strftime('%Y-%m', sale_date)
    ) AS monthly_record_count
FROM sales_dates
ORDER BY id ASC;
""")
rows = cursor.fetchall()
for row in rows:
    print(row)

print('課題3の具体例')
cursor.execute("""
SELECT
    id,
    name,
    price * quantity AS sales,
    RANK() OVER(
        ORDER BY price * quantity DESC
    ) AS overall_rank,
    RANK() OVER(
        PARTITION BY name
        ORDER BY price * quantity DESC
    ) AS product_rank
FROM  sales_dates
ORDER BY id ASC;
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
    RANK() OVER(
        PARTITION BY name
        ORDER BY quantity DESC
    ) AS product_quantity_rank
FROM sales_dates
ORDER BY id ASC;
""")
rows = cursor.fetchall()
for row in rows:
    print(row)

print('課題3-2')
cursor.execute("""
SELECT
    id,
    strftime('%Y-%m', sale_date) AS sale_month,
    name,
    price * quantity AS sales,
    RANK() OVER(
        PARTITION BY strftime('%Y-%m', sale_date)
        ORDER BY price * quantity DESC
    ) AS monthly_sales_rank
FROM sales_dates
ORDER BY id ASC;
""")
rows = cursor.fetchall()
for row in rows:
    print(row)

print('課題3-3')
cursor.execute("""
SELECT
    id,
    strftime('%Y-%m', sale_date) AS sale_month,
    name,
    price,
    ROW_NUMBER() OVER(
        PARTITION BY strftime('%Y-%m', sale_date)
        ORDER BY price DESC, id ASC
    ) AS row_num,
    RANK() OVER(
        PARTITION BY strftime('%Y-%m', sale_date)
        ORDER BY price DESC
    ) AS price_rank,
    DENSE_RANK() OVER(
        PARTITION BY strftime('%Y-%m', sale_date)
        ORDER BY price DESC
    ) AS dense_price_rank
FROM sales_dates
ORDER BY id ASC;
""")
rows = cursor.fetchall()
for row in rows:
    print(row)

print('課題3-4')
cursor.execute("""
SELECT
    id,
    strftime('%Y-%m', sale_date) AS sale_month,
    name,
    price * quantity AS sales,
    SUM(price * quantity) OVER(
        PARTITION BY strftime('%Y-%m', sale_date), name
    ) AS monthly_product_sales,
    RANK() OVER(
        PARTITION BY strftime('%Y-%m', sale_date), name
        ORDER BY price * quantity DESC
    ) AS monthly_product_rank
FROM sales_dates
ORDER BY id ASC;
""")
rows = cursor.fetchall()
for row in rows:
    print(row)

print('課題4の具体例 CTE')
cursor.execute("""
WITH monthly_product_datas AS (
    SELECT
        strftime('%Y-%m', sale_date) AS sale_month,
        name,
        SUM(price * quantity) AS product_sales
    FROM sales_dates
    GROUP BY strftime('%Y-%m', sale_date), name
)
SELECT
    sale_month,
    name,
    product_sales,
    RANK() OVER(
        PARTITION BY sale_month
        ORDER BY product_sales DESC
    ) AS monthly_sales_rank
FROM monthly_product_datas
ORDER BY sale_month ASC, monthly_sales_rank ASC;
""")
rows = cursor.fetchall()
for row in rows:
    print(row)

print('課題4の具体例 CTEなし')
cursor.execute("""
SELECT
    strftime('%Y-%m', sale_date) AS sale_month,
    name,
    SUM(price * quantity) AS product_sales,
    RANK() OVER(
        PARTITION BY strftime('%Y-%m', sale_date)
        ORDER BY SUM(price * quantity) DESC
    ) AS monthly_sales_rank
FROM sales_dates
GROUP BY strftime('%Y-%m', sale_date), name
ORDER BY sale_month ASC, monthly_sales_rank ASC;
""")
rows = cursor.fetchall()
for row in rows:
    print(row)

print('課題4-1')
cursor.execute("""
WITH monthly_product_datas AS (
    SELECT
        strftime('%Y-%m', sale_date) AS sale_month,
        name,
        SUM(quantity) AS product_quantity,
        SUM(price * quantity) AS product_sales
    FROM sales_dates
    GROUP BY strftime('%Y-%m', sale_date), name
)
SELECT
    sale_month,
    name,
    product_quantity,
    product_sales,
    RANK() OVER(
        PARTITION BY sale_month
        ORDER BY product_quantity DESC
    ) AS quantity_rank
FROM monthly_product_datas
ORDER BY sale_month ASC, quantity_rank ASC;
""")
rows = cursor.fetchall()
for row in rows:
    print(row)

print('課題4-2')
cursor.execute("""
SELECT
    strftime('%Y-%m', sale_date) AS sale_month,
    name,
    SUM(quantity) AS product_quantity,
    SUM(price * quantity) AS product_sales,
    RANK() OVER(
        PARTITION BY strftime('%Y-%m', sale_date)
        ORDER BY SUM(quantity) DESC
    ) AS quantity_rank
FROM sales_dates
GROUP BY strftime('%Y-%m', sale_date), name
ORDER BY sale_month ASC, quantity_rank ASC;
""")
rows = cursor.fetchall()
for row in rows:
    print(row)

print('課題4-3')
cursor.execute("""
WITH monthly_product_datas AS (
    SELECT
        strftime('%Y-%m', sale_date) AS sale_month,
        name,
        SUM(price * quantity) AS product_sales
    FROM sales_dates
    GROUP BY strftime('%Y-%m', sale_date), name
)
SELECT
    sale_month,
    name,
    product_sales,
    SUM(product_sales) OVER(
        PARTITION BY sale_month
    ) AS monthly_sales,
    ROUND(
        AVG(product_sales) OVER(
            PARTITION BY sale_month
        ),
        2
    ) AS avg_product_sales,
    COUNT(*) OVER(
        PARTITION BY sale_month
    ) AS monthly_product_count,
    RANK() OVER(
        PARTITION BY sale_month
        ORDER BY product_sales DESC
    ) AS sales_rank
FROM monthly_product_datas
ORDER BY sale_month ASC, sales_rank ASC;
""")
rows = cursor.fetchall()
for row in rows:
    print(row)

print('課題4-4')
cursor.execute("""
WITH product_monthly_datas AS (
    SELECT
        strftime('%Y-%m', sale_date) AS sale_month,
        name,
        SUM(price * quantity) AS monthly_product_sales
    FROM sales_dates
    GROUP BY name, strftime('%Y-%m', sale_date)
)
SELECT
    sale_month,
    name,
    monthly_product_sales,
    SUM(monthly_product_sales) OVER(
        PARTITION BY name
    ) AS total_product_sales,
    ROUND(
        AVG(monthly_product_sales) OVER(
            PARTITION BY name
        ),
        2
    ) AS avg_monthly_product_sales,
    COUNT(*) OVER(
        PARTITION BY name
    ) AS month_count,
    RANK() OVER(
        PARTITION BY name
        ORDER BY monthly_product_sales DESC
    ) AS product_month_rank
FROM product_monthly_datas
ORDER BY name ASC, product_month_rank ASC;
""")
rows = cursor.fetchall()
for row in rows:
    print(row)

print('課題5の具体例')
cursor.execute("""
SELECT
    id,
    name,
    quantity,
    SUM(quantity) OVER(
        PARTITION BY name
    ) AS product_quantity,
    ROUND(
        quantity * 100.0
        / SUM(quantity) OVER(
            PARTITION BY name
        ),
        2
    ) AS product_quantity_ratio
FROM sales_dates
ORDER BY id ASC;
""")
rows = cursor.fetchall()
for row in rows:
    print(row)

print('課題5-1')
cursor.execute("""
SELECT
    id,
    name,
    price * quantity AS sales,
    SUM(price * quantity) OVER() AS total_sales,
    SUM(price * quantity) OVER(
        PARTITION BY name
    ) AS product_sales,
    ROUND(
        price * quantity * 100.0
        / SUM(price * quantity) OVER(),
        2
    ) AS overall_ratio,
    ROUND(
        price * quantity * 100.0
        / SUM(price * quantity) OVER(
            PARTITION BY name
        ),
        2
    ) AS product_ratio
FROM sales_dates
ORDER BY id ASC;
""")
rows = cursor.fetchall()
for row in rows:
    print(row)

print('課題5-2')
cursor.execute("""
WITH avg_datas AS (
    SELECT
        id,
        name,
        price * quantity AS sales,
        AVG(price * quantity) OVER(
            PARTITION BY name
        ) AS avg_product_sales
    FROM sales_dates
)
SELECT
    id,
    name,
    sales,
    ROUND(avg_product_sales, 2) AS avg_product_sales,
    ROUND(sales - avg_product_sales, 2) AS sales_difference,
    CASE
        WHEN sales >= avg_product_sales
            THEN '平均以上'
        ELSE '平均未満'
    END AS sales_status
FROM avg_datas
ORDER BY id ASC;
""")
rows = cursor.fetchall()
for row in rows:
    print(row)

print('課題5-3')
cursor.execute("""
WITH monthly_product_datas AS (
    SELECT
        strftime('%Y-%m', sale_date) AS sale_month,
        name,
        SUM(price * quantity) AS product_sales
    FROM sales_dates
    GROUP BY strftime('%Y-%m', sale_date), name
)
SELECT
    sale_month,
    name,
    product_sales,
    SUM(product_sales) OVER(
        PARTITION BY sale_month
    ) AS monthly_sales,
    ROUND(
        product_sales * 100.0
        / SUM(product_sales) OVER(
            PARTITION BY sale_month
        ),
        2
    ) AS monthly_ratio,
    RANK() OVER(
        PARTITION BY sale_month
        ORDER BY product_sales DESC
    ) AS sales_rank
FROM monthly_product_datas
ORDER BY sale_month ASC, sales_rank ASC;
""")
rows = cursor.fetchall()
for row in rows:
    print(row)

print('課題5-4')
cursor.execute("""
WITH monthly_product_datas AS (
    SELECT
        strftime('%Y-%m', sale_date) AS sale_month,
        name,
        SUM(price * quantity) AS product_sales
    FROM sales_dates
    GROUP BY strftime('%Y-%m', sale_date), name
),
monthly_product_avg_datas AS(
    SELECT
        sale_month,
        name,
        product_sales,
        SUM(product_sales) OVER(
            PARTITION BY sale_month
        ) AS monthly_sales,
        SUM(product_sales) OVER(
            PARTITION BY name
        ) AS total_product_sales,
        ROUND(
            product_sales * 100.0
            / SUM(product_sales) OVER(
                PARTITION BY sale_month
            ),
            2
        ) AS monthly_ratio,
        ROUND(
            product_sales * 100.0
            / SUM(product_sales) OVER(
                PARTITION BY name
            ),
            2
        ) AS product_ratio,
        AVG(product_sales) OVER(
            PARTITION BY sale_month
            ) AS avg_product_sales
    FROM monthly_product_datas
)
SELECT
    sale_month,
    name,
    product_sales,
    monthly_sales,
    total_product_sales,
    monthly_ratio,
    product_ratio,
    ROUND(avg_product_sales, 2) AS avg_product_sales,
    ROUND(product_sales - avg_product_sales, 2) AS sales_difference,
    CASE
        WHEN product_sales >= avg_product_sales 
            THEN '平均以上'
        ELSE '平均未満'
    END AS sales_status,
    RANK() OVER(
        PARTITION BY sale_month
        ORDER BY product_sales DESC
    ) AS monthly_rank
FROM monthly_product_avg_datas
ORDER BY sale_month ASC, monthly_rank ASC;
""")
rows = cursor.fetchall()
for row in rows:
    print(row)

print('課題6の具体例')
cursor.execute("""
WITH ranked_datas AS (
    SELECT
        id,
        name,
        price * quantity AS sales,
        ROW_NUMBER() OVER(
            PARTITION BY name
            ORDER BY price * quantity DESC, id ASC
        ) AS product_rank
    FROM sales_dates
)
SELECT
    id,
    name,
    sales,
    product_rank
FROM ranked_datas
WHERE product_rank <= 2
ORDER BY name ASC, product_rank ASC;
""")
rows = cursor.fetchall()
for row in rows:
    print(row)

print('課題6-1')
cursor.execute("""
WITH ranked_datas AS (
    SELECT
        id,
        sale_date,
        name,
        price * quantity AS sales,
        RANK() OVER(
            PARTITION BY name
            ORDER BY price * quantity DESC
        ) AS product_rank
    FROM sales_dates
)
SELECT
    id,
    sale_date,
    name,
    sales,
    product_rank
FROM ranked_datas
WHERE product_rank = 1
ORDER BY name ASC;
""")
rows = cursor.fetchall()
for row in rows:
    print(row)

print('課題6-2')
cursor.execute("""
WITH ranked_datas AS (
    SELECT
        id,
        strftime('%Y-%m', sale_date) AS sale_month,
        name,
        price * quantity AS sales,
        ROW_NUMBER() OVER(
            PARTITION BY strftime('%Y-%m', sale_date)
            ORDER BY price * quantity DESC, id ASC
        ) AS monthly_rank
    FROM sales_dates
)
SELECT
    id,
    sale_month,
    name,
    sales,
    monthly_rank
FROM ranked_datas
WHERE monthly_rank <= 2
ORDER BY sale_month ASC, monthly_rank ASC;
""")
rows = cursor.fetchall()
for row in rows:
    print(row)

print('課題6-3')
cursor.execute("""
WITH monthly_product_datas AS (
    SELECT
        strftime('%Y-%m', sale_date) AS sale_month,
        name,
        SUM(quantity) AS product_quantity,
        SUM(price * quantity) AS product_sales
    FROM sales_dates
    GROUP BY strftime('%Y-%m', sale_date), name
),
ranked_datas AS (
    SELECT
        sale_month,
        name,
        product_quantity,
        product_sales,
        RANK() OVER(
            PARTITION BY sale_month
            ORDER BY product_sales DESC
        ) AS monthly_rank
    FROM monthly_product_datas
)
SELECT
    sale_month,
    name,
    product_quantity,
    product_sales,
    monthly_rank
FROM ranked_datas
WHERE monthly_rank <= 2
ORDER BY sale_month ASC, monthly_rank ASC;
""")
rows = cursor.fetchall()
for row in rows:
    print(row)

print('課題6-4')
cursor.execute("""
WITH monthly_product_datas AS (
    SELECT
        strftime('%Y-%m', sale_date) AS sale_month,
        name,
        SUM(price * quantity) AS product_sales
    FROM sales_dates
    GROUP BY strftime('%Y-%m', sale_date), name
),
ranked_datas AS (
    SELECT
        sale_month,
        name,
        product_sales,
        SUM(product_sales) OVER(
            PARTITION BY sale_month
        ) AS monthly_sales,
        ROUND(
            product_sales * 100.0
            / SUM(product_sales) OVER(
                PARTITION BY sale_month
            ),
            2
        ) AS monthly_ratio,
        AVG(product_sales) OVER(
            PARTITION BY sale_month
        ) AS avg_product_sales,
        ROUND(
            product_sales
            - AVG(product_sales) OVER(
                PARTITION BY sale_month
            ),
            2
        ) AS sales_difference,
        RANK() OVER(
            PARTITION BY sale_month
            ORDER BY product_sales DESC
        ) AS monthly_rank
    FROM monthly_product_datas
)
SELECT
    sale_month,
    name,
    product_sales,
    monthly_sales,
    monthly_ratio,
    ROUND(avg_product_sales, 2) AS avg_product_sales,
    sales_difference,
    monthly_rank
FROM ranked_datas
WHERE monthly_rank = 1
ORDER BY sale_month ASC;
""")
rows = cursor.fetchall()
for row in rows:
    print(row)

print('課題7-1')
cursor.execute("""
WITH product_datas AS (
    SELECT
        id,
        sale_date,
        name,
        price * quantity AS sales,
        SUM(price * quantity) OVER(
            PARTITION BY name
        ) AS product_sales,
        AVG(price * quantity) OVER(
            PARTITION BY name
        ) AS avg_product_sales
    FROM sales_dates
),
ranked_datas AS (
    SELECT
        id,
        sale_date,
        name,
        sales,
        product_sales,
        avg_product_sales,
        ROUND(
            sales * 100.0
            / product_sales,
            2
        ) AS product_ratio,
        ROUND(
            sales - avg_product_sales, 2
        ) AS sales_difference,
        RANK() OVER(
            PARTITION BY name
            ORDER BY sales DESC
        ) AS product_rank,
        CASE
            WHEN sales >= avg_product_sales 
                THEN '平均以上'
            ELSE '平均未満'
        END AS sales_status
    FROM product_datas
)
SELECT
    id,
    sale_date,
    name,
    sales,
    product_sales,
    ROUND(avg_product_sales, 2) AS avg_product_sales,
    product_ratio,
    sales_difference,
    product_rank,
    sales_status
FROM ranked_datas
ORDER BY name ASC, product_rank ASC;
""")
rows = cursor.fetchall()
for row in rows:
    print(row)

print('課題7-2')
cursor.execute("""
WITH monthly_product_datas AS (
    SELECT
        strftime('%Y-%m', sale_date) AS sale_month,
        name,
        SUM(quantity) AS product_quantity,
        SUM(price * quantity) AS product_sales
    FROM sales_dates
    GROUP BY strftime('%Y-%m', sale_date), name
),
monthly_datas AS (
    SELECT
        sale_month,
        name,
        product_quantity,
        product_sales,
        SUM(product_quantity) OVER(
            PARTITION BY sale_month
        ) AS monthly_quantity,
        SUM(product_sales) OVER(
            PARTITION BY sale_month
        ) AS monthly_sales
    FROM monthly_product_datas
),
ranked_datas AS (
    SELECT
        sale_month,
        name,
        product_quantity,
        product_sales,
        monthly_quantity,
        monthly_sales,
        ROUND(
            product_quantity * 100.0
            / monthly_quantity,
            2
        ) AS quantity_ratio,
        ROUND(
            product_sales * 100.0
            / monthly_sales,
            2
        ) AS sales_ratio,
        SUM(product_sales) OVER(
            PARTITION BY name
        ) AS total_product_sales,
        ROUND(
            product_sales * 100.0
            / SUM(product_sales) OVER(),
            2
        ) AS overall_ratio,
        RANK() OVER(
            PARTITION BY sale_month
            ORDER BY product_quantity DESC
        ) AS quantity_rank,
        RANK() OVER(
            PARTITION BY sale_month
            ORDER BY product_sales DESC
        ) AS sales_rank
    FROM monthly_datas
)
SELECT
    sale_month,
    name,
    product_quantity,
    product_sales,
    monthly_quantity,
    monthly_sales,
    quantity_ratio,
    sales_ratio,
    total_product_sales,
    overall_ratio,
    quantity_rank,
    sales_rank
FROM ranked_datas
ORDER BY sale_month ASC, sales_rank ASC;
""")
rows = cursor.fetchall()
for row in rows:
    print(row)

print('課題7-3')
cursor.execute("""
WITH monthly_product_datas AS (
    SELECT
        strftime('%Y-%m', sale_date) AS sale_month,
        name,
        SUM(quantity) AS product_quantity,
        SUM(price * quantity) AS product_sales,
        SUM(SUM(price * quantity)) OVER(
            PARTITION BY strftime('%Y-%m', sale_date)
        ) AS monthly_sales
    FROM sales_dates
    GROUP BY strftime('%Y-%m', sale_date), name
),
ranked_datas AS (
    SELECT
        sale_month,
        name,
        product_quantity,
        product_sales,
        monthly_sales,
        ROUND(
            product_sales * 100.0
            / monthly_sales,
            2
        ) AS monthly_ratio,
        SUM(product_sales) OVER(
            PARTITION BY name
        ) AS total_product_sales,
        ROUND(
            product_sales * 100.0
            / SUM(product_sales) OVER(PARTITION BY name),
            2
        ) AS product_ratio,
        AVG(product_sales) OVER(
            PARTITION BY sale_month
        ) AS avg_product_sales,
        ROUND(
            product_sales
            - AVG(product_sales) OVER(
                PARTITION BY sale_month
            ),
            2
        ) AS sales_difference,
        RANK() OVER(
            PARTITION BY sale_month
            ORDER BY product_sales DESC
        ) AS monthly_rank,
        CASE 
            WHEN product_sales >= AVG(product_sales) OVER(
                PARTITION BY sale_month
            )
                THEN '平均以上'
            ELSE '平均未満'
        END AS sales_status
    FROM monthly_product_datas
)
SELECT
    sale_month,
    name,
    product_quantity,
    product_sales,
    monthly_sales,
    monthly_ratio,
    total_product_sales,
    product_ratio,
    ROUND(avg_product_sales, 2) AS avg_product_sales,
    sales_difference,
    monthly_rank,
    sales_status
FROM ranked_datas
WHERE monthly_rank <= 2
ORDER BY sale_month ASC, monthly_rank ASC;
""")
rows = cursor.fetchall()
for row in rows:
    print(row)




conn.close()

