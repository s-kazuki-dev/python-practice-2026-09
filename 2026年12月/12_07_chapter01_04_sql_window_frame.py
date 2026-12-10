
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

print('ウィンドウフレームの具体例')
cursor.execute("""
SELECT
    id,
    name,
    price * quantity AS sales,
    SUM(price * quantity) OVER() AS total_sales,
    SUM(price * quantity) OVER(
        ORDER BY id ASC
        ROWS BETWEEN UNBOUNDED PRECEDING
            AND CURRENT ROW
    ) AS cumulative_sales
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
    quantity,
    SUM(quantity) OVER() AS total_quantity,
    SUM(quantity) OVER(
        ORDER BY id ASC
        ROWS BETWEEN UNBOUNDED PRECEDING 
            AND CURRENT ROW
    ) AS cumulative_quantity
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
    price * quantity AS sales,
    SUM(quantity) OVER(
        ORDER BY id ASC
        ROWS BETWEEN UNBOUNDED PRECEDING
            AND CURRENT ROW
    ) AS cumulative_quantity,
    SUM(price * quantity) OVER(
        ORDER BY id ASC
        ROWS BETWEEN UNBOUNDED PRECEDING
            AND CURRENT ROW
    ) AS cumulative_sales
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
    SUM(price * quantity) OVER(
        ORDER BY sale_date ASC, id ASC
        ROWS BETWEEN UNBOUNDED PRECEDING
            AND CURRENT ROW
    ) AS cumulative_sales
FROM sales_dates
ORDER BY sale_date ASC, id ASC;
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
        ORDER BY id ASC
        ROWS BETWEEN UNBOUNDED PRECEDING
            AND CURRENT ROW
    ) AS cumulative_quantity,
    ROUND(
        AVG(quantity) OVER(
            ORDER BY id ASC
            ROWS BETWEEN UNBOUNDED PRECEDING
                AND CURRENT ROW
        ),
        2
    ) AS cumulative_avg_quantity,
    COUNT(*) OVER(
        ORDER BY id ASC
        ROWS BETWEEN UNBOUNDED PRECEDING
            AND CURRENT ROW
    ) AS cumulative_count
FROM sales_dates
ORDER BY id ASC;
""")
rows = cursor.fetchall()
for row in rows:
    print(row)

print('具体例 CTE')
cursor.execute("""
WITH daily_datas AS (
    SELECT
        sale_date,
        SUM(price * quantity) AS daily_sales
    FROM sales_dates
    GROUP BY sale_date
)
SELECT 
    sale_date,
    daily_sales,
    SUM(daily_sales) OVER(
        ORDER BY sale_date ASC
        ROWS BETWEEN UNBOUNDED PRECEDING
            AND CURRENT ROW
    ) AS cumulative_sales
FROM daily_datas
ORDER BY sale_date ASC;
""")
rows = cursor.fetchall()
for row in rows:
    print(row)

print('具体例 CTEなし')
cursor.execute("""
SELECT
    sale_date,
    SUM(price * quantity) AS daily_sales,
    SUM(SUM(price * quantity)) OVER(
        ORDER BY sale_date ASC
        ROWS BETWEEN UNBOUNDED PRECEDING
            AND CURRENT ROW
    ) AS cumulative_sales
FROM sales_dates
GROUP BY sale_date
ORDER BY sale_date ASC;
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
    SUM(price * quantity) OVER(
        ORDER BY id ASC
        ROWS BETWEEN UNBOUNDED PRECEDING
            AND CURRENT ROW
    ) AS cumulative_sales,
    ROUND(
        AVG(price * quantity) OVER(
            ORDER BY id ASC
            ROWS BETWEEN UNBOUNDED PRECEDING
                AND CURRENT ROW
        ),
        2
    ) AS cumulative_avg_sales,
    COUNT(*) OVER(
        ORDER BY id ASC
        ROWS BETWEEN UNBOUNDED PRECEDING
            AND CURRENT ROW
    ) AS cumulative_count
FROM sales_dates
ORDER BY id ASC;
""")
rows = cursor.fetchall()
for row in rows:
    print(row)

