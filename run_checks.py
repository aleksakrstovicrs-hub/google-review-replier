import sqlite3
from checks import has_signature
from checks import has_right_length
from checks import has_no_forbidden_words

def run_quality_checks():
    
    failed_length = 0
    failed_signature = 0
    failed_forbidden_words = 0

    connection = sqlite3.connect("reviews.db")
    connection.row_factory = sqlite3.Row
    rows = connection.execute(
    "SELECT id, draft_reply FROM reviews WHERE status = 'drafted'"
    ).fetchall()

    for review in rows:
        if not has_signature(review["draft_reply"]):
            print("REVIEW ID:", review["id"])
            print("DRAFT REPLY:", review["draft_reply"])
            print("This review does not have the signature 'ArtMoment' in the draft reply.")
            connection.execute(
                "UPDATE reviews SET status = 'failed_checks' WHERE id=?",
                (review["id"],),
            )
            failed_signature += 1

        if not has_right_length(review["draft_reply"]):
            print("REVIEW ID:", review["id"])
            print("DRAFT REPLY:", review["draft_reply"])
            print("This review does not have the right length (2-4 sentences).")
            connection.execute(
                "UPDATE reviews SET status = 'failed_checks' WHERE id=?",
                (review["id"],),
            )
            failed_length += 1

        if  not has_no_forbidden_words(review["draft_reply"]):
            print("REVIEW ID:", review["id"])
            print("DRAFT REPLY:", review["draft_reply"])
            print("This review contains forbidden words.")
            connection.execute(
                "UPDATE reviews SET status = 'failed_checks' WHERE id=?",
                (review["id"],),
            )
            failed_forbidden_words += 1

    print("Checked:", len(rows))
    print("Failed (Wrong Length):", failed_length)
    print("Failed (No Signature):", failed_signature)
    print("Failed (Forbidden Words):", failed_forbidden_words)
    connection.close()

if __name__ == "__main__":
    run_quality_checks()
