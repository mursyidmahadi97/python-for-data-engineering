import logging

from cleaning import clean_orders

log = logging.getLogger("pipeline.transform")

def transform(raw):
    good, bad = clean_orders(raw)
    log.info("transform: %d good, %d rejected", len(good), len(bad))
    good = good.assign(revenue=good["quantity"] * good["unit_price"],
                       order_date=good["order_date"].dt.strftime("%Y-%m-%d"))
    return good, bad