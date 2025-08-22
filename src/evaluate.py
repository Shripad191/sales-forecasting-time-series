from __future__ import annotations
import pandas as pd
import numpy as np
from sklearn.metrics import mean_absolute_error, mean_squared_error
from .config import cfg
from .models.arima_model import fit_arima, forecast_arima
from .models.prophet_model import fit_prophet, forecast_prophet

def mape(y_true, y_pred):
    y_true, y_pred = np.array(y_true), np.array(y_pred)
    nonzero = y_true != 0
    return (np.abs((y_true[nonzero] - y_pred[nonzero]) / y_true[nonzero]).mean()) * 100

def backtest_models(series: pd.Series) -> dict:
    horizon = min(cfg.backtest_horizon, max(7, int(len(series) * 0.2)))
    train = series.iloc[:-horizon]
    test = series.iloc[-horizon:]

    # ARIMA
    arima_fit = fit_arima(train)
    arima_fc = forecast_arima(arima_fit, horizon)
    arima_mae = mean_absolute_error(test, arima_fc)
    arima_rmse = mean_squared_error(test, arima_fc, squared=False)
    arima_mape = mape(test, arima_fc)

    # Prophet
    try:
        p_model = fit_prophet(train)
        prophet_fc = forecast_prophet(p_model, horizon)
        prophet_fc.index = test.index
        prophet_mae = mean_absolute_error(test, prophet_fc)
        prophet_rmse = mean_squared_error(test, prophet_fc, squared=False)
        prophet_mape = mape(test, prophet_fc)
    except Exception as e:
        # Prophet optional
        prophet_mae = prophet_rmse = prophet_mape = float('nan')

    return {
        'horizon': int(horizon),
        'arima': {'MAE': arima_mae, 'RMSE': arima_rmse, 'MAPE_%': arima_mape},
        'prophet': {'MAE': prophet_mae, 'RMSE': prophet_rmse, 'MAPE_%': prophet_mape},
    }
