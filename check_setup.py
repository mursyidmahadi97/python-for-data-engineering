import sys
from importlib.metadata import version

print("Python", sys.version.split()[0])
for pkg in ["pandas", "polars", "pyarrow", "requests", "psycopg", "pytest", "pyspark"]:
    print(f"{pkg:10} {version(pkg)}")