# telegram_alerter.py
import requests
import config

def send_telegram_message(message):
    """Sends a message to your Telegram account via your bot."""
    token = config.TELEGRAM_BOT_TOKEN
    chat_id = config.TELEGRAM_CHAT_ID

    if not token or not chat_id:
        print("Telegram token or chat ID is missing from config.py.")
        return

    url = f"https://api.telegram.org/bot{token}/sendMessage"
    params = {'chat_id': chat_id, 'text': message, 'parse_mode': 'Markdown'}
    
    try:
        response = requests.get(url, params=params)
        response.raise_for_status()
        print("Telegram alert sent.")
    except requests.exceptions.RequestException as e:
        print(f"Failed to send Telegram alert: {e}")