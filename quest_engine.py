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
        "courage": 6,
        "faith": 4,
        "perception": 7,
        "eloquence": 9,
        "status": "Healthy"
    },
    {
        "name": "Mira Coldfen",
        "class": "Barbarian",
        "health": 10,
        "strength": 10,
        "agility": 4,
        "stealth": 1,
        "courage": 9,
        "faith": 1,
        "perception": 3,
        "eloquence": 2,
        "status": "Healthy"
    },
]

# ── EVENT TEMPLATES ───────────────────────────────────────────────────────────

EVENTS = [
    "The party makes good progress along the road east of {location}. Ed notes the silence of the birds.",
    "Dan spots movement in the treeline. The party halts. After a long moment, a deer steps into the road and watches them before vanishing into the undergrowth.",
    "Julia scouts ahead and returns with news of a bridge — old stone, but holding. The crossing will be straightforward.",
    "Rain begins to fall. Jay draws his hood and mutters something under his breath. The road turns to mud underfoot.",
    "The party camps for the night at the base of Thornback Pass. Mira takes first watch. The fire is small and close.",
    "In the grey of early morning the party breaks camp and begins the climb. The pass is steeper than the maps suggested.",
    "Julia finds tracks on the path — booted feet, more than one person, heading the same direction. No more than a day old.",
    "At the summit of Thornback Pass the wind is fierce. Below, the Ashwood Valley spreads out dark and vast. Ed is already writing.",
    "The descent is treacherous. Julia slips on wet stone and catches herself on Mira's arm. No harm done, but the mood is quieter now.",
    "The trees of the Ashwood close in around the path. The light changes. What little conversation there was dies away.",
    "Jay drops back to walk beside Julia. Whatever passes between them is too quiet to hear. Ed watches but does not ask.",
    "The ruins are visible now through the trees — low walls, dark stone, older than anything with a name still living.",
    "Mira draws her weapon. Not from any threat she can see, but because the silence has a shape to it. The others follow her lead.",
    "The entrance to the underground is a gap in the earth between two fallen columns. Cold air rises from it. Dan goes first.",
    "Below ground. The torchlight makes strange shapes on the walls. Something drips, somewhere ahead. The party moves slowly.",
]

# ── ENGINE ────────────────────────────────────────────────────────────────────

LOG_FILE = "quest_log.json"

def load_log():
    if os.path.exists(LOG_FILE):
        with open(LOG_FILE, "r") as f:
            return json.load(f)
    return []

def save_log(log):
    with open(LOG_FILE, "w") as f:
        json.dump(log, f, indent=2)

def generate_event(log):
    used = {e["text"] for e in log}
    remaining = [e for e in EVENTS if e not in used]
    if not remaining:
        return None
    text = random.choice(remaining)
    text = text.replace("{location}", QUEST["location"])
    return {
        "timestamp": datetime.now().strftime("%H:%M"),
        "text": text
    }

def run():
    print("Quest engine running. Press Ctrl+C to stop.")
    while True:
        log = load_log()
        event = generate_event(log)
        if event:
            log.append(event)
            save_log(log)
            print(f"[{event['timestamp']}] {event['text']}")
        else:
            print("All events exhausted.")
            break
        time.sleep(30)

if __name__ == "__main__":
    run()