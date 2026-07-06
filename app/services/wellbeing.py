"""Core wellbeing scoring logic.

Turns a daily check-in into a transparent, explainable wellbeing index
(0-100) and a gentle qualitative band. Nothing here is a clinical
assessment: the index is a simple, weighted reflection of self-reported
inputs, meant to help someone notice their own patterns over time.
"""
from __future__ import annotations

# Relative weight of each signal. They sum to 1.0 so the weighted result
# maps cleanly onto a 0-100 range.
WEIGHTS = {
    "mood": 0.35,
    "energy": 0.20,
    "stress": 0.25,  # inverted below: lower stress contributes more
    "sleep": 0.20,
}

OPTIMAL_SLEEP_LOW = 7.0
OPTIMAL_SLEEP_HIGH = 9.0


def _normalise_scale(value: int) -> float:
    """Map a 1-5 self-report onto a 0.0-1.0 range."""
    clamped = max(1, min(5, value))
    return (clamped - 1) / 4


def _score_sleep(hours: float) -> float:
    """Score sleep duration on a 0.0-1.0 curve.

    Sleep inside the optimal 7-9h window scores full marks. The score
    tapers off gently as duration moves away from that window in either
    direction, rather than dropping off a cliff.
    """
    if OPTIMAL_SLEEP_LOW <= hours <= OPTIMAL_SLEEP_HIGH:
        return 1.0
    if hours < OPTIMAL_SLEEP_LOW:
        # 0h -> 0.0, up to 7h -> 1.0
        return max(0.0, hours / OPTIMAL_SLEEP_LOW)
    # 9h -> 1.0, tapering toward a 0.4 floor for long over-sleeping
    over = hours - OPTIMAL_SLEEP_HIGH
    return max(0.4, 1.0 - over * 0.2)


def compute_wellbeing_index(mood: int, energy: int, stress: int, sleep_hours: float) -> int:
    """Combine self-reported signals into a single 0-100 wellbeing index."""
    signals = {
        "mood": _normalise_scale(mood),
        "energy": _normalise_scale(energy),
        "stress": 1.0 - _normalise_scale(stress),  # invert: calm scores higher
        "sleep": _score_sleep(sleep_hours),
    }
    weighted = sum(signals[key] * WEIGHTS[key] for key in WEIGHTS)
    return round(max(0.0, min(1.0, weighted)) * 100)


def wellbeing_band(index: int) -> str:
    """Translate a numeric index into a gentle qualitative band."""
    if index >= 75:
        return "thriving"
    if index >= 55:
        return "steady"
    if index >= 35:
        return "low"
    return "struggling"
