"""Pydantic models describing the app's data contracts.

Keeping the shapes in one place makes the API self-documenting and gives
the services a single, validated definition of a check-in to work with.
"""
from __future__ import annotations

from datetime import datetime
from typing import List, Optional

from pydantic import BaseModel, Field


class CheckInCreate(BaseModel):
    """A single daily wellbeing check-in as submitted by a person."""

    mood: int = Field(..., ge=1, le=5, description="Overall mood, 1 (very low) to 5 (very good).")
    energy: int = Field(..., ge=1, le=5, description="Energy level, 1 (drained) to 5 (energised).")
    stress: int = Field(..., ge=1, le=5, description="Stress level, 1 (calm) to 5 (overwhelmed).")
    sleep_hours: float = Field(..., ge=0, le=24, description="Hours slept in the last night.")
    note: Optional[str] = Field(None, max_length=500, description="A private note about the day.")
    gratitude: Optional[str] = Field(None, max_length=280, description="One thing to be grateful for.")


class Suggestion(BaseModel):
    """A gentle, non-clinical suggestion returned alongside a check-in."""

    category: str = Field(..., description="Theme of the suggestion, e.g. 'sleep' or 'support'.")
    title: str = Field(..., description="Short, human-readable heading.")
    message: str = Field(..., description="The suggestion itself, in plain language.")


class CheckIn(CheckInCreate):
    """A stored check-in, enriched with a computed wellbeing read."""

    id: int = Field(..., description="Sequential identifier for the check-in.")
    created_at: datetime = Field(..., description="UTC timestamp of when it was recorded.")
    wellbeing_index: int = Field(..., ge=0, le=100, description="Computed 0-100 wellbeing index.")
    band: str = Field(..., description="Qualitative band: thriving, steady, low, or struggling.")


class CheckInResponse(BaseModel):
    """The payload returned when a check-in is created."""

    checkin: CheckIn
    suggestions: List[Suggestion]


class TrendSummary(BaseModel):
    """A rollup of wellbeing across every recorded check-in."""

    count: int = Field(..., description="Number of check-ins recorded.")
    average_index: int = Field(..., description="Mean wellbeing index across all check-ins.")
    direction: str = Field(..., description="Recent trend: improving, dipping, or flat.")
