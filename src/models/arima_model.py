from __future__ import annotations
import itertools
import numpy as np
import pandas as pd
from statsmodels.tsa.arima.model import ARIMA

def select_arima_order(y: pd.Series, max_p: int = 3, max_d: int = 2, max_q: int = 3) -> tuple[int, int, int]:
    best_aic = np.inf
    best_order = (1, 0, 0)
    y = y.astype(float)
    for p, d, q in itertools.product(range(max_p + 1), range(max_d + 1), range(max_q + 1)):
        if p == d == q == 0:
            continue
        try:
            model = ARIMA(y, order=(p, d, q))
            res = model.fit()
            if res.aic < best_aic:
                best_aic = res.aic
                best_order = (p, d, q)
        except Exception:
            continue
    return best_order

def fit_arima(y: pd.Series, order: tuple[int, int, int] | None = None):
    if order is None:
        order = select_arima_order(y)
    model = ARIMA(y.astype(float), order=order)
    res = model.fit()
    return res

def forecast_arima(fitted, horizon: int) -> pd.Series:
    fc = fitted.forecast(steps=horizon)
    fc.index = pd.date_range(start=fitted.data.row_labels[-1] + pd.Timedelta(days=1), periods=horizon, freq='D')
    return fc
