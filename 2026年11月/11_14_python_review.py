
#販売データの準備
sales_data = [
    {"date": "2026-11-10", "name": "コーヒー", "price": 400, "quantity": 5, "channel": "店内"},
    {"date": "2026-11-10", "name": "紅茶", "price": 350, "quantity": 4, "channel": "持ち帰り"},
    {"date": "2026-11-10", "name": "ケーキ", "price": 500, "quantity": 3, "channel": "店内"},
    {"date": "2026-11-11", "name": "水", "price": 200, "quantity": 6, "channel": "店内"},
    {"date": "2026-11-11", "name": "コーヒー", "price": 400, "quantity": 8, "channel": "持ち帰り"},
    {"date": "2026-11-11", "name": "ケーキ", "price": 500, "quantity": 4, "channel": "持ち帰り"},
    {"date": "2026-11-12", "name": "紅茶", "price": 350, "quantity": 6, "channel": "店内"},
    {"date": "2026-11-12", "name": "コーヒー", "price": 450, "quantity": 3, "channel": "店内"},
    {"date": "2026-11-12", "name": "ケーキ", "price": 500, "quantity": 2, "channel": "店内"},
    {"date": "2026-11-13", "name": "水", "price": 200, "quantity": 5, "channel": "持ち帰り"},
    {"date": "2026-11-13", "name": "紅茶", "price": 350, "quantity": 2, "channel": "持ち帰り"},
    {"date": "2026-11-13", "name": "コーヒー", "price": 450, "quantity": 4, "channel": "店内"}
]

#1件の売上
def calculate_sales(record):
    price = record["price"]
    quantity = record["quantity"]
    sales = price * quantity
    return sales

#全体の売上
def calculate_total_sales(records):
    total = 0
    for record in records:
        total += calculate_sales(record)
    return total

#全体の販売数量
def calculate_total_quantity(records):
    total = 0
    for record in records:
        total += record["quantity"]
    return total

#商品別の売上集計
def summarize_by_product(records):
    summary = {}
    for record in records:
        name = record["name"]
        quantity = record["quantity"]
        sales = calculate_sales(record)
        if name not in summary:
            summary[name] = {
                "count": 0,
                "quantity": 0,
                "sales": 0
            }
        summary[name]["count"] += 1
        summary[name]["quantity"] += quantity
        summary[name]["sales"] += sales
    return summary

#日別の売上集計
def summarize_by_date(records):
    summary = {}
    for record in records:
        date = record["date"]
        sales = calculate_sales(record)
        if date not in summary:
            summary[date] = 0
        summary[date] += sales
    return summary

#販売チャネル別の売上集計
def summarize_by_channel(records):
    summary = {}
    for record in records:
        channel = record["channel"]
        sales = calculate_sales(record)
        if channel not in summary:
            summary[channel] = {
                "count": 0,
                "sales": 0
            }
        summary[channel]["count"] += 1
        summary[channel]["sales"] += sales
    return summary

#商品売上ランキング
def create_ranking(product_summary):
    sorted_products = sorted(
        product_summary.items(),
        key=lambda item: item[1]["sales"],
        reverse=True
    )
    ranking = []
    previous_sales = None
    rank = 0
    for index, (name, values) in enumerate(sorted_products, start=1):
        sales = values["sales"]
        if sales != previous_sales:
            rank = index
        ranking.append({
            "rank": rank,
            "name": name,
            "sales": sales
        })
        previous_sales = sales
    return ranking

#売上に応じた商品分類
def judge_sales_category(sales):
    if sales >= 5000:
        return "主力商品"
    elif sales >= 3000:
        return "通常商品"
    else:
        return "売上改善候補"

#販売明細表示
def show_sales_details(records):
    print('【1. 販売明細】')
    for index, record in enumerate(records, start=1):
        sales = calculate_sales(record)
        print(
            index,
            record["date"],
            record["name"],
            record["quantity"],
            sales,
            record["channel"]
        )
    print('------------------')

#全体の集計結果表示
def show_total_summary(records):
    print('【2. 全体の売上集計】')
    total_sales = calculate_total_sales(records)
    total_quantity = calculate_total_quantity(records)
    sale_count = len(records)
    print("販売記録数:", sale_count)
    print('合計販売数量:', total_quantity)
    print('合計売上:', total_sales, "円")
    print('--------------------')

#商品別の集計結果表示
def show_product_summary(product_summary):
    print('【3. 商品別売上集計】')
    for name, values in product_summary.items():
        print(
            name,
            "販売回数:", values["count"],
            "数量:", values["quantity"],
            "売上:", values["sales"]
        )
        print('------------------')

#日別の売上表示
def show_daily_summary(date_summary):
    print('【4. 日別売上集計】')
    sorted_dates = sorted(date_summary.items())
    for date,sales in sorted_dates:
        print(date, sales, "円")
    print('------------------------')

#チャネル別の集計結果表示
def show_channel_summary(channel_summary):
    print('【5. がん倍チャネル月売上】')
    for channel, values in channel_summary.items():
        print(
            channel,
            "販売回数:", values["count"],
            "売上:", values["sales"]
        )
    print('-------------------------')

#ランキングと商品分類表示
def show_ranking(ranking):
    print('【6. 商品別売上ランキング】')
    for item in ranking:
        category = judge_sales_category(item["sales"])
        print(
            item["rank"], "位",
            item["name"],
            item["sales"], "円",
            category
        )
    print('-------------------------')

#入力値チェック
def validate_quantity(text):
    try:
        quantity = int(text)
    except ValueError:
        return False
    if quantity <= 0:
        return False
    return True

#入力チェックの動作確認
def show_validation_results():
    print('【7. 入力値のチェック】')
    test_values = ["5", "abc", "-3", "0", "12"]
    for value in test_values:
        result = validate_quantity(value)
        if result:
            print(value, "=> 有効")
        else:
            print(value, "=> 無効")
    print('---------------------------')

#プログラム全体を実行
def run():
    product_summary = summarize_by_product(sales_data)
    date_summary = summarize_by_date(sales_data)
    channel_summary = summarize_by_channel(sales_data)
    ranking = create_ranking(product_summary)
    show_sales_details(sales_data)
    show_total_summary(sales_data)
    show_product_summary(product_summary)
    show_daily_summary(date_summary)
    show_channel_summary(channel_summary)
    show_ranking(ranking)
    show_validation_results()
    print("売上分析を終了しました")

#メイン処理
run()

