
import sqlite3

conn = sqlite3.connect(':memory:')
cursor = conn.cursor()

cursor.execute("PRAGMA foreign_keys = ON;")

# 口座テーブルの作成
cursor.execute("""
CREATE TABLE accounts (
    account_id INTEGER PRIMARY KEY,
    name TEXT NOT NULL,
    balance INTEGER NOT NULL CHECK(balance >= 0)
);
""")

# 初期データの登録
cursor.execute("""
INSERT INTO accounts
    (account_id, name, balance)
VALUES
    (1, '田中', 100000),
    (2, '佐藤', 50000),
    (3, '鈴木', 30000);
""")

conn.commit()


# 口座情報とトランザクション状態の表示
def show_accounts(title):
    print()
    print(title)

    print('トランザクション中:', conn.in_transaction)

    cursor.execute("""
    SELECT
        account_id,
        name,
        balance
    FROM accounts
    ORDER BY account_id ASC;
    """)

    rows = cursor.fetchall()

    for row in rows:
        print(row)

    cursor.execute("""
    SELECT SUM(balance)
    FROM accounts;
    """)

    print('残高合計:', cursor.fetchone()[0])


show_accounts('初期データ')

print('\n課題1の具体例 COMMIT')

show_accounts('① 処理開始前')

cursor.execute("BEGIN;")

show_accounts('② BEGIN直後')

cursor.execute("""
UPDATE accounts
SET balance = balance - 10000
WHERE account_id = 1;
""")

show_accounts('③ 田中から出金後')

cursor.execute("""
UPDATE accounts
SET balance = balance + 10000
WHERE account_id = 2;
""")

show_accounts('④ 佐藤への入金後')

conn.commit()

show_accounts('⑤ COMMIT直後')

print('課題1-1')

show_accounts('処理開始前')
cursor.execute("BEGIN;")
cursor.execute("""
UPDATE accounts
SET balance = balance - 15000
WHERE account_id = 2;
""")
show_accounts('佐藤から出金後')
cursor.execute("""
UPDATE accounts
SET balance = balance + 15000
WHERE account_id = 3;
""")
show_accounts('鈴木への入金')
conn.commit()
show_accounts('COMMIT直後')

print('課題1-2')

show_accounts('処理開始前')
cursor.execute("BEGIN;")
cursor.execute("""
UPDATE accounts
SET balance = balance - 20000
WHERE account_id = 1;
""")
show_accounts('田中から出金後')
cursor.execute("""
UPDATE accounts
SET balance = balance + 20000
WHERE account_id = 3;
""")
show_accounts('鈴木への入金')
conn.rollback()
show_accounts('ROLLBACK直後')

print('課題1-3')

show_accounts('取引A開始前')
cursor.execute("BEGIN;")
cursor.execute("""
UPDATE accounts
SET balance = balance - 5000
WHERE account_id = 1;
""")
cursor.execute("""
UPDATE accounts
SET balance = balance + 5000
WHERE account_id = 2;
""")
conn.commit()
show_accounts('取引A確定後')
cursor.execute("BEGIN;")
cursor.execute("""
UPDATE accounts
SET balance = balance - 10000
WHERE account_id = 2;
""")
show_accounts('取引Bの佐藤から出金後')
cursor.execute("""
UPDATE accounts
SET balance = balance + 10000
WHERE account_id = 3;
""")
show_accounts('取引Bの鈴木への入金後')
conn.rollback()
show_accounts('取引B取り消し後')

print('課題1-4')

show_accounts('処理開始前')
cursor.execute("BEGIN;")
cursor.execute("""
UPDATE accounts
SET balance = balance - 10000
WHERE account_id = 3;
""")
conn.commit()
show_accounts('出金処理後')
cursor.execute("BEGIN;")
cursor.execute("""
UPDATE accounts
SET balance = balance + 10000
WHERE account_id = 1;
""")
show_accounts('ROLLBACK前')
conn.rollback()
show_accounts('ROLLBACK後の最終結果')

# 課題2 共通準備

def reset_accounts():
    cursor.execute("""
    UPDATE accounts
    SET balance = CASE account_id
        WHEN 1 THEN 100000
        WHEN 2 THEN 50000
        WHEN 3 THEN 30000
        ELSE balance
    END;
    """)

    conn.commit()

print('\n課題2の具体例')

reset_accounts()

show_accounts('処理開始前')

try:
    cursor.execute("BEGIN;")

    cursor.execute("""
    UPDATE accounts
    SET balance = balance + 10000
    WHERE account_id = 1;
    """)

    show_accounts('田中への入金後')

    cursor.execute("""
    UPDATE accounts
    SET balance = balance -999999
    WHERE account_id = 2;
    """)

    print('出金成功')

    conn.commit()

    print('取引確定')