print('課題2-2')
cursor.execute("""
WITH daily_datas AS (
    SELECT
        sale_date,
        SUM(quantity) AS daily_quantity,
        SUM(price * quantity) AS daily_sales
    FROM sales_dates
    GROUP BY sale_date
)
SELECT
    sale_date,
    daily_quantity,
    daily_sales,
    SUM(daily_quantity) OVER(
        ORDER BY sale_date ASC
        ROWS BETWEEN UNBOUNDED PRECEDING
            AND CURRENT ROW
    ) AS cumulative_quantity,
    SUM(daily_sales) OVER(
        ORDER BY sale_date ASC
        ROWS BETWEEN UNBOUNDED PRECEDING
            AND CURRENT ROW
    ) AS cumulative_sales,
    ROUND(
        AVG(daily_sales) OVER(
            ORDER BY sale_date ASC
            ROWS BETWEEN UNBOUNDED PRECEDING
                AND CURRENT ROW
        ),
        2
    ) AS cumulative_avg_sales,
    COUNT(*) OVER(
        ORDER BY sale_date ASC
        ROWS BETWEEN UNBOUNDED PRECEDING
            AND CURRENT ROW
    ) AS cumulative_day_count
FROM daily_datas
ORDER BY sale_date ASC;
""")
rows = cursor.fetchall()
for row in rows:
    print(row)

print('課題2-3')
cursor.execute("""
SELECT
    sale_date,
    SUM(quantity) AS daily_quantity,
    SUM(price * quantity) AS daily_sales,
    SUM(SUM(quantity)) OVER(
        ORDER BY sale_date ASC
        ROWS BETWEEN UNBOUNDED PRECEDING
            AND CURRENT ROW
    ) AS cumulative_quantity,
    SUM(SUM(price * quantity)) OVER(
        ORDER BY sale_date ASC
        ROWS BETWEEN UNBOUNDED PRECEDING
            AND CURRENT ROW
    ) AS cumulative_sales,
    ROUND(
        AVG(SUM(price * quantity)) OVER(
            ORDER BY sale_date ASC
            ROWS BETWEEN UNBOUNDED PRECEDING
                AND CURRENT ROW
        ),
        2
    ) AS cumulative_avg_sales,
    COUNT(*) OVER(
        ORDER BY sale_date ASC
        ROWS BETWEEN UNBOUNDED PRECEDING
            AND CURRENT ROW
    ) AS cumulative_day_count
FROM sales_dates
GROUP BY sale_date
ORDER BY sale_date ASC;
""")
rows = cursor.fetchall()
for row in rows:
    print(row)

