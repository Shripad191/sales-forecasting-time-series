from __future__ import annotations
from pathlib import Path
import matplotlib.pyplot as plt
import pandas as pd
from .config import cfg
from .utils import get_logger, timestamped_path
from .models.arima_model import fit_arima, forecast_arima
from .models.prophet_model import fit_prophet, forecast_prophet

logger = get_logger()

def _save_plot(history: pd.Series, forecasts: dict[str, pd.Series], out_path: Path):
    plt.figure(figsize=(12, 5))
    history.plot(label='History')
    for name, fc in forecasts.items():
        fc.plot(label=f'{name} forecast')
    plt.legend()
    plt.title('Sales Forecasts')
    plt.tight_layout()
    plt.savefig(out_path)
    plt.close()

def train_and_forecast(series: pd.Series):
    horizon = cfg.forecast_horizon

    # ARIMA
    arima_fit = fit_arima(series)
    arima_fc = forecast_arima(arima_fit, horizon)

    # Prophet (best-effort)
    prophet_fc = None
    try:
        p_model = fit_prophet(series)
        prophet_fc = forecast_prophet(p_model, horizon)
    except Exception as e:
        logger.warning(f"Prophet unavailable or failed: {e}")

    # Save artifacts
    out_dir = Path(cfg.forecasts_dir)
    out_dir.mkdir(parents=True, exist_ok=True)

    # Combined CSV
    df = pd.DataFrame({'arima': arima_fc})
    if prophet_fc is not None:
        df['prophet'] = prophet_fc
    csv_path = timestamped_path(out_dir, 'forecast', 'csv')
    df.to_csv(csv_path)
    logger.info(f"Saved forecasts CSV → {csv_path}")

    # Plot
    plot_path = timestamped_path(out_dir, 'forecast_plot', 'png')
    fc_dict = {'ARIMA': arima_fc}
    if prophet_fc is not None:
        fc_dict['Prophet'] = prophet_fc
    _save_plot(series, fc_dict, plot_path)
    logger.info(f"Saved plot → {plot_path}")
