"""Summarise wellbeing trends across a series of check-ins."""
from __future__ import annotations

from typing import List

from app.models.schemas import CheckIn, TrendSummary

# How far the most recent check-in must move from the running average
# before we call it a real change rather than normal day-to-day noise.
NOISE_MARGIN = 3


def summarise_trends(checkins: List[CheckIn]) -> TrendSummary:
    """Roll a list of check-ins up into a count, average, and direction."""
    if not checkins:
        return TrendSummary(count=0, average_index=0, direction="flat")

    indices = [entry.wellbeing_index for entry in checkins]
    average = round(sum(indices) / len(indices))

    direction = "flat"
    if len(indices) >= 2:
        recent = indices[-1]
        prior = sum(indices[:-1]) / len(indices[:-1])
        if recent > prior + NOISE_MARGIN:
            direction = "improving"
        elif recent < prior - NOISE_MARGIN:
            direction = "dipping"

    return TrendSummary(count=len(checkins), average_index=average, direction=direction)