print('課題2-4')
cursor.execute("""
WITH daily_datas AS (
    SELECT
        sale_date,
        SUM(quantity) AS daily_quantity,
        SUM(price * quantity) AS daily_sales
    FROM sales_dates
    GROUP BY sale_date
),
cumulative_daily_datas AS (
    SELECT
        sale_date,
        daily_quantity,
        daily_sales,
        SUM(daily_sales) OVER() AS total_sales,
        SUM(daily_quantity) OVER(
            ORDER BY sale_date ASC
            ROWS BETWEEN UNBOUNDED PRECEDING
                AND CURRENT ROW
        ) AS cumulative_quantity,
        SUM(daily_sales) OVER(
            ORDER BY sale_date ASC
            ROWS BETWEEN UNBOUNDED PRECEDING
                AND CURRENT ROW
        ) AS cumulative_sales
    FROM daily_datas
)
SELECT
    sale_date,
    daily_quantity,
    daily_sales,
    total_sales,
    cumulative_quantity,
    cumulative_sales,
    ROUND(
        cumulative_sales * 100.0
        / total_sales,
        2
    ) AS cumulative_ratio,
    ROUND(
        cumulative_sales * 1.0
        / cumulative_quantity,
        2
    ) AS cumulative_avg_price
FROM cumulative_daily_datas
ORDER BY sale_date ASC;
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
    SUM(price * quantity) OVER(
        ORDER BY id ASC
        ROWS BETWEEN 1 PRECEDING
            AND CURRENT ROW
    ) AS previous_current_sales,
    COUNT(*) OVER(
        ORDER BY id ASC
        ROWS BETWEEN 1 PRECEDING
            AND CURRENT ROW
    ) AS frame_count
FROM sales_dates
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
    price * quantity AS sales,
    SUM(quantity) OVER(
        ORDER BY id ASC
        ROWS BETWEEN 2 PRECEDING
            AND CURRENT ROW
    ) AS recent_quantity,
    SUM(price * quantity) OVER(
        ORDER BY id ASC
        ROWS BETWEEN 2 PRECEDING
            AND CURRENT ROW
    ) AS recent_sales,
    COUNT(*) OVER(
        ORDER BY id ASC
        ROWS BETWEEN 2 PRECEDING
            AND CURRENT ROW
    ) AS frame_count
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
    name,
    price * quantity AS sales,
    SUM(price * quantity) OVER(
        ORDER BY id ASC
        ROWS BETWEEN 1 PRECEDING
            AND 1 FOLLOWING
    ) AS surrounding_sales,
    COUNT(*) OVER(
        ORDER BY id ASC
        ROWS BETWEEN 1 PRECEDING
            AND 1 FOLLOWING
    ) AS frame_count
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
    name,
    price * quantity AS sales,
    SUM(price * quantity) OVER() AS total_sales,
    SUM(price * quantity) OVER(
        ORDER BY id ASC
        ROWS BETWEEN UNBOUNDED PRECEDING
            AND CURRENT ROW
    ) AS cumulative_sales,
    SUM(price * quantity) OVER(
        ORDER BY id ASC
        ROWS BETWEEN CURRENT ROW
            AND UNBOUNDED FOLLOWING
    ) AS remaining_sales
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
    name,
    price * quantity AS sales,
    SUM(price * quantity) OVER(
        ORDER BY id ASC
        ROWS BETWEEN UNBOUNDED PRECEDING
            AND 1 PRECEDING
    ) AS previous_sales,
    COUNT(*) OVER(
        ORDER BY id ASC
        ROWS BETWEEN UNBOUNDED PRECEDING
            AND 1 PRECEDING
    ) AS previous_count,
    SUM(price * quantity) OVER(
        ORDER BY id ASC
        ROWS BETWEEN UNBOUNDED PRECEDING
            AND CURRENT ROW
    ) AS cumulative_sales
FROM sales_dates
ORDER BY id ASC;
""")
rows = cursor.fetchall()
for row in rows:
    print(row)

print('課題4の具体例')
cursor.execute("""
SELECT
    id,
    name,
    price * quantity AS sales,
    ROUND(
        AVG(price * quantity) OVER(
            ORDER BY id ASC
            ROWS BETWEEN UNBOUNDED PRECEDING
                AND CURRENT ROW
        ),
        2
    ) AS cumulative_avg_sales,
    ROUND(
        AVG(price * quantity) OVER(
            ORDER BY id ASC
            ROWS BETWEEN 2 PRECEDING
                AND CURRENT ROW
        ),
        2
    ) AS moving_avg_sales
FROM sales_dates
ORDER BY id ASC;
""")
rows = cursor.fetchall()
for row in rows:
    print(row)

print('課題4-1')
cursor.execute("""
WITH daily_datas AS (
    SELECT
        sale_date,
        SUM(price * quantity) AS daily_sales
    FROM sales_dates
    GROUP BY sale_date
)
SELECT
    sale_date,
    daily_sales,
    SUM(daily_sales) OVER(
        ORDER BY sale_date ASC
        ROWS BETWEEN 1 PRECEDING
            AND CURRENT ROW
    ) AS moving_sum_sales,
    ROUND(
        AVG(daily_sales) OVER(
            ORDER BY sale_date ASC
            ROWS BETWEEN 1 PRECEDING
                AND CURRENT ROW
        ),
        2
    ) AS moving_avg_sales,
    COUNT(*) OVER(
        ORDER BY sale_date ASC
        ROWS BETWEEN 1 PRECEDING
            AND CURRENT ROW
    ) AS frame_count
FROM daily_datas
ORDER BY sale_date ASC;
""")
rows = cursor.fetchall()
for row in rows:
    print(row)