except sqlite3.IntegrityError as e:
    print('制約違反:', e)

    show_accounts('エラー直後 ROLLBACK前')

    conn.rollback()

    show_accounts('ROLLBACK後')

show_accounts('最終結果')


print('課題2-1')
reset_accounts()
show_accounts('処理開始前')
try:
    cursor.execute("BEGIN;")
    cursor.execute("""
    UPDATE accounts
    SET balance = balance - 20000
    WHERE account_id = 1;
    """)
    show_accounts('田中さんの出金後')
    cursor.execute("""
    UPDATE accounts
    SET balance = balance + 20000
    WHERE account_id = 2;
    """)
    show_accounts('佐藤さんへの入金後')
    cursor.execute("""
    UPDATE accounts
    SET balance = balance - 50000
    WHERE account_id = 3;
    """)
    conn.commit()
except sqlite3.IntegrityError as e:
    print('制約違反:', e)
    show_accounts('エラー発生直後・ROLLBACK前')
    conn.rollback()
    show_accounts('ROLLBACK後')

show_accounts('最終結果')


print('課題2-2')

reset_accounts()

try:
    cursor.execute("BEGIN;")
    cursor.execute("""
    UPDATE accounts
    SET balance = balance - 30000
    WHERE account_id = 1;
    """)
    cursor.execute("""
    UPDATE accounts
    SET balance = balance - 100000
    WHERE account_id = 3;
    """)
except sqlite3.IntegrityError as e:
    print('制約違反:', e)

show_accounts('ROLLBACKなし')

conn.commit()
show_accounts('最終結果')

print('課題2-3')

reset_accounts()

try:
    cursor.execute("BEGIN;")
    cursor.execute("""
    UPDATE accounts
    SET balance = balance - 10000
    WHERE account_id = 1;
    """)
    cursor.execute("""
    UPDTE accounts
    SET balance = balance + 10000
    WHERE account_id = 2;
    """)
    conn.commit()
except sqlite3.IntegrityError as e:
    print('制約違反:', e)
    show_accounts('エラー発生直後・ROLLBACK前')
    conn.rollback()
    show_accounts('ROLLBACK後')
except sqlite3.OperationalError as e:
    print('SQL実行エラー:', e)
    show_accounts('エラー発生直後・ROLLBACK前')
    conn.rollback()
    show_accounts('ROLLBACK後')
except Exception as e:
    print('その他のエラー:', e)
    show_accounts('エラー発生直後・ROLLBACK前')
    conn.rollback()
    show_accounts('ROLLBACK後')

show_accounts('最終結果')

print('課題2-4')

reset_accounts()

try:
    cursor.execute("BEGIN;")
    cursor.execute("""
    UPDATE accounts
    SET balance = balance - 20000
    WHERE account_id = 1;
    """)
    cursor.execute("""
    UPDATE accounts
    SET balance = balance + 20000
    WHERE account_id = 2;
    """)
    show_accounts('入出金後')
    result = 100 / 0
    conn.commit()
except sqlite3.Error as e:
    print('SQLの実行エラー:', e)
    show_accounts('エラー発生直後・ROLLBACK前')
    conn.rollback()
    show_accounts('ROLLBACK後')
except ZeroDivisionError as e:
    print('除算のエラー:', e)
    show_accounts('エラー発生直後・ROLLBACK前')
    conn.rollback()
    show_accounts('ROLLBACK後')
except Exception as e:
    print('その他のエラー', e)
    show_accounts('エラー発生直後・ROLLBACK前')
    conn.rollback()
    show_accounts('ROLLBACK後')

# 課題3 共通関数

def withdraw(account_id, amount):
    cursor.execute("""
    UPDATE accounts
    SET balance = balance - ?
    WHERE account_id = ?;
    """, (amount, account_id))


def deposit(account_id, amount):
    cursor.execute("""
    UPDATE accounts
    SET balance = balance + ?
    WHERE account_id = ?;
    """, (amount, account_id))


def transfer(from_id, to_id, amount):
    withdraw(from_id, amount)
    deposit(to_id, amount)


print('\n課題3の具体例')

reset_accounts()

show_accounts('処理開始前')

try:
    cursor.execute("BEGIN;")
    transfer(1, 2, 10000)
    show_accounts('取引A終了後')
    transfer(2, 3, 5000)
    show_accounts('取引B終了後')
    transfer(3, 1, 100000)
    show_accounts('取引C終了後')
    conn.commit()
    print('全取引成功')
except sqlite3.Error as e:
    print('エラー:', e)
    show_accounts('ROLLBACK前')
    conn.rollback()
    show_accounts('ROLLBACK後')


