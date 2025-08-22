#!/usr/bin/env bash
set -euo pipefail

# Resolve project root (script may be called from cron)
SCRIPT_DIR="$( cd -- "$( dirname -- "${BASH_SOURCE[0]}" )" &> /dev/null && pwd )"
PROJECT_ROOT="$(dirname "$SCRIPT_DIR")"
cd "$PROJECT_ROOT"

# Load env if present
if [ -f .env ]; then
  set -a; source .env; set +a
fi

echo "[PIPELINE] Starting at $(date)"

python - <<'PY'
from src.data_ingestion import ensure_today_observation
from src.preprocess import load_and_prepare
from src.evaluate import backtest_models
from src.forecast import train_and_forecast

# 1) Ingest new data for today if configured
ensure_today_observation()

# 2) Load & preprocess
series = load_and_prepare()

# 3) Backtest (reports metrics)
metrics = backtest_models(series)
print("[METRICS]", metrics)

# 4) Train on full data & produce forecast artifacts
train_and_forecast(series)
PY

echo "[PIPELINE] Done at $(date)"
