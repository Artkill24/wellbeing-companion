"""Generate supportive, non-clinical suggestions from a check-in.

Suggestions are simple heuristics over the self-reported signals. They
point to grounding exercises and everyday habits and — when someone
reports a difficult day — gently encourage reaching out for real
support. This is a wellbeing companion, not medical advice.
"""
from __future__ import annotations

from typing import List

from app.content import library
from app.models.schemas import CheckInCreate, Suggestion
from app.services.wellbeing import wellbeing_band


def generate_recommendations(checkin: CheckInCreate, index: int) -> List[Suggestion]:
    """Return a short, tailored list of suggestions for this check-in."""
    suggestions: List[Suggestion] = []
    band = wellbeing_band(index)

    if checkin.sleep_hours < 6:
        suggestions.append(
            Suggestion(
                category="sleep",
                title="Protect your rest tonight",
                message=library.sleep_tip(),
            )
        )

    if checkin.stress >= 4:
        exercise = library.breathing_exercise()
        suggestions.append(
            Suggestion(
                category="stress",
                title=f"Try: {exercise['name']}",
                message=exercise["how"],
            )
        )

    if checkin.mood <= 2:
        exercise = library.grounding_exercise()
        suggestions.append(
            Suggestion(
                category="mood",
                title=f"A grounding moment: {exercise['name']}",
                message=exercise["how"],
            )
        )

    if checkin.energy <= 2:
        suggestions.append(
            Suggestion(
                category="energy",
                title="A gentle lift",
                message=library.energy_tip(),
            )
        )

    # Always close on a supportive or affirming note.
    if band in ("low", "struggling"):
        suggestions.append(
            Suggestion(
                category="support",
                title="You don't have to carry this alone",
                message=library.support_message(),
            )
        )
    else:
        suggestions.append(
            Suggestion(
                category="habit",
                title="Keep the momentum",
                message=library.affirmation(),
            )
        )

    return suggestions
