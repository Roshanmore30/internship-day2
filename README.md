# Day 2: SQL Schema and Relationships

## Overview
PostgreSQL schema (`businesses` and `observations`), seed fixture, and parameterized queries in Python.

## Setup & Run
1. `pip install -r requirements.txt`
2. `psql -U postgres -d intern_db -f sql/schema.sql`
3. `psql -U postgres -d intern_db -f sql/seed.sql`
4. `python src/run_queries.py`
