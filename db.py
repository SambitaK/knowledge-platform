import psycopg2
import os
from dotenv import load_dotenv
load_dotenv()

DB_SETTINGS = {
    "host": "localhost",
    "port": 5432,
    "dbname": "knowledge_platform",
    "user": "postgres",
    "password": os.getenv("DB_PASSWORD")
}


def get_connection():
    return psycopg2.connect(**DB_SETTINGS)


def create_table(conn):
    with conn.cursor() as cur:
        cur.execute("""
            CREATE TABLE IF NOT EXISTS events (
                id SERIAL PRIMARY KEY,
                order_id TEXT NOT NULL,
                event_time TIMESTAMP NOT NULL,
                source TEXT NOT NULL,
                status TEXT NOT NULL,
                message TEXT NOT NULL,
                ingested_at TIMESTAMP DEFAULT NOW(),
                UNIQUE (order_id, event_time, status)
            )
        """)
    conn.commit()


def save_event(conn, event):
    """Saves one clean event. Returns its new id, or None if it was a duplicate."""
    with conn.cursor() as cur:
        cur.execute("""
            INSERT INTO events (order_id, event_time, source, status, message)
            VALUES (%s, %s, %s, %s, %s)
            ON CONFLICT (order_id, event_time, status) DO NOTHING
            RETURNING id
        """, (
            event["order_id"],
            event["timestamp"],
            event["source"],
            event["status"],
            event["message"],
        ))
        row = cur.fetchone()
    conn.commit()
    return row[0] if row else None