print('\nrowcountの具体例')

reset_accounts()
cursor.execute("BEGIN;")
deposit(1, 10000)
print('更新行数:', cursor.rowcount)
deposit(99, 10000)
print('更新行数:', cursor.rowcount)
conn.rollback()


print('\nraiseの具体例')

amount = -1000
try:
    if amount <= 0:
        raise ValueError('送金額は正の値にしてください')
    print('送金処理を実行')
except ValueError as e:
    print('入力エラー:', e)


print('\nrowcountとraiseの具体例')

reset_accounts()

try:
    cursor.execute("BEGIN;")
    withdraw(1, 10000)
    if cursor.rowcount != 1:
        raise ValueError('送金元口座が存在しません')
    deposit(99, 10000)
    if cursor.rowcount != 1:
        raise ValueError('送金先口座が存在しません')
    conn.commit()
    print('送金成功')
except sqlite3.Error as e:
    conn.rollback()
    print('データベースエラー:', e)
except ValueError as e:
    conn.rollback()
    print('業務上のエラー:', e)

show_accounts('最終結果')


print('課題3-1')

reset_accounts()

try:
    cursor.execute("BEGIN;")
    transfer(1, 3, 20000)
    show_accounts('取引A成功')
    transfer(3, 2, 15000)
    show_accounts('取引B成功')
    transfer(2, 1, 80000)
    show_accounts('取引C成功')
    conn.commit()
except sqlite3.IntegrityError as e:
    print('制約違反:', e)
    show_accounts('エラー直後')
    conn.rollback()
show_accounts('最終結果')

print('課題3-2')

reset_accounts()

transactions = [
    (1, 3, 20000),
    (3, 2, 15000),
    (2, 1, 80000)
]

for from_id, to_id, amount in transactions:
    try:
        cursor.execute("BEGIN;")
        transfer(from_id, to_id, amount)
        conn.commit()
    except sqlite3.IntegrityError as e:
        print('制約違反')
        conn.rollback()
show_accounts('最終結果')

print('課題3-3')

reset_accounts()
try:
    cursor.execute("BEGIN;")
    transfer(1, 99, 30000)
    conn.commit()
except sqlite3.IntegrityError as e:
    print('制約違反:', e)
    conn.rollback()
show_accounts('Aの最終結果')

reset_accounts()
try:
    cursor.execute("BEGIN;")
    withdraw(1, 30000)
    if cursor.rowcount != 1:
        raise ValueError('送金元口座が存在しません')
    deposit(99, 30000)
    if cursor.rowcount != 1:
        raise ValueError('送金先口座が存在しません')
    conn.commit()
except ValueError as e:
    print('業務上のエラー:', e)
    conn.rollback()
show_accounts('最終結果')

print('課題3-4')

def safe_transfer(from_id, to_id, amount):
    if amount <= 0:
        raise ValueError('送金額が0以下です')
    if from_id == to_id:
        raise ValueError('送金元と送金先が同じです')
    withdraw(from_id, amount)
    if cursor.rowcount != 1:
        raise ValueError('送金元が存在しません')
    deposit(to_id, amount)
    if cursor.rowcount != 1:
        raise ValueError('送金先が存在しません')

test_transactions = [
    ('実験A', 1, 2, 10000),
    ('実験B', 1, 2, 0),
    ('実験C', 1, 2, -5000),
    ('実験D', 1, 1, 10000),
    ('実験E', 99, 2, 10000),
    ('実験F', 1, 99, 10000),
    ('実験G', 3, 1, 50000)
]

for title, from_id, to_id, amount in test_transactions:
    print(title)

    reset_accounts()

    try:
        cursor.execute("BEGIN;")
        safe_transfer(from_id, to_id, amount)
        conn.commit()
        print('成功')
    except sqlite3.IntegrityError as e:
        conn.rollback()
        print('失敗:', e)
    except ValueError as e:
        conn.rollback()
        print('失敗:', e)
    show_accounts('処理終了後')


print('\n課題4の具体例 SAVEPOINT')

reset_accounts()

show_accounts('初期状態')

try:
    cursor.execute("BEGIN;")

    safe_transfer(1, 2, 10000)

    show_accounts('取引A終了後')

    cursor.execute("SAVEPOINT sp1;")

    safe_transfer(2, 3, 20000)

    show_accounts('取引B終了後')

    cursor.execute("ROLLBACK TO sp1;")

    show_accounts('sp1まで取り消した後')

    cursor.execute("RELEASE sp1;")

    show_accounts('sp1解除後')

    conn.commit()

    show_accounts('COMMIT後')

except sqlite3.Error as e:
    conn.rollback()
    print('データベースエラー:', e)

except ValueError as e:
    conn.rollback()
    print('業務上のエラー:', e)

