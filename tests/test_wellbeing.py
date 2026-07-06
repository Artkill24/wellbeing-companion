"""Unit tests for the wellbeing scoring, suggestions, and trend logic."""
from __future__ import annotations

from app.models.schemas import CheckInCreate
from app.repository.store import InMemoryCheckInStore
from app.services.recommendations import generate_recommendations
from app.services.trends import summarise_trends
from app.services.wellbeing import compute_wellbeing_index, wellbeing_band


def test_index_stays_within_bounds():
    """The index is always clamped to the 0-100 range."""
    worst = compute_wellbeing_index(mood=1, energy=1, stress=5, sleep_hours=0)
    best = compute_wellbeing_index(mood=5, energy=5, stress=1, sleep_hours=8)
    assert 0 <= worst <= 100
    assert 0 <= best <= 100
    assert best > worst


def test_better_mood_raises_index():
    """Improving mood, all else equal, increases the index."""
    low = compute_wellbeing_index(mood=2, energy=3, stress=3, sleep_hours=8)
    high = compute_wellbeing_index(mood=5, energy=3, stress=3, sleep_hours=8)
    assert high > low


def test_bands_map_as_expected():
    """Bands are assigned at the documented thresholds."""
    assert wellbeing_band(90) == "thriving"
    assert wellbeing_band(60) == "steady"
    assert wellbeing_band(40) == "low"
    assert wellbeing_band(20) == "struggling"


def test_low_sleep_triggers_a_sleep_suggestion():
    """A short night surfaces a sleep-focused suggestion."""
    checkin = CheckInCreate(mood=3, energy=3, stress=3, sleep_hours=4)
    index = compute_wellbeing_index(3, 3, 3, 4)
    categories = {s.category for s in generate_recommendations(checkin, index)}
    assert "sleep" in categories


def test_hard_day_offers_support():
    """A struggling check-in always closes with a supportive note."""
    checkin = CheckInCreate(mood=1, energy=1, stress=5, sleep_hours=3)
    index = compute_wellbeing_index(1, 1, 5, 3)
    categories = {s.category for s in generate_recommendations(checkin, index)}
    assert "support" in categories


def test_trend_detects_improvement():
    """A strong recent check-in reads as an improving trend."""
    store = InMemoryCheckInStore()
    store.add(CheckInCreate(mood=2, energy=2, stress=4, sleep_hours=5))
    store.add(CheckInCreate(mood=2, energy=2, stress=4, sleep_hours=5))
    store.add(CheckInCreate(mood=5, energy=5, stress=1, sleep_hours=8))
    summary = summarise_trends(store.list_all())
    assert summary.count == 3
    assert summary.direction == "improving"


def test_empty_store_is_flat():
    """With no check-ins, the trend is flat and empty."""
    summary = summarise_trends([])
    assert summary.count == 0
    assert summary.direction == "flat"
