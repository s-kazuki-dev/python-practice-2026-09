
sales = [
    {"name": "cofee", "price": 400, "quantity": 3},
    {"name": "tea", "price": 350, "quantity": 4},
    {"name": "cake", "price": 500, "quantity": 2},
    {"name": "cofee", "price": 400, "quantity": 5},
    {"name": "cake", "price": 500, "quantity": 1}
]

def calculate_sales(record: dict) -> int:
    return record["price"] * record["quantity"]

def calculate_totals(data: list) -> tuple[int, int]:
    total_sales = 0
    total_quantity = 0
    for record in data:
        total_sales += calculate_sales(record)
        total_quantity += record["quantity"]
    return total_sales, total_quantity

def calculate_sales_by_product(data: list) -> dict:
    totals = {}
    for record in data:
        name = record["name"]
        amount = calculate_sales(record)
        totals[name] = totals.get(name, 0) + amount
    return totals

def create_ranking(totals: dict) -> list:
    ranking = sorted(
        totals.items(),
        key=lambda item: item[1],
        reverse=True
    )
    return ranking

def show_sales(data: list) -> None:
    print('\n===売上一覧===')
    for record in data:
        name = record["name"]
        price = record["price"]
        quantity = record["quantity"]
        amount = calculate_sales(record)
        print(f'{name}| {price:,}円 × {quantity}個 = {amount:,}円')

def show_totals(data: list) -> None:
    total_sales, total_quantity = calculate_totals(data)
    print("\n===全体集計===")
    print(f'総売上: {total_sales:,}円')
    print(f'総販売数量: {total_quantity}個')
    if total_quantity > 0:
        average = total_sales / total_quantity
        print(f'平均販売単価: {average:,.1f}円')

def show_ranking(data: list) -> None:
    totals = calculate_sales_by_product(data)
    ranking = create_ranking(totals)
    print('\n===商品別売上ランキング===')
    rank = 1
    for name, amount in ranking:
        print(f'{rank}位: {name} {amount:,}円')
        rank += 1

def main() -> None:
    while True:
        print('\n===売上分析メニュー===')
        print('1: 売上一覧')
        print('2: 全体集計')
        print('3: 商品別売上ランキング')
        print('0: 終了')
        try:
            choice = int(input('番号を入力してください:'))
        except ValueError:
            print('整数を入力してください')
            continue
        if choice == 1:
            show_sales(sales)
        elif choice == 2:
            show_totals(sales)
        elif choice == 3:
            show_ranking(sales)
        elif choice == 0:
            print('プログラムを終了します')
            break
        else:
            print('0～3の番号を入力してください')

if __name__ == "__main__":
    main()

    