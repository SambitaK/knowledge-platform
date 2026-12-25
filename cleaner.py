from datetime import datetime
from event_generator import SOURCES, MESSAGES

REQUIRED_FIELDS = ["order_id", "timestamp", "source", "status", "message"]


def standardize_timestamp(text):
    """Turn either date format into one standard format. Returns None if it can't."""
    text = text.strip()
    try:
        return datetime.fromisoformat(text).isoformat()
    except ValueError:
        pass
    try:
        return datetime.strptime(text, "%d/%m/%Y %I:%M %p").isoformat()
    except ValueError:
        return None


def clean_event(raw):
    """Returns (cleaned_event, None) if good, or (None, reason) if rejected."""

    # 1. Reject events with missing fields
    for field in REQUIRED_FIELDS:
        if field not in raw:
            return None, "missing field: " + field

    # 2. Trim spaces from all text values
    event = {key: str(value).strip() for key, value in raw.items()}

    # 3. Fix capitals
    event["status"] = event["status"].lower()
    event["message"] = event["message"].capitalize()

    # 4. Standardize the date
    fixed_time = standardize_timestamp(event["timestamp"])
    if fixed_time is None:
        return None, "unreadable timestamp"
    event["timestamp"] = fixed_time

    # 5. Reject values that aren't in our allowed lists
    if event["status"] not in MESSAGES:
        return None, "unknown status: " + event["status"]
    if event["source"] not in SOURCES:
        return None, "unknown source: " + event["source"]

    return event, None