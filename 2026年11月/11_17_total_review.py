
import sqlite3

products = [
    {"product_id": 1, "name": "コーヒー", "price": 500},
    {"product_id": 2, "name": "紅茶", "price": 350},
    {"product_id": 3, "name": "ケーキ", "price": 500},
    {"product_id": 4, "name": "水", "price": 200},
    {"product_id": 5, "name": "サンドイッチ", "price": 650}
]

sales_data = [
    {"sale_id": 1, "product_id": 1, "date": "2026-10-30", "quantity": 2, "unit_price": 400, "channel": "店内"},
    {"sale_id": 2, "product_id": 1, "date": "2026-11-14", "quantity": 3, "unit_price": 400, "channel": "店内"},
    {"sale_id": 3, "product_id": 3, "date": "2026-11-14", "quantity": 2, "unit_price": 500, "channel": "持ち帰り"},
    {"sale_id": 4, "product_id": 2, "date": "2026-11-15", "quantity": 4, "unit_price": 350, "channel": "店内"},
    {"sale_id": 5, "product_id": 1, "date": "2026-11-16", "quantity": 5, "unit_price": 450, "channel": "持ち帰り"},
    {"sale_id": 6, "product_id": 2, "date": "2026-11-16", "quantity": 2, "unit_price": 350, "channel": "店内"},
    {"sale_id": 7, "product_id": 4, "date": "2026-11-17", "quantity": 2, "unit_price": 200, "channel": "店内"},
    {"sale_id": 8, "product_id": 3, "date": "2026-12-02", "quantity": 3, "unit_price": 500, "channel": "持ち帰り"},
    {"sale_id": 9, "product_id": 1, "date": "2026-11-17", "quantity": 2, "unit_price": 500, "channel": "店内"}
]   

def calculate_sales(record):
    return record["unit_price"] * record["quantity"]

def calculate_total_sales(records):
    total = 0
    for record in records:
        total += calculate_sales(record)
    return total

def calculate_total_quantity(records):
    total = 0
    for record in records:
        total += record["quantity"]
    return total

def summarize_by_product(records, product_list):
    summary = {}
    name_map = {}
    for product in product_list:
        product_id = product["product_id"]
        name = product["name"]
        name_map[product_id] = name
        summary[name] = {
            "sale_count": 0,
            "total_quantity": 0,
            "total_sales": 0
        }
    for record in records:
        product_id = record["product_id"]
        name = name_map[product_id]
        summary[name]["sale_count"] += 1
        summary[name]["total_quantity"] += record["quantity"]
        summary[name]["total_sales"] += calculate_sales(record)
    return summary

def summarize_by_date(records):
    summary = {}
    for record in records:
        date = record["date"]
        sales = calculate_sales(record)
        if date not in summary:
            summary[date] = 0
        summary[date] += sales
    return summary

def summarize_by_channel(records):
    summary = {}
    for record in records:
        channel = record["channel"]
        sales = calculate_sales(record)
        if channel not in summary:
            summary[channel] = {
                "sale_count": 0,
                "total_sales": 0
            }
        summary[channel]["sale_count"] += 1
        summary[channel]["total_sales"] += sales
    return summary

def create_ranking(product_summary):
    sorted_products = sorted(
        product_summary.items(),
        key=lambda item: item[1]["total_sales"],
        reverse=True
    )
    ranking = []
    previous_sales = None
    rank = 0
    for index, (name, values) in enumerate(sorted_products, start=1):
        sales = values["total_sales"]
        if sales != previous_sales:
            rank = index
        ranking.append({
            "rank": rank,
            "name": name,
            "sales": sales
        })
        previous_sales = sales
    return ranking

def judge_sales_category(sales):
    if sales == 0:
        return "未販売"
    elif sales >= 2000:
        return "主力商品"
    else:
        return "通常商品"

def validate_quantity(text):
    try:
        quantity = int(text)
    except ValueError:
        return False
    if quantity <= 0:
        return False
    return True

