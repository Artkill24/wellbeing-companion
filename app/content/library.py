"""Static wellbeing content: exercises, everyday tips, and supportive copy.

Kept separate from the logic that selects it, so the library can grow —
or be localised into Italian, Arabic, and beyond — without touching how
suggestions are chosen.
"""
from __future__ import annotations

import random
from typing import Dict, List

BREATHING_EXERCISES: List[Dict[str, str]] = [
    {
        "name": "Box breathing",
        "how": "Breathe in for 4 counts, hold for 4, out for 4, hold for 4. Repeat four rounds.",
    },
    {
        "name": "4-7-8 breath",
        "how": "Inhale through the nose for 4, hold for 7, then exhale slowly through the mouth for 8.",
    },
]

GROUNDING_EXERCISES: List[Dict[str, str]] = [
    {
        "name": "5-4-3-2-1",
        "how": "Name 5 things you can see, 4 you can touch, 3 you can hear, 2 you can smell, and 1 you can taste.",
    },
    {
        "name": "Feet on the floor",
        "how": "Press both feet into the ground, notice where they make contact, and take three slow breaths.",
    },
]

SLEEP_TIPS: List[str] = [
    "Dim the lights and put screens away an hour before bed to help your body wind down.",
    "Keep a consistent bedtime, even on quieter days — your body clock likes routine.",
]

ENERGY_TIPS: List[str] = [
    "A short walk outside, even five minutes, can lift your energy more than another coffee.",
    "A glass of water and a few minutes of stretching can shake off an afternoon slump.",
]

AFFIRMATIONS: List[str] = [
    "Showing up for a check-in is already looking after yourself. Nice work.",
    "Small, steady habits add up. You're building something that lasts.",
]

SUPPORT_MESSAGES: List[str] = [
    "Reaching out to someone you trust, or a qualified professional, can make a real difference. You deserve support.",
    "Hard days are part of being human. If this feeling sticks around, talking to a professional can really help.",
]


def breathing_exercise() -> Dict[str, str]:
    """Return one breathing exercise."""
    return random.choice(BREATHING_EXERCISES)


def grounding_exercise() -> Dict[str, str]:
    """Return one grounding exercise."""
    return random.choice(GROUNDING_EXERCISES)


def sleep_tip() -> str:
    """Return one sleep tip."""
    return random.choice(SLEEP_TIPS)


def energy_tip() -> str:
    """Return one energy tip."""
    return random.choice(ENERGY_TIPS)


def affirmation() -> str:
    """Return one affirming message."""
    return random.choice(AFFIRMATIONS)


def support_message() -> str:
    """Return one supportive message for a difficult day."""
    return random.choice(SUPPORT_MESSAGES)
