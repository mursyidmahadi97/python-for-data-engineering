import json
from pathlib import Path

import requests

BASE_URL = "http://localhost:8000"

def fetch_page(page, page_size=250):
    r = requests.get(f"{BASE_URL}/orders",
                     params={"page": page, "page_size": page_size}, timeout=10)
    r.raise_for_status()
    return r.json()

def fetch_all():
    page, pages = 1, 1
    while page <= pages:
        body = fetch_page(page)
        pages = body["pages"]
        print(f"page {page}/{pages}: {len(body['data'])} rows")
        yield from body["data"]
        page += 1

if __name__ == "__main__":
    out = Path("data/api/orders.jsonl")
    out.parent.mkdir(parents=True, exist_ok=True)
    rows = list(fetch_all())
    with open(out, "w") as f:
        for row in rows:
            f.write(json.dumps(row) + "\n")
    print(f"Saved {len(rows)} rows to {out}")