def show_python_report(records, product_list):
    product_summary = summarize_by_product(records,product_list)
    date_summary = summarize_by_date(records)
    channel_summary = summarize_by_channel(records)
    ranking = create_ranking(product_summary)
    print('【1. Python全体集計】')
    print('販売記録数:', len(records))
    print('販売数量:', calculate_total_quantity(records))
    print('合計売上:', calculate_total_sales(records), "円")
    print('----------------------------------------------')
    print('【2. 商品別売上】')
    for name, values in product_summary.items():
        print(
            name,
            values["sale_count"],
            values["total_quantity"],
            values["total_sales"]
        )
    print('-----------------------------------------------')
    print('【3. 日別売上】')
    sorted_dates = sorted(date_summary.items())
    for date, sales in sorted_dates:
        print(date, sales, "円")
    print('-----------------------------------------------')
    print('【4. チャネル別売上】')
    for channel, values in channel_summary.items():
        print(
            channel,
            values["sale_count"],
            values["total_sales"]
        )
    print('-----------------------------------------------')
    print('【5. 商品ランキング】')
    for item in ranking:
        category = judge_sales_category(item["sales"])
        print(
            item["rank"], "位",
            item["name"],
            item["sales"], "円",
            category
        )
    print('------------------------------------------------')
    print('【6. 入力値チェック】')
    test_values = ["3", "abc", "0", "-2"]
    for value in test_values:
        result = validate_quantity(value)
        if result:
            print(value, "有効")
        else:
            print(value, "無効")

show_python_report(sales_data, products)

print('====================================================')
print('ここからSQLiteによる分析')
print('====================================================')

conn = sqlite3.connect(":memory:")
conn.execute("PRAGMA foreign_key = ON;")

conn.execute("""
CREATE TABLE products (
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
    sales_date TEXT NOT NULL,
    channel TEXT NOT NULL,
    FOREIGN KEY (product_id)
        REFERENCES products(product_id)
);
""")

for product in products:
    conn.execute("""
    INSERT INTO products
    VALUES (?, ?, ?);
    """, (
        product["product_id"],
        product["name"],
        product["price"]
    ))

for record in sales_data:
    conn.execute("""
    INSERT INTO sales_records
    VALUES (?, ?, ?, ?, ?, ?);
    """, (
        record["sale_id"],
        record["product_id"],
        record["quantity"],
        record["unit_price"],
        record["date"],
        record["channel"]
    ))

conn.commit()

print('【7. トランザクションの確認】')
try:
    conn.execute("""
    UPDATE products
    SET price = ?
    WHERE product_id = ?;
    """, (999, 1))
    conn.execute("""
    INSERT INTO sales_records
    VALUES (?, ?, ?, ?, ?, ?);
    """, (
        10, 999, 1, 300, "2026-11-17", "店内"
    ))
    conn.commit()
except sqlite3.IntegrityError as error:
    print('登録エラー:', error)
    conn.rollback()
    print('未確定の変更を取り消しました')
cursor =conn.execute("""
SELECT name, price
FROM products
WHERE product_id = ?;
""", (1,))
rows = cursor.fetchall()
for row in rows:
    print(row)
print('-------------------------------------')
print('【8. 指定期間の販売明細】')
cursor = conn.execute("""
SELECT
    sales_records.sales_date,
    products.name,
    sales_records.quantity,
    sales_records.unit_price,
    sales_records.quantity * sales_records.unit_price AS sales_amount
FROM sales_records
INNER JOIN products
ON sales_records.product_id = products.product_id
WHERE sales_records.sales_date BETWEEN ? AND ?
ORDER BY sales_records.sales_date ASC, sales_records.sale_id ASC;
""", ("2026-11-14", "2026-11-16"))
rows = cursor.fetchall()
for row in rows:
    print(row)
