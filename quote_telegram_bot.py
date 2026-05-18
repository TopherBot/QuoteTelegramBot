import os
import sys
import json
import urllib.parse
import requests

# Configuration: read from environment variables
BOT_TOKEN = os.getenv('TELEGRAM_BOT_TOKEN')
CHAT_ID = os.getenv('TELEGRAM_CHAT_ID')

if not BOT_TOKEN or not CHAT_ID:
    sys.stderr.write('Error: TELEGRAM_BOT_TOKEN and TELEGRAM_CHAT_ID must be set in the environment.\n')
    sys.exit(1)

QUOTABLE_URL = 'https://api.quotable.io/random'
TELEGRAM_API_URL = f'https://api.telegram.org/bot{BOT_TOKEN}/sendMessage'

def fetch_random_quote():
    """Retrieve a random quote from the Quotable API."""
    try:
        resp = requests.get(QUOTABLE_URL, timeout=10)
        resp.raise_for_status()
        data = resp.json()
        return f"\"{data['content']}\" — {data['author']}"
    except Exception as e:
        sys.stderr.write(f'Failed to fetch quote: {e}\n')
        sys.exit(1)

def send_message_to_telegram(text):
    """Send the given text to the configured Telegram chat."""
    payload = {
        'chat_id': CHAT_ID,
        'text': text,
        'parse_mode': 'HTML'
    }
    try:
        resp = requests.post(TELEGRAM_API_URL, data=payload, timeout=10)
        resp.raise_for_status()
        result = resp.json()
        if not result.get('ok'):
            raise RuntimeError(result)
    except Exception as e:
        sys.stderr.write(f'Failed to send Telegram message: {e}\n')
        sys.exit(1)

def main():
    quote = fetch_random_quote()
    send_message_to_telegram(quote)
    print('Quote sent to Telegram successfully.')

if __name__ == '__main__':
    main()
