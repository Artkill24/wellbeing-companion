"""Wellbeing Companion — a daily mental wellbeing check-in service.

Aligned with UN Sustainable Development Goal 3 (Good Health and
Well-being), this small FastAPI service lets someone log a daily
check-in and receive a transparent wellbeing read plus gentle,
non-clinical suggestions for looking after themselves.

Run locally with:
    uvicorn app.main:app --reload
"""
from __future__ import annotations

from pathlib import Path
from typing import List

from fastapi import FastAPI
from fastapi.responses import FileResponse

from app.content import library
from app.models.schemas import (
    CheckIn,
    CheckInCreate,
    CheckInResponse,
    TrendSummary,
)
from app.repository.store import InMemoryCheckInStore
from app.services.recommendations import generate_recommendations
from app.services.trends import summarise_trends

STATIC_DIR = Path(__file__).resolve().parent.parent / "static"

app = FastAPI(
    title="Wellbeing Companion",
    description="A daily mental wellbeing check-in aligned with UN SDG 3 (Good Health and Well-being).",
    version="1.0.0",
)

# A single shared store for the running process.
store = InMemoryCheckInStore()


@app.get("/", include_in_schema=False)
def home() -> FileResponse:
    """Serve the single-page check-in interface."""
    return FileResponse(STATIC_DIR / "index.html")


@app.post("/api/checkins", response_model=CheckInResponse)
def create_checkin(data: CheckInCreate) -> CheckInResponse:
    """Record a check-in and return its wellbeing read and suggestions."""
    record = store.add(data)
    suggestions = generate_recommendations(data, record.wellbeing_index)
    return CheckInResponse(checkin=record, suggestions=suggestions)


@app.get("/api/checkins", response_model=List[CheckIn])
def list_checkins() -> List[CheckIn]:
    """Return every recorded check-in, oldest first."""
    return store.list_all()


@app.get("/api/trends", response_model=TrendSummary)
def trends() -> TrendSummary:
    """Summarise wellbeing across all recorded check-ins."""
    return summarise_trends(store.list_all())


@app.get("/api/resources")
def resources() -> dict:
    """Return the self-care library and supportive information."""
    return {
        "breathing": library.BREATHING_EXERCISES,
        "grounding": library.GROUNDING_EXERCISES,
        "tips": library.SLEEP_TIPS + library.ENERGY_TIPS,
        "support": library.SUPPORT_MESSAGES,
    }
