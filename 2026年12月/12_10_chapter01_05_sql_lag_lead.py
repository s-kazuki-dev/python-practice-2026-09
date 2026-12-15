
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

print('課題1の具体例 LAG')
cursor.execute("""
SELECT
    id,
    name,
    quantity,
    LAG(quantity) OVER(
        ORDER BY id ASC
    ) AS previous_quantity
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
    LAG(price * quantity) OVER(
        ORDER BY id ASC
    ) AS previous_sales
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
    price * quantity AS sales,
    LAG(sale_date) OVER(
        ORDER BY sale_date ASC, id ASC
    ) AS previous_date,
    LAG(name) OVER(
        ORDER BY sale_date ASC, id ASC
    ) AS previous_name,
    LAG(price * quantity) OVER(
        ORDER BY sale_date ASC, id ASC
    ) AS previous_sales
FROM sales_dates
ORDER BY sale_date ASC, id ASC;
""")
rows = cursor.fetchall()
for row in rows:
    print(row)

print('課題1-3')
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
    LAG(sale_date) OVER(
        ORDER BY sale_date ASC
    ) AS previous_date,
    LAG(daily_quantity) OVER(
        ORDER BY sale_date ASC
    ) AS previous_quantity,
    LAG(daily_sales) OVER(
        ORDER BY sale_date ASC
    ) AS previous_sales
FROM daily_datas
ORDER BY sale_date ASC;
""")
rows = cursor.fetchall()
for row in rows:
    print(row)

print('課題1-4')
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
    LAG(sale_date) OVER(
        ORDER BY sale_date DESC
    ) AS reference_date,
    LAG(daily_sales) OVER(
        ORDER BY sale_date DESC
    ) AS reference_sales
FROM daily_datas
ORDER BY sale_date ASC;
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
    LAG(quantity, 2) OVER(
        ORDER BY id ASC
    ) AS previous_2_quantity,
    LEAD(quantity) OVER(
        ORDER BY id ASC
    ) AS next_quantity,
    LEAD(quantity, 2, 0) OVER(
        ORDER BY id ASC
    ) AS next_2_quantity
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
    sale_date,
    name,
    price * quantity AS sales,
    LEAD(sale_date) OVER(
        ORDER BY sale_date ASC, id ASC
    ) AS next_date,
    LEAD(name) OVER(
        ORDER BY sale_date ASC, id ASC
    ) AS next_name,
    LEAD(price * quantity) OVER(
        ORDER BY sale_date ASC, id ASC
    ) AS next_sales
FROM sales_dates
ORDER BY sale_date ASC, id ASC;
""")
rows = cursor.fetchall()
for row in rows:
    print(row)

print('課題2-2')
cursor.execute("""
SELECT
    id,
    name,
    price * quantity AS sales,
    LAG(price * quantity, 2) OVER(
        ORDER BY id ASC
    ) AS previous_2_sales,
    LAG(price * quantity, 1) OVER(
        ORDER BY id ASC
    ) AS previous_sales,
    LEAD(price * quantity, 1) OVER(
        ORDER BY id ASC
    ) AS next_sales,
    LEAD(price * quantity, 2) OVER(
        ORDER BY id ASC
    ) AS next_2_sales
FROM sales_dates
ORDER BY id ASC;
""")
rows = cursor.fetchall()
for row in rows:
    print(row)

print('課題2-3')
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
    LAG(sale_date, 1, 'なし') OVER(
        ORDER BY sale_date ASC
    ) AS previous_date,
    LAG(daily_sales, 1, 0) OVER(
        ORDER BY sale_date ASC
    ) AS previous_sales,
    LEAD(sale_date, 1, 'なし') OVER(
        ORDER BY sale_date ASC
    ) AS next_date,
    LEAD(daily_sales, 1, 0) OVER(
        ORDER BY sale_date ASC
    ) AS next_sales
FROM daily_datas
ORDER BY sale_date ASC;
""")
rows = cursor.fetchall()
for row in rows:
    print(row)

print('課題2-4')
cursor.execute("""
WITH analysis_datas AS (
    SELECT
        id,
        name,
        CASE
            WHEN id = 3 THEN NULL
            ELSE quantity
        END AS analysis_quantity
    FROM sales_dates
)
SELECT
    id,
    name,
    analysis_quantity,
    LAG(analysis_quantity, 1, -1) OVER(
        ORDER BY id ASC
    ) AS previous_quantity,
    LEAD(analysis_quantity, 1, -1) OVER(
        ORDER BY id ASC
    ) AS next_quantity
