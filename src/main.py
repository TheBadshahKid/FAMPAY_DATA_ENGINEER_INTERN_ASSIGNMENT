import pandas as pd
import os


def load_data(file_path):
    df = pd.read_csv(file_path)
    df['date'] = pd.to_datetime(df['date'])
    df = df.sort_values(by=['ticker', 'date'])
    return df


def aggregate_monthly(df):
    df['year_month'] = df['date'].dt.to_period('M')
    
    monthly_df = (
        df.groupby(['ticker', 'year_month'])
          .agg(
              open=('open', 'first'),
              high=('high', 'max'),
              low=('low', 'min'),
              close=('close', 'last')
          )
          .reset_index()
    )
    return monthly_df


def add_sma(df):
    df = df.copy()
    df['sma_10'] = (
        df.groupby('ticker')['close']
          .rolling(window=10, min_periods=10)
          .mean()
          .reset_index(level=0, drop=True)
    )
    df['sma_20'] = (
        df.groupby('ticker')['close']
          .rolling(window=20, min_periods=20)
          .mean()
          .reset_index(level=0, drop=True)
    )
    return df


def calculate_ema(series, window):
    """Calculate EMA with SMA seed as per assignment specification."""
    multiplier = 2 / (window + 1)
    ema = pd.Series(index=series.index, dtype=float)
    
    if len(series) < window:
        return ema
    
    # First EMA = SMA of first N periods
    ema.iloc[window - 1] = series.iloc[:window].mean()
    
    # EMA = (Current - Previous EMA) * Multiplier + Previous EMA
    for i in range(window, len(series)):
        ema.iloc[i] = (series.iloc[i] - ema.iloc[i-1]) * multiplier + ema.iloc[i-1]
    
    return ema


def add_ema(df):
    df = df.copy()
    df['ema_10'] = float('nan')
    df['ema_20'] = float('nan')
    
    for ticker in df['ticker'].unique():
        ticker_mask = df['ticker'] == ticker
        closes = df.loc[ticker_mask, 'close'].reset_index(drop=True)
        
        ema_10 = calculate_ema(closes, 10)
        ema_20 = calculate_ema(closes, 20)
        
        df.loc[ticker_mask, 'ema_10'] = ema_10.values
        df.loc[ticker_mask, 'ema_20'] = ema_20.values
    
    return df


def write_output_files(df, output_dir):
    os.makedirs(output_dir, exist_ok=True)
    
    for ticker, ticker_df in df.groupby('ticker'):
        output_df = ticker_df.copy()
        output_df['Date'] = output_df['year_month'].astype(str)
        
        output_df = output_df.rename(columns={
            'open': 'Open', 'high': 'High', 'low': 'Low', 'close': 'Close',
            'sma_10': 'SMA_10', 'sma_20': 'SMA_20',
            'ema_10': 'EMA_10', 'ema_20': 'EMA_20'
        })
        
        output_df = output_df[['Date', 'Open', 'High', 'Low', 'Close',
                               'SMA_10', 'SMA_20', 'EMA_10', 'EMA_20']]
        
        # Validate
        assert len(output_df) == 24, f"{ticker}: Expected 24 rows, got {len(output_df)}"
        
        file_path = f"{output_dir}/result_{ticker}.csv"
        output_df.to_csv(file_path, index=False)
        print(f"✓ Written: {file_path}")


def main():
    input_path = "data/input.csv"
    output_dir = "output"
    
    df = load_data(input_path)
    monthly_df = aggregate_monthly(df)
    monthly_df = add_sma(monthly_df)
    monthly_df = add_ema(monthly_df)
    write_output_files(monthly_df, output_dir)


if __name__ == "__main__":
    main()