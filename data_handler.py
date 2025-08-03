# data_handler.py
import yfinance as yf

def get_daily_data(symbol):
    """Fetches the last 6 months of daily stock data using yfinance."""
    try:
        # Fetch 6 months of data, interval is 1 day
        ticker = yf.Ticker(symbol)
        df = ticker.history(period="6mo", interval="1d")

        if df.empty:
            print(f"No data found for {symbol}. It may be a delisted or incorrect ticker.")
            return None
        
        # Rename columns to be lowercase for consistency
        df.rename(columns={"Open": "open", "High": "high", "Low": "low", "Close": "close", "Volume": "volume"}, inplace=True)

        print(f"Successfully fetched {len(df)} data points for {symbol}")
        return df
    except Exception as e:
        print(f"Error fetching data for {symbol}: {e}")
        return None