print('課題4-2')
cursor.execute("""
WITH daily_datas AS (
    SELECT
        sale_date,
        SUM(price * quantity) AS daily_sales
    FROM sales_dates
    GROUP BY sale_date
),
moving_datas AS (
    SELECT
        sale_date,
        daily_sales,
        SUM(daily_sales) OVER(
            ORDER BY sale_date
            ROWS BETWEEN 2 PRECEDING
                AND CURRENT ROW
        ) AS moving_sum_sales,
        AVG(daily_sales) OVER(
            ORDER BY sale_date
            ROWS BETWEEN 2 PRECEDING
                AND CURRENT ROW
        ) AS moving_avg_sales,
        COUNT(*) OVER(
            ORDER BY sale_date
            ROWS BETWEEN 2 PRECEDING
                AND CURRENT ROW
        ) AS frame_count
    FROM daily_datas
)
SELECT
    sale_date,
    daily_sales,
    moving_sum_sales,
    ROUND(moving_avg_sales, 2) AS moving_avg_sales,
    frame_count,
    CASE
        WHEN frame_count = 3
            THEN ROUND(moving_avg_sales, 2)
        ELSE NULL
    END AS complete_moving_avg
FROM moving_datas
ORDER BY sale_date ASC;
""")
rows = cursor.fetchall()
for row in rows:
    print(row)

print('課題4-3')
cursor.execute("""
WITH daily_datas AS (
    SELECT
        sale_date,
        SUM(quantity) AS daily_quantity,
        SUM(price * quantity) AS daily_sales,
        SUM(price * quantity) * 1.0 
        / SUM(quantity) AS daily_avg_price
    FROM sales_dates
    GROUP BY sale_date
),
moving_datas AS (
    SELECT
        sale_date,
        daily_quantity,
        daily_sales,
        daily_avg_price,
        SUM(daily_quantity) OVER(
            ORDER BY sale_date ASC
            ROWS BETWEEN 1 PRECEDING
                AND CURRENT ROW
        ) AS moving_quantity,
        SUM(daily_sales) OVER(
            ORDER BY sale_date ASC
            ROWS BETWEEN 1 PRECEDING
                AND CURRENT ROW
        ) AS moving_sales,
        AVG(daily_avg_price) OVER(
            ORDER BY sale_date ASC
            ROWS BETWEEN 1 PRECEDING
                AND CURRENT ROW
        ) AS moving_avg_price
    FROM daily_datas
)
SELECT
    sale_date,
    daily_quantity,
    daily_sales,
    ROUND(daily_avg_price, 2) AS daily_avg_price,
    moving_quantity,
    moving_sales,
    ROUND(moving_avg_price, 2) AS moving_avg_price,
    ROUND(
        moving_sales * 1.0
        / moving_quantity,
        2
    ) AS weighted_moving_avg_price
FROM moving_datas
ORDER BY sale_date ASC;
""")
rows = cursor.fetchall()
for row in rows:
    print(row)

print('課題4-4')
cursor.execute("""
WITH daily_datas AS (
    SELECT
        sale_date,
        SUM(price * quantity) AS daily_sales
    FROM sales_dates
    GROUP BY sale_date
),
analysis_datas AS (
    SELECT
        sale_date,
        daily_sales,
        AVG(daily_sales) OVER(
            ORDER BY sale_date ASC
            ROWS BETWEEN 2 PRECEDING
                AND 1 PRECEDING
        ) AS previous_avg_sales,
        COUNT(*) OVER(
            ORDER BY sale_date ASC
            ROWS BETWEEN 2 PRECEDING
                AND 1 PRECEDING
        ) AS previous_count
    FROM daily_datas
)
SELECT
    sale_date,
    daily_sales,
    ROUND(previous_avg_sales, 2) AS previous_avg_sales,
    previous_count,
    ROUND(daily_sales - previous_avg_sales, 2) AS sales_difference,
    CASE
        WHEN previous_count = 0
            THEN '比較不可'
        WHEN daily_sales >= previous_avg_sales
            THEN '平均以上'
        ELSE '平均未満'
    END AS sales_status
FROM analysis_datas
ORDER BY sale_date ASC;
""")
rows = cursor.fetchall()
for row in rows:
    print(row)

print('課題5の具体例')
cursor.execute("""
SELECT
    id,
    name,
    price * quantity AS sales,
    SUM(price * quantity) OVER(
        PARTITION BY name
    ) AS product_sales,
    SUM(price * quantity) OVER(
        PARTITION BY name
        ORDER BY id ASC
        ROWS BETWEEN UNBOUNDED PRECEDING
            AND CURRENT ROW
    ) AS cumulative_product_sales,
    ROUND(
        AVG(price * quantity) OVER(
            PARTITION BY name
            ORDER BY id ASC
            ROWS BETWEEN 1 PRECEDING
                AND CURRENT ROW
        ),
        2
    ) AS moving_avg_product_sales
FROM sales_dates
ORDER BY name ASC, id ASC;
""")
rows = cursor.fetchall()
for row in rows:
    print(row)

