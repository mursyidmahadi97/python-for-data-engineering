import json
import logging
import os
import time
import tomllib
from pathlib import Path

import requests

log = logging.getLogger("ingest")

with open("config.toml", "rb") as f:
    CONFIG = tomllib.load(f)
BASE_URL = os.environ.get("API_URL", CONFIG["api"]["base_url"])

def retry (func, attempts, base_delay):
    for attempt in range(1, attempts + 1):
        try:
            return func()
        except (requests.ConnectionError, requests.HTTPError) as e:
            if attempt == attempts:
                raise
            delay = base_delay * 2 ** (attempt - 1)
            log.warning("attempt %d failed: %s; retrying in %.1fs", attempt, e, delay)
            time.sleep(delay)

def fetch_page(page, page_size=250):
    r = requests.get(f"{BASE_URL}/orders",
                     params={"page": page, "page_size": page_size},
                     timeout=CONFIG["api"]["timeout"])
    r.raise_for_status()
    return r.json()

def fetch_all():
    page, pages = 1, 1
    size = CONFIG["api"]["page_size"]
    while page <= pages:
        body = retry(lambda: fetch_page(page, size), **CONFIG["retry"])
        pages = body["pages"]
        log.info("page %d/%d: %d rows", page, pages, len(body["data"]))
        yield from body["data"]
        page += 1

if __name__ == "__main__":
    logging.basicConfig(level=logging.INFO,
                        format="%(asctime)s %(levelname)s %(name)s: %(message)s")
    out = Path(CONFIG["output"]["path"])
    out.parent.mkdir(parents=True, exist_ok=True)
    rows = list(fetch_all())
    with open(out, "w") as f:
        for row in rows:
            f.write(json.dumps(row) + "\n")
    log.info("saved %d rows to %s", len(rows), out)