print('課題4-1')

reset_accounts()

show_accounts('初期状態')

try:
    cursor.execute("BEGIN;")
    safe_transfer(1, 3, 20000)
    show_accounts('田中から鈴木に20000円送金')
    cursor.execute("SAVEPOINT sp1;")
    safe_transfer(3, 2, 10000)
    show_accounts('鈴木から佐藤に10000円送金')
    safe_transfer(2, 1, 5000)
    show_accounts('佐藤から田中に5000円送金')
    cursor.execute("ROLLBACK TO sp1;")
    show_accounts('ROLLBACK TO後')
    cursor.execute("RELEASE sp1;")
    conn.commit()
    show_accounts('COMMIT後')
except sqlite3.Error as e:
    print('データベースエラー:', e)
    conn.rollback()
except ValueError as e:
    print('業務上のエラー:', e)
    conn.rollback()

print('課題4-2')

reset_accounts()

try:
    cursor.execute("BEGIN;")
    safe_transfer(1, 2, 10000)
    cursor.execute("SAVEPOINT sp1;")
    safe_transfer(2, 3, 20000)
    cursor.execute("SAVEPOINT sp2;")
    safe_transfer(3, 1, 15000)
    show_accounts('3件の送金終了後')
    cursor.execute("ROLLBACK TO sp2;")
    show_accounts('sp2まで取り消し後')
    cursor.execute("RELEASE sp2;")
    cursor.execute("ROLLBACK TO sp1;")
    show_accounts('sp1まで取り消し後')
    cursor.execute("RELEASE sp1")
    conn.commit()
    show_accounts('COMMIT後')
except sqlite3.Error as e:
    print('データベースエラー:', e)
    conn.rollback()
except ValueError as e:
    print('業務上のエラー:', e)
    conn.rollback()

print('課題4-3')

reset_accounts()

cursor.execute("BEGIN;")
safe_transfer(1, 2, 30000)
cursor.execute("SAVEPOINT sp1")
safe_transfer(2, 3, 10000)
show_accounts("RELEASE直前")
cursor.execute("RELEASE sp1")
show_accounts("RELEASE直後")
conn.rollback()
show_accounts('ROLLBACK直後')

print('課題4-4')

transactions = [
    ('取引A', 1, 2, 10000),
    ('取引B', 2, 99, 20000),
    ('取引C', 3, 1, 50000),
    ('取引D', 2, 3, 5000)
]

reset_accounts()

try:
    cursor.execute("BEGIN;")
    for title, from_id, to_id, amount in transactions:
        print(title)
        cursor.execute("SAVEPOINT sp")
        try:
            safe_transfer(from_id, to_id, amount)
            print('成功')
        except sqlite3.IntegrityError as e:
            cursor.execute("ROLLBACK TO sp")
            print('制約違反:', e)
        except ValueError as e:
            cursor.execute("ROLLBACK TO sp")
            print('業務上のエラー:', e)
        cursor.execute("RELEASE sp")
        show_accounts('各取引終了後')
    conn.commit()
    print('全体の処理を確定')
except Exception as e:
    conn.rollback()
    print('全体を取り消しました:', e)

show_accounts('最終結果')


print('\n課題5 共通準備')

db_path = 'transaction_test.db'

conn_a = sqlite3.connect(db_path, timeout=1.0)
conn_b = sqlite3.connect(db_path, timeout=1.0)

cursor_a = conn_a.cursor()
cursor_b = conn_b.cursor()

# 実験用テーブルの作成
cursor_a.execute("""
CREATE TABLE IF NOT EXISTS stock_test (
    product_id INTEGER PRIMARY KEY,
    name TEXT NOT NULL,
    stock_quantity INTEGER NOT NULL
        CHECK(stock_quantity >= 0)
);
""")

# 実験用テーブルの初期化
cursor_a.execute("DELETE FROM stock_test;")

cursor_a.execute("""
INSERT INTO stock_test
    (product_id, name, stock_quantity)
VALUES
    (1, 'コーヒー', 10),
    (2, '紅茶', 5),
    (3, 'ケーキ', 1);
""")

conn_a.commit()


# 在庫の表示
def show_stock(target_cursor, title):
    print()
    print(title)

    target_cursor.execute("""
    SELECT
        product_id,
        name,
        stock_quantity
    FROM stock_test
    ORDER BY product_id ASC;
    """)

    for row in target_cursor.fetchall():
        print(row)


# 両接続の状態確認
def show_both_stock(title):
    print()
    print(title)

    print('接続A:', conn_a.in_transaction)
    print('接続B:', conn_b.in_transaction)

    show_stock(cursor_a, '接続Aから見た在庫')
    show_stock(cursor_b, '接続Bから見た在庫')