FROM analysis_datas
ORDER BY id ASC;
""")
rows = cursor.fetchall()
for row in rows:
    print(row)

print('課題3の具体例')
cursor.execute("""
WITH analysis_datas AS (
    SELECT
        id,
        name,
        quantity,
        LAG(quantity) OVER(
            ORDER BY id ASC
        ) AS previous_quantity
    FROM sales_dates
)
SELECT
    id,
    name,
    quantity,
    previous_quantity,
    quantity - previous_quantity AS quantity_difference,
    ROUND(
        (quantity - previous_quantity) * 100.0
        / NULLIF(previous_quantity, 0),
        2
    ) AS quantity_growth_rate
FROM analysis_datas
ORDER BY id ASC;
""")
rows = cursor.fetchall()
for row in rows:
    print(row)

print('課題3-1')
cursor.execute("""
WITH analysis_datas AS (
    SELECT
        id,
        name,
        price * quantity AS sales,
        LAG(price * quantity) OVER(
            ORDER BY id ASC
        ) AS previous_sales
    FROM sales_dates
)
SELECT
    id,
    name,
    sales,
    previous_sales,
    sales - previous_sales AS sales_difference,
    ROUND(
        sales * 100.0
        / NULLIF(previous_sales, 0),
        2
    ) AS sales_ratio,
    ROUND(
        (sales - previous_sales) * 100.0
        / NULLIF(previous_sales, 0),
        2
    ) AS sales_growth_rate
FROM analysis_datas
ORDER BY id ASC;
""")
rows = cursor.fetchall()
for row in rows:
    print(row)

print('課題3-2')
cursor.execute("""
WITH daily_datas AS (
    SELECT 
        sale_date,
        SUM(quantity) AS daily_quantity,
        SUM(price * quantity) AS daily_sales
    FROM sales_dates
    GROUP BY sale_date
),
previous_datas AS (
    SELECT
        sale_date,
        daily_quantity,
        daily_sales,
        LAG(daily_quantity) OVER(
            ORDER BY sale_date ASC
        ) AS previous_quantity,
        LAG(daily_sales) OVER(
            ORDER BY sale_date ASC
        ) AS previous_sales
    FROM daily_datas
)
SELECT
    sale_date,
    daily_quantity,
    daily_sales,
    previous_quantity,
    previous_sales,
    (daily_quantity - previous_quantity) AS quantity_difference,
    (daily_sales - previous_sales) AS sales_difference,
    ROUND(
        (daily_quantity - previous_quantity) * 100.0
        / NULLIF(previous_quantity, 0),
        2
    ) AS quantity_growth_rate,
    ROUND(
        (daily_sales - previous_sales) * 100.0
        / NULLIF(previous_sales, 0),
        2
    ) AS sales_growth_rate
FROM previous_datas
ORDER BY sale_date ASC;
""")
rows = cursor.fetchall()
for row in rows:
    print(row)

print('課題3-3')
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
        CASE
            WHEN sale_date = '2026-11-02' THEN 0
            ELSE daily_sales
        END AS analysis_sales
    FROM daily_datas
),
previous_datas AS (
    SELECT
        sale_date,
        analysis_sales,
        LAG(analysis_sales) OVER(
            ORDER BY sale_date ASC
        ) AS previous_sales
    FROM analysis_datas
)
SELECT
    sale_date,
    analysis_sales,
    previous_sales,
    (analysis_sales - previous_sales) AS sales_difference,
    ROUND(
        (analysis_sales - previous_sales) * 100.0
        / NULLIF(previous_sales, 0),
        2 
    ) AS sales_growth_rate,
    CASE
        WHEN previous_sales is NULL THEN '比較不可'
        WHEN previous_sales = 0 THEN '基準売上0円'
        WHEN analysis_sales > previous_sales THEN '増加'
        WHEN analysis_sales < previous_sales THEN '減少'
        WHEN analysis_sales = previous_sales THEN '横ばい'
    END AS sales_status
FROM previous_datas
ORDER BY sale_date ASC;
""")
rows = cursor.fetchall()
for row in rows:
    print(row)

