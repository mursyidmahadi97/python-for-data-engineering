import subprocess
import sys
import time

every = int(sys.argv[1]) if len(sys.argv) > 1 else 3600
runs = int(sys.argv[2]) if len(sys.argv) > 2 else 0
done = 0
while True:
    started = time.monotonic()
    result = subprocess.run(["./run_pipeline.sh"])
    done += 1
    print(f"run {done} exit code {result.returncode}", flush=True)
    if runs and done >= runs:
        break
    time.sleep(max(0, every - (time.monotonic() - started)))