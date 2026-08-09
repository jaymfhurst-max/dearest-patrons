import random
import json
import time
import os
from datetime import datetime

# ── QUEST SETUP ───────────────────────────────────────────────────────────────

QUEST = {
    "title": "The Ashwood Retrieval",
    "objective": "Recover the Seal of Maren from the ruins beneath Ashwood",
    "location": "The Ashwood Valley, east of Thornback Pass",
    "danger_level": "Moderate",
    "commissioned_by": "A hooded traveller who arrived at the Chapter House three days ago"
}

ADVENTURERS = [
    {
        "name": "Dan Adam",
        "class": "Wizard",
        "health": 5,
        "strength": 2,
        "agility": 5,
        "stealth": 4,
        "courage": 6,
        "faith": 5,
        "perception": 8,
        "eloquence": 7,
        "status": "Healthy"
    },
    {
        "name": "Julia Strudwick",
        "class": "Druid",
        "health": 7,
        "strength": 4,
        "agility": 6,
        "stealth": 6,
        "courage": 7,
        "faith": 8,
        "perception": 7,
        "eloquence": 6,
        "status": "Healthy"
    },
    {
        "name": "Jay Hurst",
        "class": "Warlock",
        "health": 6,
        "strength": 3,
        "agility": 5,
        "stealth": 7,
        "courage": 7,
        "faith": 6,
        "perception": 7,
        "eloquence": 6,
        "status": "Healthy"
    },
    {
        "name": "Ed Warner",
        "class": "Bard",
        "health": 5,
        "strength": 2,
        "agility": 5,
        "stealth": 4,