import sqlite3

connection = sqlite3.connect("reviews.db")
connection.row_factory = sqlite3.Row

urgent = connection.execute(
    "SELECT id, rating FROM reviews WHERE status = 'new'"
    ).fetchall()

def is_urgent(reviews):
    rates = reviews['rating']
    
    return rates <=2

for review in urgent:
    if is_urgent(review):
        connection.execute(
        "UPDATE reviews SET status = 'urgent' WHERE id = ? ",
        (review["id"],
        ))
    
connection.commit()
connection.close()