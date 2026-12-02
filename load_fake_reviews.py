import sqlite3
from fake_reviews import FAKE_REVIEWS

connection = sqlite3.connect("reviews.db")

for review in FAKE_REVIEWS:

    review = FAKE_REVIEWS[0]
connection.execute(
    "INSERT OR IGNORE INTO reviews (id, reviewer_name, rating, text ,created_at, status) VALUES (?, ?, ?, ?, ?, ?)",
    (
        review["id"],
        review["reviewer_name"],
        review["rating"],
        review["text"],
        review["created_at"],
        "new",
    ),
)

review = FAKE_REVIEWS[1]
connection.execute(
    "INSERT OR IGNORE INTO reviews (id, reviewer_name, rating, text ,created_at, status) VALUES (?, ?, ?, ?, ?, ?)",
    (
        review["id"],
        review["reviewer_name"],
        review["rating"],
        review["text"],
        review["created_at"],
        "new",
    ),
)
review = FAKE_REVIEWS[2]
connection.execute(
    "INSERT OR IGNORE INTO reviews (id, reviewer_name, rating, text ,created_at, status) VALUES (?, ?, ?, ?, ?, ?)",
    (
        review["id"],
        review["reviewer_name"],
        review["rating"],
        review["text"],
        review["created_at"],
        "new",
    ),
)
review = FAKE_REVIEWS[3]
connection.execute(
    "INSERT OR IGNORE INTO reviews (id, reviewer_name, rating, text ,created_at, status) VALUES (?, ?, ?, ?, ?, ?)",
    (
        review["id"],
        review["reviewer_name"],
        review["rating"],
        review["text"],
        review["created_at"],
        "new",
    ),
)
review = FAKE_REVIEWS[4]
connection.execute(
    "INSERT OR IGNORE INTO reviews (id, reviewer_name, rating, text ,created_at, status) VALUES (?, ?, ?, ?, ?, ?)",
    (
        review["id"],
        review["reviewer_name"],
        review["rating"],
        review["text"],
        review["created_at"],
        "new",
    ),
)
review = FAKE_REVIEWS[5]
connection.execute(
    "INSERT OR IGNORE INTO reviews (id, reviewer_name, rating, text ,created_at, status) VALUES (?, ?, ?, ?, ?, ?)",
    (
        review["id"],
        review["reviewer_name"],
        review["rating"],
        review["text"],
        review["created_at"],
        "new",
    ),
)
review = FAKE_REVIEWS[6]
connection.execute(
    "INSERT OR IGNORE INTO reviews (id, reviewer_name, rating, text ,created_at, status) VALUES (?, ?, ?, ?, ?, ?)",
    (
        review["id"],
        review["reviewer_name"],
        review["rating"],
        review["text"],
        review["created_at"],
        "new",
    ),
)
review = FAKE_REVIEWS[7]
connection.execute(
    "INSERT OR IGNORE INTO reviews (id, reviewer_name, rating, text ,created_at, status) VALUES (?, ?, ?, ?, ?, ?)",
    (
        review["id"],
        review["reviewer_name"],
        review["rating"],
        review["text"],
        review["created_at"],
        "new",
    ),
)

connection.commit()
connection.close()
