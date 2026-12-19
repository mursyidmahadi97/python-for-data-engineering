import argparse
import logging
import time

from pipeline.extract import extract
from pipeline.load import load
from pipeline.transform import transform

log = logging.getLogger("pipeline")

def main():
    parser = argparse.ArgumentParser(description="Orders ETL pipeline")
    parser.add_argument("--db", default="data/warehouse.db")
    parser.add_argument("--rejected", default="data/api/rejected.csv")
    args = parser.parse_args()
    logging.basicConfig(level=logging.INFO,
                        format="%(asctime)s %(levelname)s %(name)s: %(message)s")
    start = time.perf_counter()
    raw = extract()
    good, bad = transform(raw)
    bad.to_csv(args.rejected, index =False)
    load(good, args.db)
    log.info("pipeline finished in %.lfs", time.perf_counter() - start)

if __name__ == "__main__":
    main()