# 在庫の初期化
def reset_stock():
    if conn_a.in_transaction or conn_b.in_transaction:
        raise RuntimeError(
            '未終了のトランザクションがあります'
        )

    cursor_a.execute("""
    UPDATE stock_test
    SET stock_quantity = CASE product_id
        WHEN 1 THEN 10
        WHEN 2 THEN 5
        WHEN 3 THEN 1
        ELSE stock_quantity
    END;
    """)

    conn_a.commit()


show_both_stock('初期状態')

print('\n課題5の具体例A')

reset_stock()

show_both_stock('更新前')

cursor_a.execute("BEGIN;")

cursor_a.execute("""
UPDATE stock_test
SET stock_quantity = stock_quantity - 3
WHERE product_id = 1;
""")

show_both_stock('接続Aの更新後・COMMIT前')

conn_a.commit()

show_both_stock('接続AのCOMMIT後')

print('\n課題5の具体例B')

reset_stock()

try:
    cursor_a.execute("BEGIN;")

    cursor_a.execute("""
    UPDATE stock_test
    SET stock_quantity = stock_quantity - 2
    WHERE product_id = 1;
    """)

    print('接続Aの更新成功')

    cursor_b.execute("BEGIN;")

    cursor_b.execute("""
    UPDATE stock_test
    SET stock_quantity = stock_quantity - 1
    WHERE product_id = 1;
    """)

    conn_b.commit()

    print('接続Bの更新成功')

except sqlite3.OperationalError as e:
    print('更新エラー:', e)

    conn_b.rollback()

show_both_stock('接続AのCOMMIT前')

conn_a.commit()

show_both_stock('接続AのCOMMIT後')


print('課題5-1')

reset_stock()
show_both_stock('初期状態')
cursor_a.execute("BEGIN;")
cursor_a.execute("""
UPDATE stock_test
SET stock_quantity = stock_quantity - 4
WHERE product_id = 1;
""")
cursor_a.execute("""
UPDATE stock_test
SET stock_quantity = stock_quantity + 2
WHERE product_id = 2;
""")
show_both_stock('接続Aの更新成功')
conn_a.rollback()
show_both_stock('ロールバック後')

print('課題5-2')

reset_stock()
try:
    cursor_a.execute("BEGIN;")
    cursor_a.execute("""
    UPDATE stock_test
    SET stock_quantity = stock_quantity - 3
    WHERE product_id = 1;
    """)
    cursor_b.execute("BEGIN;")
    cursor_b.execute("""
    UPDATE stock_test
    SET stock_quantity = stock_quantity -2
    WHERE product_id = 2;
    """)
except sqlite3.OperationalError as e:
    print('更新エラー:', e)
    conn_b.rollback()
conn_a.commit()
cursor_b.execute("BEGIN;")
cursor_b.execute("""
UPDATE stock_test
SET stock_quantity = stock_quantity -2
WHERE product_id = 2;
""")
conn_b.commit()
show_both_stock('最終結果')

print('課題5-3')

cursor_a.execute("""
SELECT stock_quantity
FROM stock_test
WHERE product_id = 3;
""")
stock_a = cursor_a.fetchone()[0]
cursor_b.execute("""
SELECT stock_quantity
FROM stock_test
WHERE product_id = 3;
""")
stock_b = cursor_b.fetchone()[0]
if stock_a >= 1:
    cursor_a.execute("BEGIN;")
    cursor_a.execute("""
    UPDATE stock_test
    SET stock_quantity = ?
    WHERE product_id = 3;
    """, (stock_a - 1,))
    conn_a.commit()
    print('購入成功')
if stock_b >= 1:
    cursor_b.execute("BEGIN;")
    cursor_b.execute("""
    UPDATE stock_test
    SET stock_quantity = ?
    WHERE product_id = 3;
    """, (stock_b -1,))
    conn_b.commit()
    print('購入成功')
show_both_stock('最終結果')

print('課題5-4')

def purchase(target_cursor, product_id, quantity):
    if quantity <= 0:
        raise ValueError('購入数量は1以上にしてください')
    target_cursor.execute("""
    UPDATE stock_test
    SET stock_quantity = stock_quantity - ?
    WHERE product_id = ?
        AND stock_quantity >= ?
    """, (quantity, product_id, quantity))
    if target_cursor.rowcount != 1:
        raise ValueError('商品が存在しないか在庫不足です')

purchase_tests = [
    ('購入A', conn_a, cursor_a, 3, 1),
    ('購入B', conn_b, cursor_b, 3, 1),
    ('購入C', conn_a, cursor_a, 1, 4),
    ('購入D', conn_b, cursor_b, 1, 7),
    ('購入E', conn_a, cursor_a, 2, 0),
    ('購入F', conn_b, cursor_b, 99, 1)
]

