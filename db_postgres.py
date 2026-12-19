import psycopg
import pandas as pd

orders = pd.read_parquet("data/orders_clean.parquet")

with psycopg.connect("dbname=shop") as con:
    con.execute("""
        CREATE TABLE IF NOT EXISTS orders (
            order_id INTEGER PRIMARY KEY,
            order_date DATE NOT NULL,
            city TEXT NOT NULL,
            product_id TEXT NOT NULL,
            quantity INTEGER NOT NULL CHECK (quantity > 0),
            unit_price NUMERIC(10, 2) NOT NULL
        )""")
    con.execute("CREATE TEMP TABLE staging (LIKE orders)")
    with con.cursor().copy("COPY staging FROM STDIN") as copy:
        for row in orders.itertuples(index=False):
            copy.write_row(row)
    result = con.execute("""
        INSERT INTO orders SELECT * FROM staging
        ON CONFLICT (order_id) DO UPDATE SET
            quantity = EXCLUDED.quantity, unit_price = EXCLUDED.unit_price
    """)
    print("rows upserted:", result.rowcount)
    for city, revenue in con.execute(
        "SELECT city, SUM(quantity * unit_price) FROM orders "
        "GROUP BY city ORDER BY 2 DESC"
    ):
        print(f"{city:8} {revenue:>12,.2f}")