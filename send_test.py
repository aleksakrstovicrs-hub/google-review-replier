import os
from dotenv import load_dotenv
import requests

load_dotenv()

token = os.environ["TELEGRAM_BOT_TOKEN"]
chat = os.environ["TELEGRAM_CHAT_ID"]

url = f"https://api.telegram.org/bot{token}/sendMessage"

response = requests.post(url, data={
    "chat_id": chat,
    "text": "Test from my reviews app",
})