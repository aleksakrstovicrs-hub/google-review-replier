import sqlite3

def is_urgent(reviews):
    rates = reviews['rating']
    
    return rates <=2

def run_triage():
    connection = sqlite3.connect("reviews.db")
    connection.row_factory = sqlite3.Row
    urgent = connection.execute(
    "SELECT id, rating FROM reviews WHERE status = 'new'"
    ).fetchall()
    

    for review in urgent:
        if is_urgent(review):
            connection.execute(
            "UPDATE reviews SET status = 'urgent' WHERE id = ? ",
            (review["id"],
            ))
        
    connection.commit()
    connection.close()
if __name__ == "__main__":
    run_triage()