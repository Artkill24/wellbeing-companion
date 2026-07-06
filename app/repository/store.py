"""In-memory storage for check-ins.

A tiny repository with a clean interface so the storage backend can be
swapped for a real database later without touching the rest of the app.
"""
from __future__ import annotations

from datetime import datetime, timezone
from typing import List

from app.models.schemas import CheckIn, CheckInCreate
from app.services.wellbeing import compute_wellbeing_index, wellbeing_band


class InMemoryCheckInStore:
    """Holds check-ins for the lifetime of the process."""

    def __init__(self) -> None:
        self._items: List[CheckIn] = []
        self._counter = 0

    def add(self, data: CheckInCreate) -> CheckIn:
        """Score a submitted check-in, store it, and return the record."""
        self._counter += 1
        index = compute_wellbeing_index(
            data.mood, data.energy, data.stress, data.sleep_hours
        )
        record = CheckIn(
            id=self._counter,
            created_at=datetime.now(timezone.utc),
            wellbeing_index=index,
            band=wellbeing_band(index),
            **data.model_dump(),
        )
        self._items.append(record)
        return record

    def list_all(self) -> List[CheckIn]:
        """Return every stored check-in, oldest first."""
        return list(self._items)

    def clear(self) -> None:
        """Reset the store (used mainly in tests)."""
        self._items.clear()
        self._counter = 0
