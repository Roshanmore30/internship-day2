# Day 02 - SQL Schema and Relationships

## 1. Targeted Learning
| Reference | Section Studied | Concept in my own words | Where it appears |
| --- | --- | --- | --- |
| SQLBolt | SELECT, WHERE, JOIN, GROUP BY, NULL | GROUP BY groups rows to count per category, WHERE filters before grouping | Q1, Q2, Q4 in src/queries.py |
| PostgreSQL Tutorial | Creating tables, Foreign Keys, Aggregates | FK links child table to parent, DB rejects bad links | schema.sql, FK test in queries.py |

## 2. Concepts to Explain
- **Primary Key:** Unique ID for each row, never NULL, e.g. businesses.business_id. Used to identify one business.
- **Foreign Key:** Enforces that source_observations.business_id must exist in businesses. Insert with 999 was rejected.
- **Why COUNT(DISTINCT business_id)?** COUNT(*) counts rows (31 after duplicate), DISTINCT counts unique businesses (30). Proves one business has 2 observations.
- **Why Parameterized SQL?** Uses ? placeholders instead of string formatting. Prevents SQL injection and handles quotes safely.

## 3. Acceptance Tests - Expected vs Actual
| Test | Expected | Actual | Status |
| --- | --- | --- | --- |
| Pune count | 10 | 10 | PASS |
| Industry counts | 6 industries, total 30 | Education 4, Finance 6, Healthcare 4, IT Services 7, Manufacturing 4, Retail 5 | PASS |
| Missing website | 1 | 1 | PASS |
| FK with bad business_id 999 | Rejected | Rejected - FOREIGN KEY constraint failed | PASS |
| Second observation | 31 total, 30 unique | 31 total, 30 unique | PASS |
| Count by source | 30 total | Google Maps 15, LinkedIn 15 | PASS |

## 4. Submission
- Git Commit: 979e212 (updated commit after this fix)
- Repo: https://github.com/Roshanmore30/internship-day2
- Daily Hours: 3 hours
- Blockers: Q5 failed initially due to b.id vs b.business_id column name - fixed JOIN condition
- Next Steps: Day 3 task

## 5. Limitations
- Used SQLite locally (not PostgreSQL server) as per fixture, same SQL logic applies to Postgres.
- app.db is generated on each run and gitignored, not committed.
