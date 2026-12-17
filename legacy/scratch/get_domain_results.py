import sqlite3
import os
import glob
import json

print("=== DOMAIN RESULTS INVESTIGATION ===")

# Check results folder
for root, dirs, files in os.walk("results"):
    for f in files:
        if f.endswith(".json") or f.endswith(".db"):
            print("Found result file:", os.path.join(root, f))

for root, dirs, files in os.walk("evaluation"):
    for f in files:
        if f.endswith(".json") or f.endswith(".db"):
            print("Found eval file:", os.path.join(root, f))

# Check experiments.db or runner.db
db_candidates = glob.glob("**/*.db", recursive=True)
for db in db_candidates:
    if ".venv" in db: continue
    print("Database:", db)
    try:
        conn = sqlite3.connect(db)
        cur = conn.cursor()
        cur.execute("SELECT name FROM sqlite_master WHERE type='table';")
        tables = [t[0] for t in cur.fetchall()]
        print("  Tables:", tables)
        for t in tables:
            cur.execute(f"SELECT count(*) FROM {t}")
            print(f"    {t}: {cur.fetchone()[0]} rows")
        conn.close()
    except Exception as e:
        print("  Error:", e)
