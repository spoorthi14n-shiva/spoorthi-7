import sqlite3
import pandas as pd

data = pd.read_csv("colleges.csv")

conn = sqlite3.connect("colleges.db")
cursor = conn.cursor()

cursor.execute("""
CREATE TABLE IF NOT EXISTS colleges(
name TEXT,
location TEXT,
courses TEXT,
placement TEXT,
website TEXT
)
""")

for i,row in data.iterrows():
    cursor.execute(
        "INSERT INTO colleges VALUES (?,?,?,?,?)",
        (row['name'],row['location'],row['courses'],row['placement'],row['website'])
    )

conn.commit()
conn.close()

print("Database created")