print('課題3-4')
cursor.execute("""
WITH daily_datas AS (
    SELECT 
        sale_date,
        SUM(price * quantity) AS daily_sales
    FROM sales_dates
    GROUP BY sale_date
),
previous_datas AS (
    SELECT
        sale_date,
        daily_sales,
        LAG(daily_sales, 1) OVER(
            ORDER BY sale_date ASC
        ) AS previous_sales,
        LAG(daily_sales, 2) OVER(
            ORDER BY sale_date ASC
        ) AS previous_2_sales
    FROM daily_datas
),
analysis_datas AS (
    SELECT
        sale_date,
        daily_sales,
        previous_sales,
        previous_2_sales,
        (daily_sales - previous_sales) AS sales_difference,
        (daily_sales - previous_sales) * 100.0
            / NULLIF(previous_sales, 0) AS sales_growth_rate,
        (daily_sales - previous_2_sales) * 100.0
            / NULLIF(previous_2_sales, 0) AS sales_2_growth_rate
    FROM previous_datas
)
SELECT 
    sale_date,
    daily_sales,
    previous_sales,
    previous_2_sales,
    sales_difference,
    ROUND(sales_growth_rate, 2) AS sales_growth_rate,
    ROUND(sales_2_growth_rate, 2) AS sales_2_growth_rate
FROM analysis_datas 
WHERE sales_difference > 0
ORDER BY sale_date ASC;
""")
rows = cursor.fetchall()
for row in rows:
    print(row)

print('課題4の具体例 日付の操作')
cursor.execute("""
SELECT
    sale_date,
    date(sale_date, '-1 day') AS expected_previous_date,
    date(sale_date, '+1 day') AS expected_next_date,
    date(sale_date, 'start of month') AS month_start
FROM sales_dates
GROUP BY sale_date
ORDER BY sale_date ASC;
""")
rows = cursor.fetchall()
for row in rows:
    print(row)

print('課題4の具体例 前日の判定')
cursor.execute("""
WITH daily_datas AS (
    SELECT
        sale_date,
        SUM(price * quantity) AS daily_sales
    FROM sales_dates
    GROUP BY sale_date
),
previous_datas AS (
    SELECT
        sale_date,
        daily_sales,
        LAG(sale_date) OVER(
            ORDER BY sale_date ASC
        ) AS previous_date,
        LAG(daily_sales) OVER(
            ORDER BY sale_date ASC
        ) AS previous_sales
    FROM daily_datas
)
SELECT
    sale_date,
    daily_sales,
    previous_date,
    date(sale_date, '-1 day') AS expected_previous_date,
    CASE
        WHEN previous_date = date(sale_date, '-1 day')
            THEN previous_sales
        ELSE NULL
    END AS previous_day_sales
FROM previous_datas
ORDER BY sale_date ASC;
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
),
previous_datas AS (
    SELECT
        sale_date,
        daily_sales,
        LAG(sale_date, 1) OVER(
            ORDER BY sale_date ASC
        ) AS previous_date,
        LAG(daily_sales, 1) OVER(
            ORDER BY sale_date ASC
        ) AS previous_sales
    FROM daily_datas
),
elapsed_datas AS (
    SELECT
        sale_date,
        daily_sales,
        previous_date,
        previous_sales,
        julianday(sale_date) - julianday(previous_date) AS elapsed_days
    FROM previous_datas
)
SELECT
    sale_date,
    daily_sales,
    previous_date,
    previous_sales,
    elapsed_days,
    CASE
        WHEN previous_date is NULL THEN '比較不可'
        WHEN elapsed_days = 1 THEN '連続'
        ELSE '記録間隔あり'
    END AS date_status
FROM elapsed_datas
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
previous_datas AS (
    SELECT
        sale_date,
        daily_sales,
        LAG(sale_date) OVER(
            ORDER BY sale_date ASC
        ) AS previous_date,
        LAG(daily_sales) OVER(
            ORDER BY sale_date ASC
        ) AS previous_sales
    FROM daily_datas
),
comparison_datas AS (
    SELECT
        sale_date,
        daily_sales,
        previous_date,
        previous_sales,
        CASE
            WHEN previous_date = date(sale_date, '-1 day')
                THEN previous_sales
            ELSE NULL
        END AS previous_day_sales
    FROM previous_datas
)
SELECT
    sale_date,
    daily_sales,
    previous_date,
    previous_sales,
    previous_day_sales,
    ROUND(
        (daily_sales - previous_sales) * 100.0
        / NULLIF(previous_sales, 0),
        2
    ) AS previous_record_growth_rate,
    ROUND(
        daily_sales * 100.0
        / NULLIF(previous_day_sales, 0),
        2
    ) AS previous_day_ratio,
    ROUND(
        (daily_sales - previous_day_sales) * 100.0
        / NULLIF(previous_day_sales, 0),
        2
    ) AS previous_day_growth_rate
FROM comparison_datas
ORDER BY sale_date ASC;
""")
rows = cursor.fetchall()
for row in rows:
    print(row)

