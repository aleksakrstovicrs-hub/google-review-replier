import os
import sqlite3
from dotenv import load_dotenv
from google_reviews import post_google_reply

load_dotenv()


def run_post_replies():
    connection = sqlite3.connect("reviews.db")
    connection.row_factory = sqlite3.Row
    rows = connection.execute(
        "SELECT id, draft_reply FROM reviews WHERE status = 'approved'"
    ).fetchall()

    source = os.environ.get("REVIEW_SOURCE", "fake")

    for row in rows:
        if source == "google":
            post_google_reply(row["id"], row["draft_reply"])
        else:
            print(f"[demo] Would post to {row['id']}: {row['draft_reply']}")

        connection.execute(
            "UPDATE reviews SET status = 'posted' WHERE id = ?",
            (row["id"],)
        )

    connection.commit()
    connection.close()


if __name__ == "__main__":
    run_post_replies()