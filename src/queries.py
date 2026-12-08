import sqlite3
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DB_PATH = ROOT / "app.db"
SCHEMA_PATH = ROOT / "sql" / "schema.sql"
SEED_PATH = ROOT / "data" / "fixtures" / "seed.sql"

if DB_PATH.exists():
    DB_PATH.unlink()

conn = sqlite3.connect(DB_PATH)
conn.execute("PRAGMA foreign_keys = ON")
cur = conn.cursor()
cur.executescript(open(SCHEMA_PATH, encoding="utf-8").read())
cur.executescript(open(SEED_PATH, encoding="utf-8").read())
conn.commit()

print("--- Q1: Count by city ---")
cur.execute("SELECT city, COUNT(*) FROM businesses GROUP BY city")
for row in cur.fetchall(): print(row)

print("\n--- Q2: Count by industry ---")
cur.execute("SELECT industry, COUNT(*) FROM businesses GROUP BY industry")
for row in cur.fetchall(): print(row)

print("\n--- Q3: Missing website ---")
cur.execute("SELECT COUNT(*) FROM businesses WHERE website IS NULL")
print("Missing website:", cur.fetchone()[0], "(Expected: 1)")

print("\n--- Q4: Count by source ---")
cur.execute("SELECT source, COUNT(*) FROM source_observations GROUP BY source")
for row in cur.fetchall(): print(row)

print("\n--- Q5: Join business to observation (first 5) ---")
cur.execute("SELECT b.business_id, b.name, b.city, o.source FROM businesses b JOIN source_observations o ON b.business_id = o.business_id LIMIT 5")
for row in cur.fetchall(): print(row)

print("\n--- Acceptance Tests ---")
cur.execute("SELECT COUNT(*) FROM businesses WHERE city = ?", ("Pune",))
print("Pune count:", cur.fetchone()[0], "(Expected: 10)")

try:
    cur.execute("INSERT INTO source_observations (business_id, source, observed_at) VALUES (?, ?, ?)", (999, 'google', '2026-12-08'))
    conn.commit()
    print("FAIL: FK did not reject")
except Exception as e:
    print(f"PASS: FK rejected -> {e}")
    conn.rollback()

cur.execute("INSERT INTO source_observations (business_id, source, observed_at) VALUES (?, ?, ?)", (1, 'website', '2026-12-08'))
conn.commit()
print("Total observations:", cur.execute("SELECT COUNT(*) FROM source_observations").fetchone()[0], "(Expected: 31)")
print("Unique businesses:", cur.execute("SELECT COUNT(DISTINCT business_id) FROM source_observations").fetchone()[0], "(Expected: 30)")
conn.close()
