"""Where switchlog keeps its data."""

from __future__ import annotations

from pathlib import Path

DATA_DIR = Path.home() / ".switchlog"


def default_db_path() -> Path:
    DATA_DIR.mkdir(parents=True, exist_ok=True)
    return DATA_DIR / "switchlog.db"
