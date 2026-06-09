# bash-quote-bot

Sends a random bash.org-style quote from a local SQLite database to a Telegram chat.

## Setup

1. Install dependencies:
   ```
   pip install -r requirements.txt
   ```

2. Create a `.env` file:
   ```
   TELEGRAM_BOT_TOKEN=your_bot_token
   TELEGRAM_CHAT_ID=your_chat_id
   PROXY_URL=          # optional, e.g. http://proxy:8080
   PROXY_USERNAME=     # optional
   PROXY_PASSWORD=     # optional
   ```

3. Place `bash.db` (SQLite with a `quotes` table containing `id` and `text` columns) in the project root.

## Usage

```
python bash-quote.py
```
