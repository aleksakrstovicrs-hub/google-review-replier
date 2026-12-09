import os
import sqlite3
import requests
from dotenv import load_dotenv

load_dotenv()
token = os.environ["TELEGRAM_BOT_TOKEN"]

url = f"https://api.telegram.org/bot{token}/getUpdates"
updates = requests.get(url).json()["result"]

connection = sqlite3.connect("reviews.db")

for update in updates:
    if "callback_query" in update:          # only button taps, skip normal chat messages
        data = update["callback_query"]["data"]
        action, review_id = data.split(":")

        if action == "approve":
            connection.execute(
                "UPDATE reviews SET status = 'approved' WHERE id = ? AND status = 'sent'",
                (review_id,)
            )
            requests.post(
                f"https://api.telegram.org/bot{token}/answerCallbackQuery",
                json={
                    "callback_query_id": update["callback_query"]["id"],
                    "text": "Approved ✅",
                },
            )
connection.commit()
connection.close()