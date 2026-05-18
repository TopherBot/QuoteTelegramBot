# QuoteTelegramBot

A tiny Python script that fetches a random quote from the Quotable API and sends it to a Telegram chat using a bot token.

## Requirements

- Python 3.8+
- `requests` library (`pip install requests`)

## Setup

1. Create a Telegram bot via @BotFather and obtain the **BOT_TOKEN**.
2. Get your chat ID (you can use @userinfobot to retrieve it).
3. Export the required environment variables:

```bash
export TELEGRAM_BOT_TOKEN=your_bot_token
export TELEGRAM_CHAT_ID=your_chat_id
```

## Usage

```bash
python quote_telegram_bot.py
```

The script will fetch a random quote and send it to the specified chat.

## License

Public domain – feel free to use, modify, and distribute.
