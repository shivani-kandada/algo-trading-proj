# main.py
import pandas as pd
import config
from data_handler import get_daily_data
from strategy import apply_strategy
from backtester import run_backtest
from sheets_handler import log_trades_to_sheet, log_summary_to_sheet
from ml_predictor import train_and_predict
from telegram_alerter import send_telegram_message 
def run_analysis():
    send_telegram_message("*Starting Algo-Trading Analysis...*")
    
    all_trades = pd.DataFrame()
    all_summaries = pd.DataFrame()

    for stock in config.STOCKS_TO_TRACK:
        print(f"\nAnalyzing {stock}...")
        stock_df = get_daily_data(stock)

        if stock_df is not None and not stock_df.empty:
            strategy_df = apply_strategy(stock_df.copy())
            
            # Check for the most recent signal to send an alert
            if not strategy_df[strategy_df['signal'] == 'buy'].empty:
                last_signal = strategy_df[strategy_df['signal'] == 'buy'].iloc[-1]
                alert_msg = f"🟢 *New Buy Signal for {stock}!* \nPrice: {last_signal['close']:.2f}"
                send_telegram_message(alert_msg)

            trade_log, summary = run_backtest(strategy_df, stock)
            train_and_predict(strategy_df, stock)
            
            if not trade_log.empty:
                all_trades = pd.concat([all_trades, trade_log], ignore_index=True)
            if not summary.empty:
                all_summaries = pd.concat([all_summaries, summary], ignore_index=True)

    if not all_trades.empty:
        log_trades_to_sheet("Algo Trading Log", all_trades)
    if not all_summaries.empty:
        log_summary_to_sheet("Algo Trading Log", all_summaries)

    send_telegram_message("*✅ Analysis Complete.*")

if __name__ == "__main__":
    run_analysis()