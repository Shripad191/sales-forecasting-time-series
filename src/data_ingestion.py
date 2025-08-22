from __future__ import annotations
import pandas as pd
from datetime import date
import numpy as np
from pathlib import Path
from .config import cfg
from .utils import get_logger

logger = get_logger()

def _generate_synthetic_value(last_value: float | None) -> float:
    base = 1000.0 if last_value is None else last_value
    trend = np.random.normal(0.5, 0.2)
    season = 20 * np.sin(len(np.random.random(7)))  # small wiggle
    noise = np.random.normal(0, 15.0)
    return max(0.0, base + trend + season + noise)

def ensure_today_observation():
    """Append a synthetic record for today if missing and configured.
    Replace this with real ingestion (API/DB) in production.
    """
    raw_path = Path(cfg.raw_file)
    raw_path.parent.mkdir(parents=True, exist_ok=True)

    if raw_path.exists():
        df = pd.read_csv(raw_path)
    else:
        df = pd.DataFrame(columns=['date', 'sales'])

    df['date'] = pd.to_datetime(df['date']).dt.date if not df.empty else df['date']

    today = date.today()
    if not df.empty and df['date'].max() == today:
        logger.info("Raw data already has today's observation. Skipping ingest.")
        return

    if cfg.ingest_synth_daily:
        last_val = None if df.empty else float(df.tail(1)['sales'].iloc[0])
        new_val = round(_generate_synthetic_value(last_val), 2)
        new_row = pd.DataFrame([{'date': today, 'sales': new_val}])
        df = pd.concat([df, new_row], ignore_index=True)
        df.to_csv(raw_path, index=False)
        logger.info(f"Appended synthetic observation for {today}: {new_val}")
    else:
        logger.info("Ingestion disabled by config. Provide data via RAW_DATA_FILE.")
