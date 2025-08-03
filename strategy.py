# strategy.py
import pandas as pd
import pandas_ta as ta

def apply_strategy(df):
    """Applies a simple RSI strategy but calculates all indicators for ML."""
    if df is None or len(df) < 50:
        print("Not enough data to apply strategy.")
        return df

    # --- Calculate ALL indicators ---
    # The ML model needs them, so we make sure these are active.
    df.ta.rsi(length=14, append=True)
    df.ta.sma(length=20, append=True)
    df.ta.sma(length=50, append=True)

    # --- Simple Buy Signal ---
    # We still use the simple signal to ensure trades are generated.
    df['signal'] = 'hold'
    df.loc[df['RSI_14'] < 35, 'signal'] = 'buy'

    print("Simple test strategy applied. Signals generated.")
    return df