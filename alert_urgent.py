import sqlite3
import requests
import os
from dotenv import load_dotenv
from triage import is_urgent

load_dotenv()

chat = os.environ["TELEGRAM_CHAT_ID"]
token = os.environ["TELEGRAM_BOT_TOKEN"]
url = f"https://api.telegram.org/bot{token}/sendMessage"



def run_urgent_alert():
    connection = sqlite3.connect("reviews.db")
    connection.row_factory = sqlite3.Row
    rows = connection.execute("SELECT id, reviewer_name, rating, text FROM reviews WHERE status = 'urgent'").fetchall()
    
    for row in rows:
            text = f"⚠️ HITNO: {row['rating']}★ recenzija od {row['reviewer_name']}\n\n\"{row['text']}\"\n\nMolimo odgovorite lično na Google-u."

            requests.post(url, json={
                "chat_id": chat,
                "text": text,
        })

            connection.execute(
                "UPDATE reviews SET status = 'urgent_notified' WHERE id = ?",
                (row["id"],),
        )
    connection.commit()
    connection.close()
    
if __name__ == "__main__":
    run_urgent_alert()