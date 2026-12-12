import os
import sqlite3
import requests
from dotenv import load_dotenv



load_dotenv()
token = os.environ["TELEGRAM_BOT_TOKEN"]
chat = os.environ["TELEGRAM_CHAT_ID"]

url = f"https://api.telegram.org/bot{token}/getUpdates"

def run_handle_taps():


    updates = requests.get(url, timeout=10).json()["result"]   # ask for news every round
    connection = sqlite3.connect("reviews.db")


    for update in updates:
        # --- KIND 1: someone tapped a button ---
        if "callback_query" in update:
            data = update["callback_query"]["data"]
            action, review_id = data.split(":")
            print("TAP:", data)

            if action == "approve":
                connection.execute(
                    "UPDATE reviews SET status = 'approved' WHERE id = ? AND status = 'sent'",
                    (review_id,),
                )
                popup = "Approved ✅"

            elif action == "edit":
                requests.post(
                    f"https://api.telegram.org/bot{token}/sendMessage",
                    json={
                        "chat_id": chat,
                        "text": f"{review_id}\nReply to this message with your corrected text.",
                        "reply_markup": {"force_reply": True},
                    },
                )
                popup = "Write your version ✏️"

            requests.post(
                f"https://api.telegram.org/bot{token}/answerCallbackQuery",
                json={
                    "callback_query_id": update["callback_query"]["id"],
                    "text": popup,
                },
            )

        # --- KIND 2: someone replied to a bot message ---
        elif "message" in update and "reply_to_message" in update["message"]:
            message = update["message"]
            new_text = message["text"]
            review_id = message["reply_to_message"]["text"].splitlines()[0]

            result = connection.execute(
                "UPDATE reviews SET draft_reply = ?, status = 'approved' WHERE id = ? AND status = 'sent'",
                (new_text, review_id),
            )
            print("REPLY FOR:", review_id, "| rows changed:", result.rowcount)


    if updates:
        last_id = updates[-1]["update_id"]
        requests.get(url, params={"offset": last_id + 1})

    connection.commit()
    connection.close()

        
if __name__ == "__main__":
    run_handle_taps()