print('課題5-1')
cursor.execute("""
WITH product_datas AS (
    SELECT
        id,
        name,
        quantity,
        price * quantity AS sales,
        SUM(price * quantity) OVER(
            PARTITION BY name
        ) AS total_product_sales,
        SUM(quantity) OVER(
            PARTITION BY name
            ORDER BY id ASC
            ROWS BETWEEN UNBOUNDED PRECEDING
                AND CURRENT ROW
        ) AS cumulative_quantity,
        SUM(price * quantity) OVER(
            PARTITION BY name
            ORDER BY id ASC
            ROWS BETWEEN UNBOUNDED PRECEDING
                AND CURRENT ROW
        ) AS cumulative_sales
    FROM sales_dates
)
SELECT
    id,
    name,
    quantity,
    sales,
    total_product_sales,
    cumulative_quantity,
    cumulative_sales,
    ROUND(
        cumulative_sales * 100.0
        / total_product_sales,
        2
    ) AS cumulative_ratio
FROM product_datas
ORDER BY name ASC, id ASC;
""")
rows = cursor.fetchall()
for row in rows:
    print(row)

print('課題5-2')
cursor.execute("""
WITH daily_datas AS (
    SELECT
        sale_date,
        strftime('%Y-%m', sale_date) AS sale_month,
        SUM(price * quantity) AS daily_sales
    FROM sales_dates
    GROUP BY sale_date
)
SELECT
    sale_date,
    sale_month,
    daily_sales,
    SUM(daily_sales) OVER(
        PARTITION BY sale_month
    ) AS monthly_sales,
    SUM(daily_sales) OVER(
        PARTITION BY sale_month
        ORDER BY sale_date ASC
        ROWS BETWEEN UNBOUNDED PRECEDING
            AND CURRENT ROW
    ) AS cumulative_monthly_sales,
    ROUND(
        AVG(daily_sales) OVER(
            PARTITION BY sale_month
            ORDER BY sale_date ASC
            ROWS BETWEEN 1 PRECEDING
                AND CURRENT ROW
        ),
        2
    ) AS moving_avg_sales,
    COUNT(*) OVER(
        PARTITION BY sale_month
        ORDER BY sale_date ASC
        ROWS BETWEEN 1 PRECEDING
            AND CURRENT ROW
    ) AS frame_count
FROM daily_datas
ORDER BY sale_date ASC;
""")
rows = cursor.fetchall()
for row in rows:
    print(row)

print('課題5-3')
cursor.execute("""
SELECT
    id,
    sale_date,
    strftime('%Y-%m', sale_date) AS sale_month,
    name,
    price * quantity AS sales,
    SUM(price * quantity) OVER(
        PARTITION BY name
        ORDER BY sale_date ASC, id ASC
        ROWS BETWEEN UNBOUNDED PRECEDING
            AND CURRENT ROW
    ) AS cumulative_product_sales,
    SUM(price * quantity) OVER(
        PARTITION BY strftime('%Y-%m', sale_date), name
        ORDER BY sale_date ASC, id ASC
        ROWS BETWEEN UNBOUNDED PRECEDING
            AND CURRENT ROW
    ) AS cumulative_monthly_product_sales
FROM sales_dates
ORDER BY sale_date ASC, id ASC;
""")
rows = cursor.fetchall()
for row in rows:
    print(row)

print('課題5-4')
cursor.execute("""
WITH product_datas AS (
    SELECT
        id,
        sale_date,
        name,
        price * quantity AS sales,
        AVG(price * quantity) OVER(
            PARTITION BY name
            ORDER BY sale_date ASC, id ASC
            ROWS BETWEEN 2 PRECEDING
                AND 1 PRECEDING
        ) AS previous_avg_sales,
        COUNT(*) OVER(
            PARTITION BY name
            ORDER BY sale_date ASC, id ASC
            ROWS BETWEEN 2 PRECEDING
                AND 1 PRECEDING
        ) AS previous_count
    FROM sales_dates
)
SELECT
    id,
    sale_date,
    name,
    sales,
    ROUND(previous_avg_sales, 2) AS previous_avg_sales,
    previous_count,
    ROUND(sales - previous_avg_sales, 2) AS sales_difference,
    CASE
        WHEN previous_count = 0
            THEN '比較不可'
        WHEN sales >= previous_avg_sales
            THEN '平均以上'
        ELSE '平均未満'
    END AS sales_status
FROM product_datas
ORDER BY name ASC, sale_date ASC, id ASC;
""")
rows = cursor.fetchall()
for row in rows:
    print(row)