print('課題4-3')
cursor.execute("""
WITH monthly_datas AS (
    SELECT
        date(sale_date, 'start of month') AS month_start,
        SUM(quantity) AS monthly_quantity,
        SUM(price * quantity) AS monthly_sales
    FROM sales_dates
    GROUP BY month_start
),
previous_monthly_datas AS (
    SELECT
        month_start,
        monthly_quantity,
        monthly_sales,
        LAG(month_start) OVER(
            ORDER BY month_start ASC
        ) AS previous_month,
        LAG(monthly_sales) OVER(
            ORDER BY month_start ASC
        ) AS previous_sales
    FROM monthly_datas
),
comparison_datas AS (
    SELECT
        month_start,
        monthly_quantity,
        monthly_sales,
        previous_month,
        previous_sales,
        CASE 
            WHEN previous_month = date(month_start, '-1 month')
                THEN previous_sales
            ELSE NULL
        END AS previous_monthly_sales
    FROM previous_monthly_datas
)
SELECT 
    month_start,
    monthly_quantity,
    monthly_sales,
    previous_month,
    previous_monthly_sales,
    (monthly_sales - previous_monthly_sales) AS sales_difference,
    ROUND(
        monthly_sales * 100.0
        / NULLIF(previous_monthly_sales, 0),
        2
    ) AS monthly_sales_ratio,
    ROUND(
        (monthly_sales - previous_monthly_sales) * 100.0
        / NULLIF(previous_monthly_sales, 0),
        2
    ) AS monthly_growth_rate
FROM comparison_datas 
ORDER BY month_start ASC;
""")
rows = cursor.fetchall()
for row in rows:
    print(row)

print('課題4-4')
cursor.execute("""
WITH monthly_datas AS (
    SELECT
        date(sale_date, 'start of month') AS month_start,
        SUM(price * quantity) AS monthly_sales
    FROM sales_dates
    GROUP BY month_start
),
analysis_datas AS (
    SELECT
        month_start,
        monthly_sales,
        CASE
            WHEN month_start = '2026-12-01'
                THEN date(month_start, '+1 month')
            ELSE month_start
        END AS analysis_month
    FROM monthly_datas
),
previous_datas AS (
    SELECT
        monthly_sales,
        analysis_month,
        LAG(analysis_month) OVER(
            ORDER BY analysis_month
        ) AS previous_record_month,
        LAG(monthly_sales) OVER(
            ORDER BY analysis_month
        ) AS previous_record_sales
    FROM analysis_datas
),
comparison_datas AS (
    SELECT
        analysis_month,
        monthly_sales,
        previous_record_month,
        previous_record_sales,
        date(analysis_month, '-1 month') AS expected_previous_month,
        CASE
            WHEN previous_record_month = date(analysis_month, '-1 month')
                THEN previous_record_sales
            ELSE NULL
        END AS previous_month_sales
    FROM previous_datas
)
SELECT
    analysis_month,
    monthly_sales,
    previous_record_month,
    previous_record_sales,
    expected_previous_month,
    previous_month_sales,
    ROUND(
        (monthly_sales - previous_record_sales) * 100.0
        / NULLIF(previous_record_sales, 0),
        2
    ) AS record_growth_rate,
    ROUND(
        (monthly_sales - previous_month_sales) * 100.0
        / NULLIF(previous_month_sales, 0),
        2
    ) AS monthly_growth_rate,
    CASE 
        WHEN previous_record_month is NULL
            THEN '比較不可'
        WHEN previous_record_month = expected_previous_month
            THEN '比較可能'
        ELSE '前月記録なし'
    END AS comparison_status
FROM comparison_datas 
ORDER BY analysis_month ASC;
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
    LAG(price * quantity) OVER(
        ORDER BY id ASC
    ) AS previous_sales,
    LAG(price * quantity) OVER(
        PARTITION BY name
        ORDER BY id ASC
    ) AS previous_product_sales,
    LEAD(price * quantity) OVER(
        PARTITION BY name
        ORDER BY id ASC
    ) AS next_product_sales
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
    sale_date,
    name,
    price * quantity AS sales,
    LAG(id) OVER(
        PARTITION BY name
        ORDER BY sale_date ASC, id ASC
    ) AS previous_id,
    LAG(price * quantity) OVER(
        PARTITION BY name
        ORDER BY sale_date ASC, id ASC
    ) AS previous_sales,
    LEAD(id) OVER(
        PARTITION BY name
        ORDER BY sale_date ASC, id ASC
    ) AS next_id,
    LEAD(price * quantity) OVER(
        PARTITION BY name
        ORDER BY sale_date ASC, id ASC
    ) AS next_sales
FROM sales_dates
ORDER BY name ASC, sale_date ASC, id ASC
""")
rows = cursor.fetchall()
for row in rows:
    print(row)