reset_stock()

for title, target_conn, target_cursor, product_id, quantity in purchase_tests:
    print(title)
    try:
        target_cursor.execute("BEGIN;")
        purchase(target_cursor, product_id, quantity)
        target_conn.commit()
        print('購入成功')
    except sqlite3.Error as e:
        target_conn.rollback()
        print('データベースエラー:', e)
    except ValueError as e:
        print('業務上のエラー:', e)
        target_conn.rollback()

show_both_stock('最終結果')


print('\n課題6-1 AI生成コード')

def ai_transfer(from_id, to_id, amount):

    if amount < 0:
        raise ValueError('送金額が不正です')

    try:
        cursor.execute("BEGIN;")

        withdraw(from_id, amount)

        conn.commit()

        deposit(to_id, amount)

        conn.commit()

    except sqlite3.IntegrityError as e:
        print('エラー:', e)

    print('送金成功')


transfer_tests = [
    ('実験A', 1, 2, 10000),
    ('実験B', 1, 99, 20000),
    ('実験C', 99, 2, 15000),
    ('実験D', 3, 1, 50000),
    ('実験E', 1, 1, 10000),
    ('実験F', 1, 2, 0),
    ('実験G', 1, 2, -10000)
]

for title, from_id, to_id, amount in transfer_tests:

    print('\n', title)

    reset_accounts()

    try:
        ai_transfer(from_id, to_id, amount)

    except Exception as e:
        print('呼び出し元で捕捉:', e)

    show_accounts('処理終了後')

    # 次の実験に未確定の処理を持ち越さない
    if conn.in_transaction:
        conn.rollback()

print('課題6-2')

def fixed_transfer(from_id, to_id, amount):
    try:
        cursor.execute("BEGIN;")
        safe_transfer(from_id, to_id, amount)
        conn.commit()
        print('送金成功')
    except sqlite3.Error as e:
        print('失敗:', e)
        conn.rollback()
    except ValueError as e:
        print('失敗:', e)
        conn.rollback()

for title, from_id, to_id, amount in transfer_tests:
    print('\n', title)
    reset_accounts()
    fixed_transfer(from_id, to_id, amount)
    show_accounts('処理終了後')
    if conn.in_transaction:
        conn.rollback()

print('課題6-3')

print('\n課題6-3 AI生成コード')

def ai_purchase(target_conn, target_cursor,
                product_id, quantity):

    try:
        target_cursor.execute("BEGIN;")

        target_cursor.execute("""
        UPDATE stock_test
        SET stock_quantity = stock_quantity - ?
        WHERE product_id = ?
            AND stock_quantity >= ?;
        """, (quantity, product_id, quantity))

        target_conn.commit()

        print('購入成功')

    except sqlite3.IntegrityError as e:
        target_conn.rollback()
        print('購入失敗:', e)


stock_tests = [
    ('購入A', conn_a, cursor_a, 3, 1),
    ('購入B', conn_b, cursor_b, 3, 1),
    ('購入C', conn_a, cursor_a, 1, 4),
    ('購入D', conn_b, cursor_b, 1, 7),
    ('購入E', conn_a, cursor_a, 2, -3),
    ('購入F', conn_b, cursor_b, 2, 0),
    ('購入G', conn_a, cursor_a, 99, 1)
]

reset_stock()

for title, target_conn, target_cursor, product_id, quantity in stock_tests:

    print(title)

    ai_purchase(
        target_conn,
        target_cursor,
        product_id,
        quantity
    )

show_both_stock('修正前の最終結果')



print('課題6-4')

def fixed_purchase(target_conn, target_cursor,
                   product_id, quantity):
    try:
        target_cursor.execute("BEGIN;")
        purchase(target_cursor, product_id, quantity)
        target_conn.commit()
        print('購入成功')
    except sqlite3.Error as e:
        print('データベースエラー:', e)
        target_conn.rollback()
    except ValueError as e:
        print('業務上のエラー:', e)
        target_conn.rollback()

reset_stock()
for title, target_conn, target_cursor, product_id, quantity in stock_tests:
    print(title)
    fixed_purchase(target_conn, target_cursor, product_id, quantity)

show_both_stock('修正後の最終結果')


print('\n課題7 共通準備')

shop_conn = sqlite3.connect(':memory:')
shop_cursor = shop_conn.cursor()

shop_cursor.execute("PRAGMA foreign_keys = ON;")

# 商品テーブル
shop_cursor.execute("""
CREATE TABLE shop_products (
    product_id INTEGER PRIMARY KEY,
    name TEXT NOT NULL,
    price INTEGER NOT NULL CHECK(price >= 0),
    stock_quantity INTEGER NOT NULL
        CHECK(stock_quantity >= 0)
);
""")

