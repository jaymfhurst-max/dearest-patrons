import json
import os
import threading
import time
import random
from datetime import datetime
from flask import Flask, render_template, jsonify
from quest_engine import QUEST, ADVENTURERS, EVENTS, LOG_FILE

app = Flask(__name__)

# ── BACKGROUND ENGINE ─────────────────────────────────────────────────────────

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

def engine_loop():
    while True:
        log = load_log()
        event = generate_event(log)
        if event:
            log.append(event)
            save_log(log)
            print(f"[{event['timestamp']}] {event['text']}")
        time.sleep(15)

def start_engine():
    thread = threading.Thread(target=engine_loop, daemon=True)
    thread.start()

# ── ROUTES ────────────────────────────────────────────────────────────────────

@app.route("/")
def index():
    return render_template("index.html", quest=QUEST, adventurers=ADVENTURERS)

@app.route("/events")
def events():
    return jsonify(load_log())

# ── START ─────────────────────────────────────────────────────────────────────

start_engine()

if __name__ == "__main__":
    app.run(debug=False)