print('課題5-2')
cursor.execute("""
WITH monthly_datas AS (
    SELECT
        id,
        sale_date,
        strftime('%Y-%m', sale_date) AS sale_month,
        name,
        price * quantity AS sales
    FROM sales_dates
),
previous_datas AS (
    SELECT
        id,
        sale_date,
        sale_month,
        name,
        sales,
        LAG(sales) OVER(
            PARTITION BY name
            ORDER BY sale_date ASC, id ASC
        ) AS previous_product_sales,
        LAG(sales) OVER(
            PARTITION BY sale_month, name
            ORDER BY sale_date ASC, id ASC
        ) AS previous_monthly_product_sales
    FROM monthly_datas
)
SELECT 
    id,
    sale_date,
    sale_month,
    name,
    sales,
    previous_product_sales,
    previous_monthly_product_sales,
    ROUND(
        (sales - previous_product_sales) * 100.0
        / NULLIF(previous_product_sales, 0),
        2
    ) AS product_growth_rate,
    ROUND(
        (sales - previous_monthly_product_sales) * 100.0
        / NULLIF(previous_monthly_product_sales, 0),
        2
    ) AS monthly_product_growth_rate
FROM previous_datas
ORDER BY sale_date ASC, id ASC
""")
rows = cursor.fetchall()
for row in rows:
    print(row)

print('課題5-3')
cursor.execute("""
WITH product_monthly_datas AS (
    SELECT
        date(sale_date, 'start of month') AS month_start,
        name,
        SUM(quantity) AS monthly_quantity,
        SUM(price * quantity) AS monthly_product_sales
    FROM sales_dates
    GROUP BY month_start, name
),
previous_datas AS (
    SELECT
        month_start,
        name,
        monthly_quantity,
        monthly_product_sales,
        LAG(month_start) OVER(
            PARTITION BY name
            ORDER BY month_start ASC
        ) AS previous_month,
        LAG(monthly_product_sales) OVER(
            PARTITION BY name
            ORDER BY month_start ASC
        ) AS previous_sales
    FROM product_monthly_datas
),
comparison_datas AS (
    SELECT
        month_start,
        name,
        monthly_quantity,
        monthly_product_sales,
        previous_month,
        CASE 
            WHEN previous_month = date(month_start, '-1 month') 
                THEN previous_sales
            ELSE NULL
        END AS previous_month_sales
    FROM previous_datas
)
SELECT
    month_start,
    name,
    monthly_quantity,
    monthly_product_sales,
    previous_month,
    previous_month_sales,
    (monthly_product_sales - previous_month_sales) AS sales_difference,
    ROUND(
        monthly_product_sales * 100.0
        / NULLIF(previous_month_sales, 0),
        2
    ) AS monthly_sales_ratio,
    ROUND(
        (monthly_product_sales - previous_month_sales) * 100.0
        / NULLIF(previous_month_sales, 0),
        2
    ) AS monthly_growth_rate
FROM comparison_datas
ORDER BY name ASC, month_start ASC;
""")
rows = cursor.fetchall()
for row in rows:
    print(row)

