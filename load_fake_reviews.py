import os
import sqlite3
from dotenv import load_dotenv
from fake_reviews import FAKE_REVIEWS
from google_reviews import fetch_google_reviews

load_dotenv()


def run_loading():
    source = os.environ.get("REVIEW_SOURCE", "fake")

    if source == "google":
        reviews = fetch_google_reviews()
    else:
        reviews = FAKE_REVIEWS

    connection = sqlite3.connect("reviews.db")
    for review in reviews:
        connection.execute(
            "INSERT OR IGNORE INTO reviews (id, reviewer_name, rating, text, created_at, status) VALUES (?, ?, ?, ?, ?, ?)",
            (review["id"], review["reviewer_name"], review["rating"], review["text"], review["created_at"], "new"),
        )
    connection.commit()
    connection.close()


if __name__ == "__main__":
    run_loading()