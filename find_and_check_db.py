import os
import sqlite3

def find_file(name, path):
    for root, dirs, files in os.walk(path):
        if name in files:
            return os.path.join(root, name)
    return None

db_path = find_file('arena.db', '.')
if db_path:
    print(f"Found DB at: {db_path}")
    conn = sqlite3.connect(db_path)
    cur = conn.cursor()
    cur.execute("PRAGMA table_info(users)")
    for col in cur.fetchall():
        print(col)
    conn.close()
else:
    print("arena.db NOT FOUND")