print('課題6の具体例 ROWSとRANGE')
cursor.execute("""
SELECT
    id,
    name,
    price,
    SUM(quantity) OVER(
        ORDER BY price ASC, id ASC
        ROWS BETWEEN UNBOUNDED PRECEDING
            AND CURRENT ROW
    ) AS rows_quantity,
    SUM(quantity) OVER(
        ORDER BY price ASC
        RANGE BETWEEN UNBOUNDED PRECEDING
            AND CURRENT ROW
    ) AS range_quantity,
    SUM(quantity) OVER(
        ORDER BY price ASC
    ) AS default_quantity
FROM sales_dates
ORDER BY price ASC, id ASC;
""")
rows = cursor.fetchall()
for row in rows:
    print(row)

print('課題6の具体例 日付範囲')
cursor.execute("""
WITH daily_datas AS (
    SELECT 
        sale_date,
        SUM(price * quantity) AS daily_sales
    FROM sales_dates
    GROUP BY sale_date
)
SELECT 
    sale_date,
    daily_sales,
    SUM(daily_sales) OVER(
        ORDER BY julianday(sale_date) ASC
        RANGE BETWEEN 1 PRECEDING
            AND CURRENT ROW
    ) AS recent_sales
FROM daily_datas
ORDER BY sale_date ASC;
""")
rows = cursor.fetchall()
for row in rows:
    print(row)

print('課題6-1')
cursor.execute("""
SELECT
    id,
    sale_date,
    name,
    price * quantity AS sales,
    SUM(price * quantity) OVER(
        ORDER BY sale_date ASC, id ASC
        ROWS BETWEEN UNBOUNDED PRECEDING
            AND CURRENT ROW
    ) AS rows_sales,
    SUM(price * quantity) OVER(
        ORDER BY sale_date ASC
        RANGE BETWEEN UNBOUNDED PRECEDING
            AND CURRENT ROW
    ) AS range_sales,
    SUM(price * quantity) OVER(
        ORDER BY sale_date ASC
    ) AS default_sales
FROM sales_dates
ORDER BY sale_date ASC, id ASC;
""")
rows = cursor.fetchall()
for row in rows:
    print(row)

print('課題6-2')
cursor.execute("""
SELECT
    id,
    name,
    price,
    SUM(quantity) OVER(
        ORDER BY price ASC
        RANGE BETWEEN 100 PRECEDING
            AND CURRENT ROW
    ) AS range_quantity,
    SUM(price * quantity) OVER(
        ORDER BY price ASC
        RANGE BETWEEN 100 PRECEDING
            AND CURRENT ROW
    ) AS range_sales,
    COUNT(*) OVER(
        ORDER BY price ASC
        RANGE BETWEEN 100 PRECEDING
            AND CURRENT ROW
    ) AS range_count
FROM sales_dates
ORDER BY price ASC, id ASC;
""")
rows = cursor.fetchall()
for row in rows:
    print(row)

print('課題6-3')
cursor.execute("""
WITH daily_datas AS (
    SELECT
        sale_date,
        SUM(price * quantity) AS daily_sales
    FROM sales_dates
    GROUP BY sale_date
)
SELECT
    sale_date,
    daily_sales,
    SUM(daily_sales) OVER(
        ORDER BY sale_date ASC
        ROWS BETWEEN 2 PRECEDING
            AND CURRENT ROW
    ) AS rows_sales,
    ROUND(
        AVG(daily_sales) OVER(
            ORDER BY sale_date ASC
            ROWS BETWEEN 2 PRECEDING
                AND CURRENT ROW
        ),
        2
    ) AS rows_avg,
    COUNT(*) OVER(
        ORDER BY sale_date ASC
        ROWS BETWEEN 2 PRECEDING
            AND CURRENT ROW
    ) AS rows_count,
    SUM(daily_sales) OVER(
        ORDER BY julianday(sale_date) ASC
        RANGE BETWEEN 2 PRECEDING
            AND CURRENT ROW
    ) AS range_sales,
    ROUND(
        AVG(daily_sales) OVER(
            ORDER BY julianday(sale_date) ASC
            RANGE BETWEEN 2 PRECEDING
                AND CURRENT ROW
        ),
        2
    ) AS range_avg,
    COUNT(*) OVER(
        ORDER BY julianday(sale_date) ASC
        RANGE BETWEEN 2 PRECEDING
            AND CURRENT ROW
    ) AS range_count
FROM daily_datas
ORDER BY sale_date ASC;
""")
rows = cursor.fetchall()
for row in rows:
    print(row)

