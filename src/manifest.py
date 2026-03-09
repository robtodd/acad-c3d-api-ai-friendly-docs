"""Manifest helpers — load, save, and merge namespace/type entries."""

from __future__ import annotations

import json
import pathlib
from typing import Any


def load_manifest(path: str | pathlib.Path) -> list[dict[str, Any]]:
    """Load manifest from JSON, returning an empty list if the file doesn't exist."""
    p = pathlib.Path(path)
    if not p.exists():
        return []
    with p.open("r", encoding="utf-8") as f:
        return json.load(f)


def save_manifest(path: str | pathlib.Path, entries: list[dict[str, Any]]) -> None:
    """Save manifest entries to JSON."""
    p = pathlib.Path(path)
    p.parent.mkdir(parents=True, exist_ok=True)
    with p.open("w", encoding="utf-8") as f:
        json.dump(entries, f, indent=2, ensure_ascii=False)
