from __future__ import annotations
import warnings
import pandas as pd

# Prophet import can be heavy; keep inside function scope to avoid import unless needed

def fit_prophet(y: pd.Series):
    from prophet import Prophet
    df = y.reset_index()
    df.columns = ['ds', 'y']
    m = Prophet(daily_seasonality=True, weekly_seasonality=True, yearly_seasonality=True)
    with warnings.catch_warnings():
        warnings.simplefilter("ignore")
        m.fit(df)
    return m

def forecast_prophet(model, horizon: int) -> pd.Series:
    import pandas as pd
    future = model.make_future_dataframe(periods=horizon, freq='D', include_history=False)
    forecast = model.predict(future)
    out = pd.Series(forecast['yhat'].values, index=future['ds'])
    return out
