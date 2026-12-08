# src/queries.py
import sqlite3
import os
from pathlib import Path

# Project root = Day2 folder (parent of src/)
ROOT = Path(__file__).resolve().parent.parent
DB_PATH = ROOT / "app.db"
SCHEMA_PATH = ROOT / "sql" / "schema.sql"
SEED_PATH = ROOT / "data" / "fixtures" / "seed.sql"

# Start fresh every run so tests are repeatable
if DB_PATH.exists():
    DB_PATH.unlink()

conn = sqlite3.connect(DB_PATH)
conn.execute("PRAGMA foreign_keys = ON")
cur = conn.cursor()

# Load schema + seed - no SERIAL hack, schema.sql is already fixed
cur.executescript(open(SCHEMA_PATH, encoding="utf-8").read())
cur.executescript(open(SEED_PATH, encoding="utf-8").read())
conn.commit()

def count_by_city(city):
    cur.execute("SELECT COUNT(*) FROM businesses WHERE city = ?", (city,))
    return cur.fetchone()[0]

def count_by_industry(industry):
    cur.execute("SELECT COUNT(*) FROM businesses WHERE industry = ?", (industry,))
    return cur.fetchone()[0]

def test_fk_rejection():
    try:
        cur.execute("INSERT INTO source_observations (business_id, source, observed_at) VALUES (?, ?, ?)", (999, 'google', '2026-12-08'))
        conn.commit()
        print("FAIL: FK did not reject")
    except Exception as e:
        print(f"PASS: FK rejected as expected -> {e}")
        conn.rollback()

def test_second_observation():
    cur.execute("INSERT INTO source_observations (business_id, source, observed_at) VALUES (?, ?, ?)", (1, 'website', '2026-12-08'))
    conn.commit()
    cur.execute("SELECT COUNT(*) FROM source_observations")
    print("Total observations:", cur.fetchone()[0]) # Expect 31
    cur.execute("SELECT COUNT(DISTINCT business_id) FROM source_observations")
    print("Unique businesses:", cur.fetchone()[0]) # Expect 30

print("Pune count:", count_by_city("Pune")) # Expect 10
print("Missing website:", cur.execute("SELECT COUNT(*) FROM businesses WHERE website IS NULL").fetchone()[0]) # Expect 1
test_fk_rejection()
test_second_observation()

conn.close()