print('課題6-4')
cursor.execute("""
WITH daily_datas AS (
    SELECT 
        sale_date,
        strftime('%Y-%m', sale_date) AS sale_month,
        SUM(price * quantity) AS daily_sales
    FROM sales_dates
    GROUP BY sale_date
)
SELECT 
    sale_date,
    sale_month,
    daily_sales,
    SUM(daily_sales) OVER(
        PARTITION BY sale_month
    ) AS monthly_sales,
    SUM(daily_sales) OVER(
        PARTITION BY sale_month
        ORDER BY sale_date ASC
    ) AS default_sales,
    SUM(daily_sales) OVER(
        PARTITION BY sale_month
        ORDER BY sale_date ASC
        ROWS BETWEEN UNBOUNDED PRECEDING
            AND CURRENT ROW
    ) AS rows_sales,
    SUM(daily_sales) OVER(
        PARTITION BY sale_month
        ORDER BY sale_date ASC
        ROWS BETWEEN UNBOUNDED PRECEDING
            AND UNBOUNDED FOLLOWING
    ) AS full_frame_sales
FROM daily_datas
ORDER BY sale_date ASC;
""")
rows = cursor.fetchall()
for row in rows:
    print(row)

print('課題7-1')
cursor.execute("""
WITH daily_datas AS (
    SELECT
        sale_date,
        strftime('%Y-%m', sale_date) AS sale_month,
        SUM(quantity) AS daily_quantity,
        SUM(price * quantity) AS daily_sales
    FROM sales_dates
    GROUP BY sale_date
),
cumulative_datas AS (
    SELECT
        sale_date,
        sale_month,
        daily_quantity,
        daily_sales,
        SUM(daily_sales) OVER(
            PARTITION BY sale_month
        ) AS monthly_sales,
        SUM(daily_sales) OVER(
            ORDER BY sale_date ASC
        ) AS cumulative_sales,
        SUM(daily_sales) OVER(
            PARTITION BY sale_month
            ORDER BY sale_date ASC
        ) AS cumulative_monthly_sales
    FROM daily_datas
)
SELECT
    sale_date,
    sale_month,
    daily_quantity,
    daily_sales,
    monthly_sales,
    cumulative_sales,
    cumulative_monthly_sales,
    ROUND(
        cumulative_monthly_sales * 100.0
        / monthly_sales,
        2
    ) AS cumulative_monthly_ratio,
    ROUND(
        AVG(daily_sales) OVER(
            ORDER BY julianday(sale_date) ASC
            RANGE BETWEEN 2 PRECEDING
                AND CURRENT ROW
        ),
        2
    ) AS moving_avg_sales,
    ROUND(
        SUM(daily_sales) OVER(
            ORDER BY julianday(sale_date) ASC
            RANGE BETWEEN 2 PRECEDING
                AND CURRENT ROW
        ) * 1.0
        / SUM(daily_quantity) OVER(
            ORDER BY julianday(sale_date) ASC
            RANGE BETWEEN 2 PRECEDING
                AND CURRENT ROW
        ),
        2
    ) AS moving_avg_price
FROM cumulative_datas
ORDER BY sale_date ASC;
""")
rows = cursor.fetchall()
for row in rows:
    print(row)

