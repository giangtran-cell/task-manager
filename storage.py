import json
import os

FILE = "tasks.json"


def load_tasks():
    """Load tasks from file. Returns empty list if file doesn't exist."""
    if not os.path.exists(FILE):
        return []
    with open(FILE, "r") as f:
        return json.load(f)


def save_tasks(tasks):
    """Save tasks to file."""
    with open(FILE, "w") as f:
        json.dump(tasks, f, indent=2)
