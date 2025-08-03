# Algo-Trading System with ML & Automation

This project is a Python-based prototype of an algorithmic trading system. It automatically fetches stock data, applies a trading strategy, backtests the results, logs all trades to Google Sheets, and sends real-time alerts through Telegram.

## Features

- **Data Ingestion**: Fetches daily stock data for selected NIFTY 50 stocks using the `yfinance` library.
- **Trading Strategy**: Implements a trading strategy based on RSI and Simple Moving Averages (SMA).
- **Automated Backtesting**: Simulates the trading strategy over a 6-month period to calculate potential Profit & Loss (P&L) and Win Ratio.
- **Google Sheets Integration**: Automatically logs every simulated trade and a final performance summary to a Google Sheet.
- **ML-Powered Prediction**: Includes a simple Decision Tree model to predict next-day price movement based on technical indicators.
- **Telegram Alerts**: Sends real-time notifications for buy signals and script status updates.

## Project Structure

```
/
├── main.py               # Main script to run the entire analysis
├── config.py             # Stores API keys and configuration variables
├── data_handler.py       # Fetches stock data
├── strategy.py           # Contains the trading logic
├── backtester.py         # Simulates trades and calculates performance
├── ml_predictor.py       # Trains and evaluates the ML model
├── sheets_handler.py     # Handles all Google Sheets communication
├── telegram_alerter.py   # Handles all Telegram communication
├── requirements.txt      # Lists all project dependencies
└── credentials.json      # Google API service account key (DO NOT UPLOAD TO GITHUB)
```

## Setup and Installation

Follow these steps to set up the project on your local machine.

### 1. Prerequisites

- Python 3.10+
- A Google Cloud Platform account
- A Telegram account

### 2. Clone the Repository

```bash
git clone <your-github-repo-url>
cd algo-trading-project
```

### 3. Set Up Virtual Environment & Dependencies

```bash
# Create and activate a virtual environment
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate

# Install the required libraries
pip install -r requirements.txt
```

### 4. Configure API Credentials

- **Google Sheets**: Follow the `gspread` documentation to generate a `credentials.json` file and place it in the root project directory. Remember to share your Google Sheet with the `client_email` found inside this JSON file.
- **`config.py`**: Open the `config.py` file and add your personal API keys:
  - `TELEGRAM_BOT_TOKEN`: Your bot token from BotFather.
  - `TELEGRAM_CHAT_ID`: Your personal chat ID from Userinfobot.

## How to Run

Once the setup is complete, run the main script from the terminal:

```bash
python main.py
```
The script will then perform the analysis, print the results to the console, log data to Google Sheets, and send alerts to your Telegram account.

## Explanation

https://www.loom.com/share/b1d2ea956aa44fce9a4d769d12018cd7

https://www.loom.com/share/9f9f265890f741b593c9d3e1833465b8