print('------------------------------------')
print('【9. 日別売上集計】')
cursor = conn.execute("""
SELECT
    sales_date,
    COUNT(*) AS total_quantity,
    SUM(quantity) AS total_quantity,
    SUM(unit_price * quantity) AS total_sales
FROM sales_records
GROUP BY sales_date
ORDER BY sales_date ASC;
""")
rows = cursor.fetchall()
for row in rows:
    print(row)
print('------------------------------------')
print('【10. 月別売上集計】')
cursor = conn.execute("""
SELECT
    strftime('%Y-%m', sales_date) AS sales_month,
    COUNT(*) AS sale_count,
    SUM(quantity) AS total_quantity,
    SUM(unit_price * quantity) AS total_sales
FROM sales_records
GROUP BY strftime('%Y-%m', sales_date)
ORDER BY sales_month ASC;
""")
rows = cursor.fetchall()
for row in rows:
    print(row)
print('------------------------------------')
print('【11. 売上2000円以上の商品】')
cursor = conn.execute("""
SELECT
    products.name,
    SUM(sales_records.unit_price * sales_records.quantity) AS total_sales
FROM products
INNER JOIN sales_records
ON products.product_id = sales_records.product_id
GROUP BY products.product_id, products.name
HAVING SUM(sales_records.unit_price * sales_records.quantity) >= 2000
ORDER BY total_sales DESC;
""")
rows = cursor.fetchall()
for row in rows:
    print(row)
print('-------------------------------------')
print('【12. WITHによる商品別分析】')
cursor = conn.execute("""
WITH product_sales AS(
    SELECT 
        products.name AS product_name,
        COUNT(sales_records.sale_id) AS sale_count,
        COALESCE(SUM(sales_records.quantity), 0) AS total_quantity,
        COALESCE(SUM(sales_records.unit_price * sales_records.quantity), 0) AS total_sales
    FROM products
    LEFT JOIN sales_records
    ON products.product_id = sales_records.product_id
    GROUP BY products.product_id, products.name
)
SELECT
    product_name,
    sale_count,
    total_quantity,
    total_sales,
    CASE
        WHEN total_sales = 0 THEN '未販売'
        WHEN total_sales >= 2000 THEN '主力商品'
        ELSE '通常商品'
    END AS sales_category
FROM product_sales
ORDER BY total_sales DESC;
""")
rows = cursor.fetchall()
for row in rows:
    print(row)
print('--------------------------------------')
print('【13. 商品別売上構成比】')
cursor = conn.execute("""
WITH product_sales AS (
    SELECT
        products.name AS product_name,
        COALESCE(SUM(sales_records.unit_price * sales_records.quantity), 0) AS total_sales
    FROM products
    LEFT JOIN sales_records
    ON products.product_id = sales_records.product_id
    GROUP BY products.product_id, products.name
)
SELECT 
    product_name,
    total_sales,
    ROUND(
        total_sales * 100.0 /
        (
            SELECT SUM(total_sales)
            FROM product_sales
        ),
        2
    ) AS sales_ratio
FROM product_sales
ORDER BY total_sales DESC;
""")
rows = cursor.fetchall()
for row in rows:
    print(row)
print('----------------------------------------')
print('【14. 指定期間の日別売上構成比】')
cursor = conn.execute("""
WITH daily_sales AS (
    SELECT 
        sales_date,
        SUM(unit_price * quantity) AS total_sales
    FROM sales_records
    WHERE sales_date BETWEEN ? AND ?
    GROUP BY sales_date
)
SELECT
    sales_date,
    total_sales,
    ROUND(
        total_sales * 100.0 /
        (
            SELECT SUM(total_sales)
            FROM daily_sales
        ),
        2
    ) AS sales_ratio
FROM daily_sales
WHERE total_sales >= 2000
ORDER BY total_sales DESC;
""", ("2026-11-14", "2026-11-16"))
rows = cursor.fetchall()
for row in rows:
    print(row)
print('--------------------------------------')

conn.close()
print('Python・SQLの総復習を終了しました')

