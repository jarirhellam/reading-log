import json
from pathlib import Path
import sqlite3
import sys

from reading_log.cli import run
from reading_log.database import ReadingLog

HERE = Path(__file__).resolve().parent
SETTINGS_PATH = HERE / "settings.json"


def load_settings():
    """Return settings from settings.json, or exit with a clear message."""
    if not SETTINGS_PATH.exists():
        print(
            "Missing settings.json. Copy settings.example.json to settings.json first."
        )
        sys.exit(1)
    with SETTINGS_PATH.open(encoding="utf-8") as handle:
        return json.load(handle)


def main():
    """Open the database, run the CLI, and close the connection."""
    settings = load_settings()
    db_path = HERE / settings["database"]
    log = ReadingLog(sqlite3.connect(db_path))
    try:
        run(log)
    finally:
        log.close()


if __name__ == "__main__":
    main()