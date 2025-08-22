import pandas as pd
from datetime import timedelta
from src.models.arima_model import select_arima_order

def test_arima_order_selection_runs():
    # simple seasonal-like series
    dates = pd.date_range('2024-01-01', periods=60, freq='D')
    y = pd.Series(100 + (dates.day % 7) * 5, index=dates)
    order = select_arima_order(y, max_p=2, max_d=1, max_q=2)
    assert isinstance(order, tuple) and len(order) == 3