print('課題5-4')
cursor.execute("""
WITH monthly_product_datas AS (
    SELECT
        date(sale_date, 'start of month') AS month_start,
        name,
        SUM(price * quantity) AS monthly_product_sales
    FROM sales_dates
    GROUP BY month_start, name
),
monthly_datas AS (
    SELECT
        month_start,
        name,
        monthly_product_sales,
        SUM(monthly_product_sales) OVER(
            PARTITION BY month_start
        ) AS monthly_total_sales,
        ROUND(
            monthly_product_sales * 100.0
            / NULLIF(
                SUM(monthly_product_sales) OVER(
                    PARTITION BY month_start
                ),
                0
            ),
            2
        ) AS sales_share,
        RANK() OVER(
            PARTITION BY month_start
            ORDER BY monthly_product_sales DESC
        ) AS monthly_rank
    FROM monthly_product_datas
),
previous_datas AS (
    SELECT
        month_start,
        name,
        monthly_product_sales,
        monthly_total_sales,
        sales_share,
        monthly_rank,
        CASE
            WHEN LAG(month_start) OVER(
                PARTITION BY name
                ORDER BY month_start ASC
            ) = date(month_start, '-1 month')
                THEN LAG(monthly_product_sales) OVER(
                    PARTITION BY name
                    ORDER BY month_start ASC
                )
            ELSE NULL
        END AS previous_month_sales
    FROM monthly_datas
)
SELECT
    month_start,
    name,
    monthly_product_sales,
    monthly_total_sales,
    sales_share,
    previous_month_sales,
    (monthly_product_sales - previous_month_sales) AS sales_difference,
    ROUND(
        (monthly_product_sales - previous_month_sales) * 100.0
        / NULLIF(previous_month_sales, 0),
        2
    ) AS monthly_growth_rate,
    monthly_rank,
    CASE
        WHEN previous_month_sales is NULL
            THEN '比較不可'
        WHEN monthly_product_sales > previous_month_sales
            THEN '増加'
        WHEN monthly_product_sales < previous_month_sales
            THEN '減少'
        ELSE '横ばい'
    END AS sales_status
FROM previous_datas
WHERE month_start = '2026-12-01'
ORDER BY monthly_rank ASC;
""")
rows = cursor.fetchall()
for row in rows:
    print(row)

print('課題6の具体例')
cursor.execute("""
WITH daily_datas AS (
    SELECT
        sale_date,
        SUM(quantity) AS daily_quantity
    FROM sales_dates
    GROUP BY sale_date
),
cumulative_datas AS (
    SELECT
        sale_date,
        daily_quantity,
        SUM(daily_quantity) OVER(
            ORDER BY sale_date ASC
            ROWS BETWEEN UNBOUNDED PRECEDING
                AND CURRENT ROW
        ) AS cumulative_quantity
    FROM daily_datas
),
previous_datas AS (
    SELECT
        sale_date,
        daily_quantity,
        cumulative_quantity,
        LAG(cumulative_quantity) OVER(
            ORDER BY sale_date ASC
        ) AS previous_cumulative_quantity
    FROM cumulative_datas
)
SELECT
    sale_date,
    daily_quantity,
    cumulative_quantity,
    previous_cumulative_quantity,
    ROUND(
        (cumulative_quantity - previous_cumulative_quantity)
        * 100.0
        / NULLIF(previous_cumulative_quantity, 0),
        2
    ) AS cumulative_growth_rate
FROM previous_datas
ORDER BY sale_date ASC;
""")
rows = cursor.fetchall()
for row in rows:
    print(row)

print('課題6-1')
cursor.execute("""
WITH daily_datas AS (
    SELECT
        sale_date,
        SUM(price * quantity) AS daily_sales,
        SUM(SUM(price* quantity)) OVER(
            ORDER BY sale_date ASC
            ROWS BETWEEN UNBOUNDED PRECEDING
                AND CURRENT ROW
        ) AS cumulative_sales
    FROM sales_dates
    GROUP BY sale_date
),
previous_datas AS (
    SELECT
        sale_date,
        daily_sales,
        cumulative_sales,
        LAG(daily_sales) OVER(
            ORDER BY sale_date ASC
        ) AS previous_sales,
        LAG(cumulative_sales) OVER(
            ORDER BY sale_date ASC
        ) AS previous_cumulative_sales
    FROM daily_datas
)
SELECT
    sale_date,
    daily_sales,
    previous_sales,
    ROUND(
        (daily_sales - previous_sales) * 100.0
        / NULLIF(previous_sales, 0),
        2
    ) AS daily_growth_rate,
    cumulative_sales,
    previous_cumulative_sales,
    ROUND(
        (cumulative_sales - previous_cumulative_sales) * 100.0
        / NULLIF(previous_cumulative_sales, 0),
        2
    ) AS cumulative_growth_rate
FROM previous_datas
ORDER BY sale_date ASC;
""")
rows = cursor.fetchall()
for row in rows:
    print(row)

