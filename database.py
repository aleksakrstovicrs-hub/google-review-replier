import sqlite3

connection = sqlite3.connect("reviews.db")

connection.execute("""
                   CREATE TABLE IF NOT EXISTS reviews ( 
                   id TEXT PRIMARY KEY,
                   rating INTEGER, 
                   reviewer_name TEXT,
                   text TEXT,
                   created_at TEXT,
                   draft_reply TEXT,
                   status TEXT
                )
                
                    
 """)

connection.commit()
connection.close()