print('課題7-2')
cursor.execute("""
WITH daily_product_datas AS (
    SELECT
        sale_date,
        name,
        SUM(price * quantity) AS daily_product_sales
    FROM sales_dates
    GROUP BY sale_date, name
),
analysis_datas AS (
    SELECT
        sale_date,
        name,
        daily_product_sales,
        SUM(daily_product_sales) OVER(
            PARTITION BY name
        ) AS total_product_sales,
        SUM(daily_product_sales) OVER(
            PARTITION BY name
            ORDER BY sale_date ASC
        ) AS cumulative_product_sales,
        AVG(daily_product_sales) OVER(
            PARTITION BY name
            ORDER BY sale_date ASC
            ROWS BETWEEN 2 PRECEDING
                AND 1 PRECEDING
        ) AS previous_record_avg,
        AVG(daily_product_sales) OVER(
            PARTITION BY name
            ORDER BY julianday(sale_date) ASC
            RANGE BETWEEN 7 PRECEDING
                AND 1 PRECEDING
        ) AS previous_7day_avg,
        COUNT(*) OVER(
            PARTITION BY name
            ORDER BY julianday(sale_date) ASC
            RANGE BETWEEN 7 PRECEDING
                AND 1 PRECEDING
        ) AS previous_7day_count
    FROM daily_product_datas
)
SELECT
    sale_date,
    name,
    daily_product_sales,
    total_product_sales,
    cumulative_product_sales,
    ROUND(previous_record_avg, 2) AS previous_record_avg,
    ROUND(previous_7day_avg, 2) AS previous_7day_avg,
    previous_7day_count,
    ROUND(
        daily_product_sales - previous_7day_avg, 2
    ) AS sales_difference,
    CASE
        WHEN previous_7day_count = 0
            THEN '比較不可'
        WHEN daily_product_sales >= previous_7day_avg
            THEN '平均以上'
        ELSE '平均未満'
    END AS sales_status
FROM analysis_datas
ORDER BY name ASC, sale_date ASC;
""")
rows = cursor.fetchall()
for row in rows:
    print(row)

print('課題7-3')
cursor.execute("""
WITH daily_datas AS (
    SELECT
        sale_date,
        strftime('%Y-%m', sale_date) AS sale_month,
        SUM(quantity) AS daily_quantity,
        SUM(price * quantity) AS daily_sales
    FROM sales_dates
    GROUP BY sale_date
),
cumulative_datas AS (
    SELECT
        sale_date,
        sale_month,
        daily_quantity,
        daily_sales,
        SUM(daily_sales) OVER(
            PARTITION BY sale_month
        ) AS monthly_sales,
        ROUND(
            daily_sales * 100.0
            / SUM(daily_sales) OVER(
                PARTITION BY sale_month
            ),
            2
        ) AS daily_sales_ratio,
        SUM(daily_sales) OVER(
            PARTITION BY sale_month
            ORDER BY sale_date ASC
        ) AS cumulative_monthly_sales,
        ROUND(
            SUM(daily_sales) OVER(
                PARTITION BY sale_month
                ORDER BY sale_date ASC
            ) * 100.0
            / SUM(daily_sales) OVER(
                PARTITION BY sale_month
            ),
            2
        ) AS cumulative_monthly_ratio,
        AVG(daily_sales) OVER(
            ORDER BY sale_date ASC
            ROWS BETWEEN 2 PRECEDING
                AND 1 PRECEDING
        ) AS previous_avg_sales
    FROM daily_datas
),
analysis_datas AS (
    SELECT 
        sale_date,
        sale_month,
        daily_quantity,
        daily_sales,
        monthly_sales,
        daily_sales_ratio,
        cumulative_monthly_sales,
        cumulative_monthly_ratio,
        previous_avg_sales,
        ROUND(daily_sales - previous_avg_sales, 2) AS sales_difference,
        RANK() OVER(
            PARTITION BY sale_month
            ORDER BY daily_sales DESC
        ) AS monthly_rank,
        CASE 
            WHEN COUNT(*) OVER(
                ORDER BY sale_date ASC
                ROWS BETWEEN 2 PRECEDING
                    AND 1 PRECEDING
            )
            = 0
                THEN '比較不可'
            WHEN daily_sales >= previous_avg_sales
                THEN '平均以上'
            ELSE '平均未満'
        END AS sales_status
    FROM cumulative_datas
)
SELECT
    sale_date,
    sale_month,
    daily_quantity,
    daily_sales,
    monthly_sales,
    daily_sales_ratio,
    cumulative_monthly_sales,
    cumulative_monthly_ratio,
    ROUND(previous_avg_sales, 2) AS previous_avg_sales,
    sales_difference,
    monthly_rank,
    sales_status
FROM analysis_datas
WHERE monthly_rank <= 2
ORDER BY sale_month ASC, monthly_rank ASC;
""")
rows = cursor.fetchall()
for row in rows:
    print(row)




conn.close()

