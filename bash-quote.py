import os
import re
import html
import sqlite3
import requests
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

BOT_TOKEN = os.getenv("TELEGRAM_BOT_TOKEN")
CHAT_ID = os.getenv("TELEGRAM_CHAT_ID")
PROXY_URL = os.getenv("PROXY_URL")
PROXY_USERNAME = os.getenv("PROXY_USERNAME")
PROXY_PASSWORD = os.getenv("PROXY_PASSWORD")

def send_telegram_message(token: str, chat_id: str, text: str):
    url = f"https://api.telegram.org/bot{token}/sendMessage"

    payload = {
        "chat_id": chat_id,
        "text": text
    }

    proxies = None

    if PROXY_URL:
        if PROXY_USERNAME and PROXY_PASSWORD:
            # inject credentials into proxy URL
            # https://user:pass@host:port
            scheme, rest = PROXY_URL.split("://", 1)
            proxy_with_auth = f"{scheme}://{PROXY_USERNAME}:{PROXY_PASSWORD}@{rest}"
        else:
            proxy_with_auth = PROXY_URL

        proxies = {
            "http": proxy_with_auth,
            "https": proxy_with_auth
        }

    response = requests.post(
        url,
        json=payload,
        proxies=proxies,
        timeout=10
    )

    response.raise_for_status()



def clean_html(text: str) -> str:
    text = re.sub(r"<br\s*/?>", "\n", text, flags=re.IGNORECASE)
    text = re.sub(r"</?p\s*/?>", "\n", text, flags=re.IGNORECASE)
    text = html.unescape(text)
    return text.strip()

def main():
    db_path = os.path.join(os.path.dirname(__file__), "bash.db")
    conn = sqlite3.connect(db_path)
    cursor = conn.cursor()
    cursor.execute("SELECT text FROM quotes ORDER BY RANDOM() LIMIT 1")
    row = cursor.fetchone()
    conn.close()
    if row:
        send_telegram_message(BOT_TOKEN, CHAT_ID, clean_html(row[0]))

if __name__ == "__main__":
    main()
