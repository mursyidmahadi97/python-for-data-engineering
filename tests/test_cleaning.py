import pandas as pd
import pytest

from cleaning import clean_orders

def make(**overrides):
    row = {"order_id": 1, "order_date": "2026-01-05", "city": "Lima",
           "product_id": "P01", "quantity": 2, "unit_price": 49.0}
    row.update(overrides)
    return pd.DataFrame([row])

def test_good_row_passes():
    good, bad = clean_orders(make())
    assert len(good) == 1 and len(bad) == 0

@pytest.mark.parametrize("field, value, reason", [
    ("quantity", None, "missing quantity"),
    ("quantity", -1, "quantity not positive"),
    ("city", "Paris", "unknown city"),
    ("order_date", "2026-13-01", "bad date"),
])
def test_bad_rows_are_rejected(field, value, reason):
    good, bad = clean_orders(make(**{field:value}))
    assert len(good) == 0
    assert bad["reason"].tolist() == [reason]

def test_missing_column_raises():
    with pytest.raises(ValueError, match="missing columns"):
        clean_orders(make().drop(columns="city"))