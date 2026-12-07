import csv
import math
from pathlib import Path
path = Path(__file__).resolve().parent.parent / "Data" / "wazuh_extended_cpu_baseline.csv"
with open(path) as f:
    values = [float(r["cpu_percent"]) for r in csv.DictReader(f)]
# Chronological calibration and evaluation split
mid = len(values) // 2
calibration = sorted(values[:mid])
evaluation = values[mid:]
p99 = calibration[math.ceil(0.99 * len(calibration)) - 1]
def consecutive(data, threshold, required):
    count = 0
    streak = 0
    for value in data:
        streak = streak + 1 if value > threshold else 0
        if streak >= required:
            count += 1
    return count
results = [
    ("Original threshold", 3.81, 1),
    ("99th percentile", p99, 1),
    ("Two consecutive samples", 3.81, 2),
    ("Three consecutive samples", 3.81, 3)
]
print("Total observations:", len(values))
print("Calibration samples:", len(calibration))
print("Evaluation samples:", len(evaluation))
print("99th percentile threshold:", p99)
print()
for name, threshold, required in results:
    count = consecutive(evaluation, threshold, required)
    rate = 100 * count / len(evaluation)
    print(name)
    print("  Threshold:", threshold)
    print("  Flagged samples:", count)
    print(f"  Estimated FPR: {rate:.4f}%")
    print()