# 注文テーブル
shop_cursor.execute("""
CREATE TABLE shop_orders (
    order_id INTEGER PRIMARY KEY,
    order_date TEXT NOT NULL
);
""")

# 注文明細テーブル
shop_cursor.execute("""
CREATE TABLE shop_order_items (
    order_id INTEGER NOT NULL,
    line_no INTEGER NOT NULL CHECK(line_no >= 1),
    product_id INTEGER NOT NULL,
    unit_price INTEGER NOT NULL CHECK(unit_price >= 0),
    quantity INTEGER NOT NULL CHECK(quantity >= 1),

    PRIMARY KEY(order_id, line_no),

    FOREIGN KEY(order_id)
        REFERENCES shop_orders(order_id)
        ON DELETE CASCADE,

    FOREIGN KEY(product_id)
        REFERENCES shop_products(product_id)
        ON DELETE RESTRICT
);
""")

# 決済テーブル
shop_cursor.execute("""
CREATE TABLE shop_payments (
    payment_id INTEGER PRIMARY KEY,
    order_id INTEGER NOT NULL UNIQUE,
    payment_amount INTEGER NOT NULL
        CHECK(payment_amount >= 0),

    FOREIGN KEY(order_id)
        REFERENCES shop_orders(order_id)
        ON DELETE RESTRICT
);
""")

# 商品データ
shop_cursor.execute("""
INSERT INTO shop_products
    (product_id, name, price, stock_quantity)
VALUES
    (1, 'コーヒー', 400, 10),
    (2, '紅茶', 350, 8),
    (3, 'ケーキ', 500, 5),
    (4, 'クッキー', 250, 3);
""")

shop_conn.commit()


def show_shop_status(title):

    print('\n', title)

    print('トランザクション中:',
          shop_conn.in_transaction)

    print('商品在庫')

    shop_cursor.execute("""
    SELECT product_id, name, stock_quantity
    FROM shop_products
    ORDER BY product_id;
    """)

    for row in shop_cursor.fetchall():
        print(row)

    print('注文件数・明細件数・決済件数')

    shop_cursor.execute("""
    SELECT
        (SELECT COUNT(*) FROM shop_orders),
        (SELECT COUNT(*) FROM shop_order_items),
        (SELECT COUNT(*) FROM shop_payments);
    """)

    print(shop_cursor.fetchone())


show_shop_status('初期状態')


def get_product_price(product_id):
    shop_cursor.execute("""
    SELECT price
    FROM shop_products
    WHERE product_id = ?
    """, (product_id,))
    row = shop_cursor.fetchone()
    if row is None:
        raise ValueError(f'商品ID{product_id}が存在しません')
    return row[0]

def reduce_stock(product_id, quantity):
    if quantity <= 0:
        raise ValueError('1以上で登録してください')
    shop_cursor.execute("""
    UPDATE shop_products
    SET stock_quantity = stock_quantity - ?
    WHERE product_id = ?
        AND stock_quantity >= ?
    """, (quantity, product_id, quantity))
    if shop_cursor.rowcount != 1:
        raise ValueError('在庫不足か商品が存在しません')


print('\n課題7-1')

try:
    shop_cursor.execute("BEGIN;")

    print(get_product_price(1))
    print(get_product_price(3))

    reduce_stock(1, 3)

    show_shop_status('在庫更新後')

    shop_conn.rollback()

except (sqlite3.Error, ValueError) as e:
    shop_conn.rollback()
    print('エラー:', e)

show_shop_status('実験終了後')

print('課題7-2')

def add_order_item(order_id, line_no, product_id, quantity):
    price = get_product_price(product_id)
    reduce_stock(product_id, quantity)
    shop_cursor.execute("""
    INSERT INTO shop_order_items
        (order_id, line_no, product_id, unit_price, quantity)
    VALUES
        (?, ?, ?, ?, ?)
    """, (order_id, line_no, product_id, price, quantity))
    sales = price * quantity
    return sales

print('\n課題7-2')

try:
    shop_cursor.execute("BEGIN;")

    shop_cursor.execute("""
    INSERT INTO shop_orders
        (order_id, order_date)
    VALUES (?, ?);
    """, (100, '2026-12-23'))

    sales1 = add_order_item(100, 1, 1, 2)
    sales2 = add_order_item(100, 2, 3, 1)

    print('明細1:', sales1)
    print('明細2:', sales2)
    print('合計:', sales1 + sales2)

    show_shop_status('明細登録後')

    shop_conn.rollback()

except (sqlite3.Error, ValueError) as e:
    shop_conn.rollback()
    print('エラー:', e)

