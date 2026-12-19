import requests

import ingest
from pipeline.load import load
from pipeline.transform import transform
from tests.test_cleaning import make

def test_load_is_idempotent(tmp_path):
    good, _ = transform(make())
    db = tmp_path / "test.db"
    assert load(good, db) == 1
    assert load(good, db) == 1

def test_retry_recovers(monkeypatch):
    monkeypatch.setattr(ingest.time, "sleep", lambda s: None)
    calls = []

    def flaky():
        calls.append(1)
        if len(calls) < 3:
            raise requests.ConnectionError("boom")
        return "ok"

    assert ingest.retry(flaky, attempts=4, base_delay=1) == "ok"
    assert len(calls) == 3