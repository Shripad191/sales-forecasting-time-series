from __future__ import annotations
import os
from dataclasses import dataclass
from dotenv import load_dotenv

load_dotenv()

@dataclass(frozen=True)
class Config:
    data_dir: str = os.getenv('DATA_DIR', './data')
    raw_file: str = os.getenv('RAW_DATA_FILE', './data/raw/sales.csv')
    processed_dir: str = os.getenv('PROCESSED_DIR', './data/processed')
    forecasts_dir: str = os.getenv('FORECASTS_DIR', './data/forecasts')
    ingest_synth_daily: bool = os.getenv('INGEST_SYNTHETIC_DAILY', 'true').lower() == 'true'
    forecast_horizon: int = int(os.getenv('FORECAST_HORIZON', '14'))
    backtest_horizon: int = int(os.getenv('BACKTEST_HORIZON', '30'))
    freq: str = os.getenv('FREQ', 'D')

cfg = Config()

# Ensure dirs exist
os.makedirs(cfg.data_dir, exist_ok=True)
for d in (cfg.processed_dir, cfg.forecasts_dir, os.path.dirname(cfg.raw_file)):
    os.makedirs(d, exist_ok=True)
