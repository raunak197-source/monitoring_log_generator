import json
import os
from datetime import datetime

LOG_FILE = "logs.json"

VALID_EVENTS = [
    "face_missing",
    "multiple_persons",
    "phone_detected"
]

def load_logs():
    if not os.path.exists(LOG_FILE):
        return []

    with open(LOG_FILE, "r") as file:
        try:
            return json.load(file)
        except json.JSONDecodeError:
            return []

def save_logs(logs):
    with open(LOG_FILE, "w") as file:
        json.dump(logs, file, indent=4)

def log_event(event, timestamp=None):
    if event not in VALID_EVENTS:
        raise ValueError("Invalid event type")

    if timestamp is None:
        timestamp = datetime.now().isoformat()

    new_log = {
        "event": event,
        "timestamp": timestamp
    }

    logs = load_logs()

    if new_log not in logs:
        logs.append(new_log)
        save_logs(logs)
        return "Event logged successfully"

    return "Duplicate event ignored"

def get_logs():
    return load_logs()
