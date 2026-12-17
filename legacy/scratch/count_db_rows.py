import sqlite3
import os

db_path = "metadata.db"
if os.path.exists(db_path):
    conn = sqlite3.connect(db_path)
    cursor = conn.cursor()
    tables = cursor.execute("SELECT name FROM sqlite_master WHERE type='table';").fetchall()
    print("Database: metadata.db")
    for t in tables:
        table_name = t[0]
        cnt = cursor.execute(f"SELECT COUNT(*) FROM {table_name}").fetchone()[0]
        print(f"  - Table '{table_name}': {cnt} records")
else:
    print("metadata.db does not exist yet.")