print('課題6-2')
cursor.execute("""
WITH daily_datas AS (
    SELECT
        sale_date,
        SUM(price * quantity) AS daily_sales
    FROM sales_dates
    GROUP BY sale_date
),
previous_datas AS (
    SELECT
        sale_date,
        daily_sales,
        LAG(daily_sales) OVER(
            ORDER BY sale_date ASC
        ) AS previous_sales,
        AVG(daily_sales) OVER(
            ORDER BY sale_date ASC
            ROWS BETWEEN 2 PRECEDING
                AND 1 PRECEDING
        ) AS previous_2_avg_sales,
        AVG(daily_sales) OVER(
            ORDER BY julianday(sale_date) ASC
            RANGE BETWEEN 7 PRECEDING
                AND 1 PRECEDING
        ) AS previous_7_day_avg_sales
    FROM daily_datas
)
SELECT 
    sale_date,
    daily_sales,
    previous_sales,
    previous_2_avg_sales,
    previous_7_day_avg_sales,
    ROUND(
        (daily_sales - previous_sales) * 100.0
        / NULLIF(previous_sales, 0),
        2
    ) AS record_growth_rate,
    ROUND(
        (daily_sales - previous_2_avg_sales) * 100.0
        / NULLIF(previous_2_avg_sales, 0),
        2
    ) AS avg_2_growth_rate,
    ROUND(
        (daily_sales - previous_7_day_avg_sales) * 100.0
        / NULLIF(previous_7_day_avg_sales, 0),
        2
    ) AS avg_7_growth_rate
FROM previous_datas
ORDER BY sale_date ASC;
""")
rows = cursor.fetchall()
for row in rows:
    print(row)

print('課題6-3')
cursor.execute("""
WITH daily_datas AS (
    SELECT
        sale_date,
        SUM(quantity) AS daily_quantity,
        SUM(price * quantity) AS daily_sales
    FROM sales_dates
    GROUP BY sale_date
),
moving_datas AS (
    SELECT
        sale_date,
        daily_quantity,
        daily_sales,
        SUM(daily_quantity) OVER(
            ORDER BY sale_date ASC
            ROWS BETWEEN 1 PRECEDING
                AND CURRENT ROW
        ) AS moving_quantity,
        SUM(daily_sales) OVER(
            ORDER BY sale_date ASC
            ROWS BETWEEN 1 PRECEDING
                AND CURRENT ROW
        ) AS moving_sales
    FROM daily_datas
),
moving_avg_datas AS (
    SELECT
        sale_date,
        daily_quantity,
        daily_sales,
        moving_quantity,
        moving_sales,
        moving_sales * 1.0 
        / NULLIF(moving_quantity, 0) AS moving_avg_price
    FROM moving_datas
),
previous_datas AS (
    SELECT
        sale_date,
        daily_quantity,
        daily_sales,
        moving_quantity,
        moving_sales,
        moving_avg_price,
        LAG(moving_avg_price) OVER(
            ORDER BY sale_date ASC
        ) AS previous_moving_avg_price
    FROM moving_avg_datas
)
SELECT 
    sale_date,
    daily_quantity,
    daily_sales,
    moving_quantity,
    moving_sales,
    ROUND(moving_avg_price, 2) AS moving_avg_price,
    ROUND(previous_moving_avg_price, 2) AS previous_moving_avg_price,
    ROUND(moving_avg_price - previous_moving_avg_price, 2) AS price_difference,
    ROUND(
        (moving_avg_price - previous_moving_avg_price) * 100.0
        / NULLIF(previous_moving_avg_price, 0),
        2
    ) AS price_growth_rate
FROM previous_datas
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
        SUM(price * quantity) AS daily_sales
    FROM sales_dates
    GROUP BY sale_date
),
previous_datas AS (
    SELECT
        sale_date,
        sale_month,
        daily_sales,
        LAG(sale_date) OVER(
            ORDER BY sale_date ASC
        ) AS previous_date,
        LAG(daily_sales) OVER(
            ORDER BY sale_date ASC
        ) AS previous_sales
    FROM daily_datas
),
growth_and_avg_datas AS (
    SELECT
        sale_date,
        sale_month,
        daily_sales,
        previous_date,
        previous_sales,
        ROUND(
            (daily_sales - previous_sales) * 100.0
            / NULLIF(previous_sales, 0),
            2
        ) AS record_growth_rate,
        CASE
            WHEN previous_date = date(sale_date, '-1 day')
                THEN ROUND(
                    (daily_sales - previous_sales) * 100.0
                    / NULLIF(previous_sales, 0),
                    2
                )
            ELSE NULL
        END AS previous_day_growth_rate,
        AVG(daily_sales) OVER(
            ORDER BY julianday(sale_date) ASC
            RANGE BETWEEN 7 PRECEDING
                AND 1 PRECEDING
        ) AS previous_7_avg_sales
    FROM previous_datas
),
ranked_datas AS (
    SELECT
        sale_date,
        sale_month,
        daily_sales,
        previous_date,
        previous_sales,
        record_growth_rate,
        previous_day_growth_rate,
        previous_7_avg_sales,
        ROUND(
            (daily_sales - previous_7_avg_sales) * 100.0
            / NULLIF(previous_7_avg_sales, 0),
            2 
        ) AS avg_growth_rate,
        SUM(daily_sales) OVER(
            PARTITION BY sale_month
            ORDER BY sale_date ASC
            ROWS BETWEEN UNBOUNDED PRECEDING
                AND CURRENT ROW
        ) AS monthly_cumulative_sales,
        SUM(daily_sales) OVER(
            PARTITION BY sale_month
        ) AS monthly_total_sales,
        RANK() OVER(
            PARTITION BY sale_month
            ORDER BY daily_sales DESC
        ) AS monthly_rank
    FROM growth_and_avg_datas
)
SELECT
    sale_date,
    sale_month,
    daily_sales,
    previous_date,
    previous_sales,
    record_growth_rate,
    previous_day_growth_rate,
    ROUND(previous_7_avg_sales, 2) AS previous_7_avg_sales,
    avg_growth_rate,
    monthly_cumulative_sales,
    monthly_total_sales,
    monthly_rank
FROM ranked_datas
WHERE monthly_rank <= 2
ORDER BY sale_month ASC, monthly_rank ASC, sale_date ASC;
""")
rows = cursor.fetchall()
for row in rows:
    print(row)

