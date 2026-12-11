import os
import requests
import sqlite3
from dotenv import load_dotenv

load_dotenv()

def run_send_draft():
    
    connection = sqlite3.connect("reviews.db")
    connection.row_factory = sqlite3.Row
    rows = connection.execute('''SELECT id, text, draft_reply FROM reviews WHERE status = 'drafted' ''').fetchall()

    token = os.environ["TELEGRAM_BOT_TOKEN"]
    chat = os.environ["TELEGRAM_CHAT_ID"]
    url = f"https://api.telegram.org/bot{token}/sendMessage"

    for review in rows:
        buttons = {
            "inline_keyboard": [[
                {"text": "✅ Odobri", "callback_data": f"approve:{review['id']}"},
                {"text": "✏️ Ispravi", "callback_data": f"edit:{review['id']}"},
                ]]
        }
        respond = requests.post(url, json={
            "chat_id": chat,
            "text": f"Review: {review['text']}\n\nDraft: {review['draft_reply']}",
            "reply_markup": buttons,
        })
    
        connection.execute('''UPDATE reviews SET status = 'sent' WHERE id = ?''', (review["id"],))
    
    connection.commit()
    connection.close()
    
if __name__ == "__main__":
    run_send_draft()