import sqlite3
import os

db_path = 'backend/arena.db'
if os.path.exists(db_path):
    conn = sqlite3.connect(db_path)
    cur = conn.cursor()
    cur.execute("PRAGMA table_info(users)")
    columns = cur.fetchall()
    for col in columns:
        print(col)
    conn.close()
else:
    print(f"Database not found at {db_path}")