print('課題7-2 修正前')

cursor.execute("""
WITH daily_datas AS (
    SELECT '2026-11-30' AS sale_date, 100000 AS daily_sales
    UNION ALL
    SELECT '2026-12-01', 100001
    UNION ALL
    SELECT '2026-12-03', 120000
    UNION ALL
    SELECT '2026-12-04', 0
    UNION ALL
    SELECT '2026-12-05', 1000
),
previous_datas AS (
    SELECT
        sale_date,
        daily_sales,
        LAG(daily_sales, 1, 0) OVER(
            ORDER BY sale_date ASC
        ) AS previous_day_sales
    FROM daily_datas
    WHERE sale_date >= '2026-12-01'
),
analysis_datas AS (
    SELECT
        sale_date,
        daily_sales,
        previous_day_sales,
        daily_sales - previous_day_sales AS sales_difference,
        ROUND(
            (daily_sales - previous_day_sales) * 100.0
            / NULLIF(previous_day_sales, 0),
            2
        ) AS growth_rate
    FROM previous_datas
)
SELECT *
FROM analysis_datas
WHERE growth_rate > 0
ORDER BY sale_date ASC;
""")

rows = cursor.fetchall()
for row in rows:
    print(row)

print('課題7-2 修正後')
cursor.execute("""
WITH daily_datas AS (
    SELECT '2026-11-30' AS sale_date, 100000 AS daily_sales
        UNION ALL
        SELECT '2026-12-01', 100001
        UNION ALL
        SELECT '2026-12-03', 120000
        UNION ALL
        SELECT '2026-12-04', 0
        UNION ALL
        SELECT '2026-12-05', 1000
),
previous_datas AS (
    SELECT
        sale_date,
        daily_sales,
        CASE 
            WHEN LAG(sale_date) OVER(
                ORDER BY sale_date ASC
            ) = date(sale_date, '-1 day')
                THEN LAG(daily_sales) OVER(
                    ORDER BY sale_date ASC
                )
            ELSE NULL
        END AS previous_day_sales
    FROM daily_datas
),
analysis_datas AS (
    SELECT
        sale_date,
        daily_sales,
        previous_day_sales,
        (daily_sales - previous_day_sales) AS sales_difference,
        (daily_sales - previous_day_sales) * 100.0
        / NULLIF(previous_day_sales, 0) AS growth_rate
    FROM previous_datas
)
SELECT
    sale_date,
    daily_sales,
    previous_day_sales,
    sales_difference,
    ROUND(growth_rate, 2) AS growth_rate
FROM analysis_datas
WHERE sales_difference > 0
    AND sale_date >= '2026-12-01' AND sale_date < '2027-01-01'
ORDER BY sale_date ASC;
""")
rows = cursor.fetchall()
for row in rows:
    print(row)






conn.close()

