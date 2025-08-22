from __future__ import annotations
import logging
from pathlib import Path
from datetime import datetime

_logger = None

def get_logger(name: str = 'sf'):  # sales-forecasting
    global _logger
    if _logger:
        return _logger
    logger = logging.getLogger(name)
    logger.setLevel(logging.INFO)
    ch = logging.StreamHandler()
    ch.setLevel(logging.INFO)
    fmt = logging.Formatter('[%(asctime)s] [%(levelname)s] %(message)s')
    ch.setFormatter(fmt)
    logger.addHandler(ch)
    _logger = logger
    return logger


def timestamped_path(root: str | Path, stem: str, ext: str = 'csv') -> Path:
    root = Path(root)
    ts = datetime.now().strftime('%Y%m%d_%H%M%S')
    return root / f"{stem}_{ts}.{ext}"
