# sheets_handler.py
import gspread
from oauth2client.service_account import ServiceAccountCredentials
import pandas as pd
from config import GOOGLE_SHEETS_CREDENTIALS

# Set up the scope and credentials
scope = ["https://spreadsheets.google.com/feeds", 'https://www.googleapis.com/auth/spreadsheets',
         "https://www.googleapis.com/auth/drive.file", "https://www.googleapis.com/auth/drive"]
creds = ServiceAccountCredentials.from_json_keyfile_name(GOOGLE_SHEETS_CREDENTIALS, scope)
client = gspread.authorize(creds)

def log_trades_to_sheet(sheet_name, trade_log_df):
    """Logs a DataFrame of trades to a specific worksheet."""
    sheet = client.open(sheet_name).worksheet("Trade Log")
    sheet.clear()
    
    # Convert datetimes to strings so gspread can handle them easily
    trade_log_df['Buy_Date'] = trade_log_df['Buy_Date'].dt.strftime('%Y-%m-%d')
    trade_log_df['Sell_Date'] = trade_log_df['Sell_Date'].dt.strftime('%Y-%m-%d')
    
    data_to_log = [trade_log_df.columns.values.tolist()] + trade_log_df.values.tolist()
    
    sheet.update(data_to_log)
    print(f"Successfully logged {len(trade_log_df)} trades to '{sheet_name} - Trade Log'.")

def log_summary_to_sheet(sheet_name, summary_df):
    """Logs a summary DataFrame to a specific worksheet."""
    sheet = client.open(sheet_name).worksheet("Summary")
    sheet.clear()
    
    data_to_log = [summary_df.columns.values.tolist()] + summary_df.values.tolist()

    sheet.update(data_to_log)
    print(f"Successfully logged summary to '{sheet_name} - Summary'.")
    