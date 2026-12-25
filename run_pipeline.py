from event_generator import stream_events
from cleaner import clean_event
from db import get_connection, create_table, save_event
from vector_store import setup, store_vector, close

conn = get_connection()
create_table(conn)
setup()

saved = rejected = dupes = 0
print("Pipeline running... press Ctrl+C to stop")

try:
    for raw in stream_events():
        cleaned, reason = clean_event(raw)

        if cleaned is None:
            rejected += 1
            print("REJECTED  (" + reason + ")  ->", raw)
            continue

        pg_id = save_event(conn, cleaned)

        if pg_id is None:
            dupes += 1
            print("DUPLICATE ->", cleaned["order_id"])
        else:
            store_vector(pg_id, cleaned)
            saved += 1
            print("SAVED     ->", cleaned["order_id"], cleaned["status"], "(id " + str(pg_id) + ")")

except KeyboardInterrupt:
    print("\nStopped. Saved:", saved, "| Rejected:", rejected, "| Duplicates:", dupes)
finally:
    conn.close()
    close()