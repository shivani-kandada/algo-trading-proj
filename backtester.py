# backtester.py
import pandas as pd

def run_backtest(df, stock_symbol):
    """Runs a simple backtest and returns a trade log and summary."""
    if df is None or 'signal' not in df.columns:
        return pd.DataFrame(), pd.DataFrame()

    buy_signals = df[df['signal'] == 'buy'].copy()

    if buy_signals.empty:
        print(f"No trades to backtest for {stock_symbol}.")
        return pd.DataFrame(), pd.DataFrame()

    buy_signals['Sell_Price'] = df['close'].shift(-10)
    buy_signals['Sell_Date'] = df.index.to_series().shift(-10)
    buy_signals.dropna(inplace=True)

    buy_signals['P&L'] = buy_signals['Sell_Price'] - buy_signals['close']

    # Prepare the log
    trade_log = buy_signals[['Sell_Date', 'close', 'Sell_Price', 'P&L']].reset_index()
    
    # --- THIS IS THE CORRECTED LINE ---
    # The date column from yfinance is named 'Date', not 'index'.
    trade_log.rename(columns={'Date': 'Buy_Date', 'close': 'Buy_Price'}, inplace=True)
    
    trade_log['Stock'] = stock_symbol
    
    trade_log = trade_log[['Stock', 'Buy_Date', 'Buy_Price', 'Sell_Date', 'Sell_Price', 'P&L']]

    # Prepare the summary
    total_pnl = trade_log['P&L'].sum()
    wins = trade_log[trade_log['P&L'] > 0]
    win_ratio = len(wins) / len(trade_log) if not trade_log.empty else 0
    summary = pd.DataFrame({'Stock': [stock_symbol], 'Total_P&L': [total_pnl], 'Win_Ratio': [win_ratio]})

    print(f"Backtest complete for {stock_symbol}. P&L: {total_pnl:.2f}, Win Ratio: {win_ratio:.2%}")
    return trade_log, summary