show_shop_status('実験終了後')

print('課題7-3')

def process_order(order_id, order_date, items, payment_amount):
    try:
        shop_cursor.execute("BEGIN;")
        if not items:
            raise ValueError('商品リストが空です')
        shop_cursor.execute("""
        INSERT INTO shop_orders
            (order_id, order_date)
        VALUES
            (?, ?)
        """, (order_id, order_date))
        total_sales = 0
        for line_no, (product_id, quantity) in enumerate(items, start=1):
            sales = add_order_item(order_id, line_no, product_id, quantity)
            total_sales += sales
        print(payment_amount)
        print(total_sales)
        if total_sales != payment_amount:
            raise ValueError('注文合計金額と決済金額が一致しません')
        shop_cursor.execute("""
        INSERT INTO shop_payments
            (order_id, payment_amount)
        VALUES
            (?, ?)
        """, (order_id, payment_amount))
        shop_conn.commit()
        print('成功しました')
    except (sqlite3.Error, ValueError) as e:
        shop_conn.rollback()
        print('エラー:', e)

print('課題7-4')

order_tests = [
    ('注文A', 1, '2026-12-23',
     [(1, 2), (3, 1)], 1300),

    ('注文B', 2, '2026-12-23',
     [(2, 3), (4, 2)], 1550),

    ('注文C', 3, '2026-12-23',
     [(1, 2), (3, 10)], 5800),

    ('注文D', 4, '2026-12-23',
     [(1, 1), (99, 2)], 1000),

    ('注文E', 5, '2026-12-23',
     [(3, 2), (2, 1)], 1000),

    ('注文F', 6, '2026-12-23',
     [(1, 0)], 0),

    ('注文G', 1, '2026-12-23',
     [(2, 1)], 350),

    ('注文H', 7, '2026-12-23',
     [], 0),

    ('注文I', 8, '2026-12-23',
     [(1, 3), (4, 1)], 1450)
]

for title, order_id, order_date, items, payment_amount in order_tests:

    print('\n', title)

    process_order(
        order_id,
        order_date,
        items,
        payment_amount
    )

    show_shop_status('注文処理終了後')


#課題7-4成功、成功、失敗・在庫不足、失敗・存在しない商品、失敗・決済金額の不一致、購入数量が0、注文番号の重複、商品リストが空、成功

print('商品別集計')

shop_cursor.execute("""
SELECT
    p.product_id,
    p.name,
    p.stock_quantity,
    COALESCE(SUM(o.quantity), 0) AS total_quantity,
    COALESCE(SUM(o.unit_price * o.quantity), 0) AS total_sales
FROM shop_products AS p
LEFT JOIN shop_order_items AS o
    ON p.product_id = o.product_id
GROUP BY p.product_id;
""")
rows = shop_cursor.fetchall()
for row in rows:
    print(row)

print('注文別集計')

shop_cursor.execute("""
SELECT
    o.order_id AS order_id,
    o.order_date AS order_date,
    COUNT(oi.line_no) AS item_count,
    COALESCE(SUM(oi.quantity), 0) AS total_quantity,
    COALESCE(SUM(oi.unit_price * oi.quantity), 0) AS total_sales,
    COALESCE(p.payment_amount, 0) AS total_payments,
    COALESCE(p.payment_amount, 0) - COALESCE(SUM(oi.unit_price * oi.quantity), 0) AS difference,
    CASE 
        WHEN p.payment_id is NULL THEN '未決済'
        WHEN COALESCE(SUM(oi.unit_price * oi.quantity), 0)
            = COALESCE(p.payment_amount, 0) THEN '決済完了'
        WHEN COALESCE(SUM(oi.unit_price * oi.quantity), 0)
            > COALESCE(p.payment_amount, 0) THEN '未払いあり'
        ELSE '過払い'
    END AS payment_status
FROM shop_orders AS o
LEFT JOIN shop_order_items AS oi
    ON o.order_id = oi.order_id
LEFT JOIN shop_payments AS p
    ON o.order_id = p.order_id
GROUP BY o.order_id;
""")
rows = shop_cursor.fetchall()
for row in rows:
    print(row)

print('全体集計')

shop_cursor.execute("""
SELECT
    (SELECT COUNT(*) FROM shop_orders),
    (SELECT COUNT(*) FROM shop_order_items),
    (SELECT COUNT(*) FROM shop_payments),
    (SELECT SUM(quantity) FROM shop_order_items),
    (SELECT SUM(unit_price * quantity) FROM shop_order_items),
    (SELECT SUM(payment_amount) FROM shop_payments)
""")
print(shop_cursor.fetchone())






shop_conn.close()

conn_a.close()
conn_b.close()

conn.close()