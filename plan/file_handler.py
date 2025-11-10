
import json
import os

SCHEDULE_FILE = os.path.join(os.path.dirname(__file__), 'study_schedule.json')

def read_schedule():
    """Reads the study schedule from the JSON file."""
    if not os.path.exists(SCHEDULE_FILE):
        return {day: [] for day in ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday", "Sunday"]}
    try:
        with open(SCHEDULE_FILE, 'r') as f:
            return json.load(f)
    except (json.JSONDecodeError, FileNotFoundError):
        return {day: [] for day in ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday", "Sunday"]}

def write_schedule(schedule):
    """Writes the study schedule to the JSON file."""
    with open(SCHEDULE_FILE, 'w') as f:
        json.dump(schedule, f, indent=2)
