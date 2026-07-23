"""Decide whether this instance should deliver its daily digest."""

import json
import os
from datetime import datetime, time
from pathlib import Path


def should_send_today(
    now: datetime, scheduled_time: time, last_sent_date: str | None
) -> bool:
    """Allow one delivery per day, only after the configured delivery time."""
    return now.time() >= scheduled_time and last_sent_date != now.date().isoformat()


def load_last_sent_date(state_file: Path) -> str | None:
    """Return the last successful delivery date, ignoring a missing or invalid state file."""
    try:
        with state_file.open("r", encoding="utf-8") as file:
            value = json.load(file).get("last_sent_date")
        return value if isinstance(value, str) else None
    except (OSError, json.JSONDecodeError):
        return None


def record_successful_delivery(state_file: Path, sent_at: datetime) -> None:
    """Atomically persist the date of a successful delivery."""
    state_file.parent.mkdir(parents=True, exist_ok=True)
    temporary_file = state_file.with_suffix(f"{state_file.suffix}.tmp")
    with temporary_file.open("w", encoding="utf-8") as file:
        json.dump({"last_sent_date": sent_at.date().isoformat()}, file)
    os.replace(temporary_file, state_file)
