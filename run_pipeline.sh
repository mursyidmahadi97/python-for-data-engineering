#!/bin/bash
set -euo pipefail
cd "$(dirname "$0")"
export TZ=UTC
mkdir -p logs
exec 9> logs/pipeline.lock
if ! flock -n 9; then
    echo "$(date -u +%FT%TZ) another run is still going, skipping" >> logs/cron.log
    exit 0
fi
echo "$(date -u +%FT%TZ) run started" >> logs/cron.log
.venv/bin/python -m pipeline.run >> logs/pipeline.log 2>&1
echo "$(date -u +%FT%TZ) run finished OK" >> logs/cron.log