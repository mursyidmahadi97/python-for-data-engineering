import logging
import sqlite3

log = logging.getLogger("pipeline.load")

SCHEMA = """
CREATE TABLE IF NOT EXISTS api_orders (
    order_id INTEGER PRIMARY KEY, order_date TEXT, city TEXT,
    product_id TEXT, quantity INTEGER, unit_price REAL, revenue REAL
)"""

def load(df, db_path):
    cols = ["order_id", "order_date", "city", "product_id",
            "quantity", "unit_price", "revenue"]
    rows = list(df[cols].itertuples(index=False, name=None))
    with sqlite3.connect(db_path) as con:
        con.execute(SCHEMA)
        con.executemany("INSERT OR REPLACE INTO api_orders "
                        "VALUES (?, ?, ?, ?, ?, ?, ?)", rows)
        total = con.execute("SELECT COUNT(*) FROM api_orders").fetchone()[0]
    log.info("loaded %d rows; table now has %d rows", len(rows), total)
    return total