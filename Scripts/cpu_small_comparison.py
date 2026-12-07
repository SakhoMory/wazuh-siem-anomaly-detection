import csv
import json
from datetime import datetime

THRESHOLD = 3.81

def load_records(filename):
    records = []
    with open(filename) as f:
        for line in f:
            event = json.loads(line)
            if event.get("agent", {}).get("id") != "001":
                continue
            raw = event["full_log"]
            try:
                data = json.loads(raw[raw.index("{"):])
            except ValueError:
                print("Skipped non-CPU record:", raw)
                continue
            records.append(data)
    return records

events = load_records("cpu_small_events.jsonl")
alerts = load_records("cpu_small_alerts.jsonl")

alert_times = {a["timestamp"] for a in alerts}

with open("cpu_small_trial_windows.csv") as f:
    trials = list(csv.DictReader(f))

with open("cpu_small_comparison.csv", "w", newline="") as f:
    writer = csv.writer(f)
    writer.writerow([
        "trial", "samples", "max_cpu",
        "python_detected", "wazuh_detected"
    ])

    for trial in trials:
        start = datetime.fromisoformat(trial["start_utc"])
        end = datetime.fromisoformat(trial["end_utc"])

        samples = [
            e for e in events
            if start <= datetime.fromisoformat(e["timestamp"]) <= end
        ]

        if not samples:
            row = [trial["trial"], 0, "", "N/A", "N/A"]
        else:
            peak = max(e["cpu_percent"] for e in samples)
            python_detected = any(
                e["cpu_percent"] > THRESHOLD for e in samples
            )
            wazuh_detected = any(
                e["timestamp"] in alert_times for e in samples
            )

            row = [
                trial["trial"], len(samples), peak,
                python_detected, wazuh_detected
            ]

        writer.writerow(row)
        print(row)
