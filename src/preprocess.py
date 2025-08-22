from __future__ import annotations
import pandas as pd
from pathlib import Path
from .config import cfg

def prepare_series(df: pd.DataFrame, date_col: str = 'date', value_col: str = 'sales', freq: str = 'D') -> pd.Series:
    df = df.copy()
    df[date_col] = pd.to_datetime(df[date_col])
    df = df.sort_values(date_col)
    df = df[[date_col, value_col]].dropna()

    # set index & resample to daily
    ts = df.set_index(date_col)[value_col].asfreq(freq)
    # fill small gaps by linear interpolation, then forward/back fill edges
    ts = ts.interpolate(limit_direction='both')
    return ts

def load_and_prepare() -> pd.Series:
    raw_path = Path(cfg.raw_file)
    if not raw_path.exists():
        raise FileNotFoundError(f"Raw data not found at {raw_path}. Run ingestion first.")
    df = pd.read_csv(raw_path)
    series = prepare_series(df, freq=cfg.freq)
    return series
