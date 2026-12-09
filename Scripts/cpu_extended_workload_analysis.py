import csv
from pathlib import Path

path = Path(__file__).resolve().parent.parent / "Data" / "cpu_extended_workload_trials.csv"

trials = {}

with open(path, newline="") as f:
    for row in csv.DictReader(f):
        key = (int(row["nominal_load"]), int(row["trial"]))
        trials.setdefault(key, []).append(
            (row["timestamp"], float(row["cpu_percent"]))
        )

def detected(values, threshold, required):
    streak = 0
    for value in values:
        streak = streak + 1 if value > threshold else 0
        if streak >= required:
            return True
    return False

methods = [(3.81, 1), (3.3, 1), (3.81, 2), (3.81, 3)]
names = ["Original", "99th percentile",
         "Two consecutive", "Three consecutive"]

totals = [0] * 4

print("Load Trial Samples Original P99 Two Three")

for (load, trial), records in sorted(trials.items()):
    values = [v for t, v in sorted(records)]
    results = [detected(values, th, n) for th, n in methods]

    for i, result in enumerate(results):
        totals[i] += int(result)

    print(load, trial, len(values),
          *["YES" if r else "NO" for r in results])

print()

for name, total in zip(names, totals):
    print(f"{name}: {total}/{len(trials)} "
          f"({100 * total / len(trials):.2f}%)")