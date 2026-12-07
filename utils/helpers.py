
import json
from pathlib import Path
from datetime import datetime, date
from uuid import uuid4

BASE_DIR = Path(__file__).resolve().parent.parent
DATA_DIR = BASE_DIR / "data"


def generate_id():
    return str(uuid4())


def read_json(filename):
    file_path = DATA_DIR / filename

    if not file_path.exists():
        file_path.parent.mkdir(parents=True, exist_ok=True)
        write_json(filename, [])
        return []

    try:
        with open(file_path, "r", encoding="utf-8") as file:
            return json.load(file)
    except (json.JSONDecodeError, OSError):
        return []


def write_json(filename, data):
    file_path = DATA_DIR / filename
    file_path.parent.mkdir(parents=True, exist_ok=True)

    with open(file_path, "w", encoding="utf-8") as file:
        json.dump(data, file, indent=4, ensure_ascii=False)


def validate_date(value):
    if not value:
        return None

    return date.fromisoformat(value)


def current_datetime():
    return datetime.now().isoformat(timespec="seconds")
