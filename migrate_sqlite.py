import sqlite3
import os

db_path = 'backend/arena.db'
if not os.path.exists(db_path):
    print(f"Error: {db_path} not found.")
    exit(1)

conn = sqlite3.connect(db_path)
cur = conn.cursor()

print("Checking for missing columns in 'users' table...")
cur.execute("PRAGMA table_info(users)")
columns = [col[1] for col in cur.fetchall()]

missing = []
if 'password_updated_at' not in columns:
    missing.append("password_updated_at DATETIME")
if 'two_factor_enabled' not in columns:
    missing.append("two_factor_enabled BOOLEAN DEFAULT 0")
if 'email_updates_enabled' not in columns:
    missing.append("email_updates_enabled BOOLEAN DEFAULT 1")

for col_def in missing:
    try:
        col_name = col_def.split()[0]
        print(f"Adding column: {col_name}...")
        cur.execute(f"ALTER TABLE users ADD COLUMN {col_def}")
        print(f"Successfully added {col_name}")
    except Exception as e:
        print(f"Error adding {col_def}: {e}")

# Also check for necessary tables
cur.execute("CREATE TABLE IF NOT EXISTS password_history (id INTEGER PRIMARY KEY AUTOINCREMENT, email TEXT NOT NULL, password_hash TEXT NOT NULL, created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP)")
cur.execute("CREATE TABLE IF NOT EXISTS otps (id INTEGER PRIMARY KEY AUTOINCREMENT, email TEXT NOT NULL, otp TEXT NOT NULL, expires_at TIMESTAMP NOT NULL, created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP)")

conn.commit()
conn.close()
print("Migration complete.")
