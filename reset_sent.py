import sqlite3

connection = sqlite3.connect("reviews.db")

update = connection.execute(
    "UPDATE reviews SET status = 'drafted' WHERE status = 'sent'"
)
                    
connection.commit()
connection.close()