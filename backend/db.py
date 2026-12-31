import os, time
import psycopg
from psycopg.rows import dict_row

DATABASE_URL = os.environ["DATABASE_URL"]
SCHEMA = '''
CREATE TABLE IF NOT EXISTS users (
 user_id TEXT PRIMARY KEY,
 credits INTEGER NOT NULL DEFAULT 100 CHECK (credits >= 0)
);
CREATE TABLE IF NOT EXISTS jobs (
 job_id TEXT PRIMARY KEY,
 user_id TEXT NOT NULL REFERENCES users(user_id),
 status TEXT NOT NULL,
 duration_seconds INTEGER NOT NULL,
 charged BOOLEAN NOT NULL DEFAULT FALSE,
 error TEXT,
 created_at TIMESTAMPTZ NOT NULL DEFAULT NOW(),
 updated_at TIMESTAMPTZ NOT NULL DEFAULT NOW()
);
'''
def connect():
    return psycopg.connect(DATABASE_URL, row_factory=dict_row)
def init_db():
    for attempt in range(30):
        try:
            with connect() as conn:
                conn.execute(SCHEMA)
            return
        except Exception:
            if attempt == 29: raise
            time.sleep(2)
def ensure_user(user_id):
    with connect() as conn:
        conn.execute("INSERT INTO users(user_id) VALUES (%s) ON CONFLICT DO NOTHING", (user_id,))
