from checks import has_signature
import sqlite3

connection = sqlite3.connect("reviews.db")
connection.row_factory = sqlite3.Row
rows = connection.execute(
    "SELECT id, draft_reply FROM reviews WHERE status = 'drafted'"
).fetchall()

failed = 0

for review in rows:
    if not has_signature(review["draft_reply"]):
        print("REVIEW ID:", review["id"])
        print("DRAFT REPLY:", review["draft_reply"])
        print("This review does not have the signature 'ArtMoment' in the draft reply.")
        failed += 1

print("Number of rows checked:", len(rows))
print("Number of reviews without signature:", failed)
connection.close()