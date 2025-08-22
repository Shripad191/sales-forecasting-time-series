# Sales Forecasting with Time Series (ARIMA & Prophet)

End-to-end, production-ready project using **Statsmodels (ARIMA)** and **Prophet** to forecast daily sales. Includes:

- Data ingestion (daily) via cron
- Preprocessing & feature hygiene
- Model training (ARIMA grid / Prophet)
- Backtesting & metrics (MAPE, MAE, RMSE)
- Forecast generation & plots
- CI with GitHub Actions

> ⚠️ Accuracy depends on your data; the code reports metrics transparently rather than claiming a fixed %.

## 1. Quickstart

```bash
# 1) Clone and enter the repo
git clone https://github.com/<your-username>/sales-forecasting-time-series.git
cd sales-forecasting-time-series

# 2) Create virtual environment (Python 3.10+ recommended)
python -m venv .venv
source .venv/bin/activate  # Windows: .venv\Scripts\activate

# 3) Install dependencies
python -m pip install --upgrade pip
pip install -r requirements.txt

# 4) (Optional) Install CmdStan toolchain for Prophet if needed
bash scripts/install_cmdstan.sh  # takes a few minutes the first time

# 5) Copy environment variables and adjust as needed
cp .env.example .env

# 6) Run end-to-end pipeline
bash scripts/run_pipeline.sh

# 7) Check outputs
ls data/forecasts
```

## 2. Daily Automation with Cron

Edit crontab:

```bash
crontab -e
```

Add (runs daily at 06:05 India Standard Time):

```cron
# Run pipeline daily @ 06:05 IST
5 6 * * * bash $(pwd)/scripts/run_pipeline.sh >> $(pwd)/data/forecasts/cron.log 2>&1
```

> Ensure paths are absolute if cron runs from a different working dir.

## 3. Pushing to GitHub

```bash
git init
git add .
git commit -m "Initial commit: ARIMA + Prophet sales forecasting"
git branch -M main
# Create repo on GitHub (via UI) then add remote:
git remote add origin https://github.com/<your-username>/sales-forecasting-time-series.git
git push -u origin main
```

## 4. Project Layout

See the repository tree in this README or open any file block in the code view here.

## 5. Notes

- Prophet may require a one-time build of CmdStan; the helper script is provided.
- Sample data (`data/raw/sales.csv`) is synthetic for demo. Replace with your real data.

## 6. License

MIT
