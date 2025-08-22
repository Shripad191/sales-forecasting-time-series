import pandas as pd
from src.preprocess import prepare_series

def test_prepare_series_handles_missing_and_sorting():
    df = pd.DataFrame({
        'date': pd.to_datetime(['2024-01-01','2024-01-03']),
        'sales': [100, 140]
    })
    series = prepare_series(df, date_col='date', value_col='sales', freq='D')
    assert series.index.is_monotonic_increasing
    # should fill 2024-01-02 by interpolation
    assert '2024-01-02' in series.index.astype(str)
    assert series.loc['2024-01-02'] == 120
