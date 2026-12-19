import logging

import pandas as pd

from ingest import fetch_all

log = logging.getLogger("pipeline.extract")

def extract():
    rows = list(fetch_all())
    log.info("extracted %d rows from the API", len(rows))
    return pd.DataFrame(rows)