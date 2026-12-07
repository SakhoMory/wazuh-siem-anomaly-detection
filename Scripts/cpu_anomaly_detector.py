import psutil
import csv
from datetime import datetime, timezone

THRESHOLD = 3.81

cpu = psutil.cpu_percent(interval=1)
anomaly = cpu > THRESHOLD
timestamp = datetime.now(timezone.utc).isoformat()

with open("cpu_detection_results.csv", "a+", newline="") as f:
    writer = csv.writer(f)
    if f.tell() == 0:
        writer.writerow(["timestamp", "cpu_percent",
                         "threshold", "anomaly"])
    writer.writerow([timestamp, cpu, THRESHOLD, anomaly])

print(f"CPU utilization: {cpu}%")
print(f"Threshold: {THRESHOLD}%")
print(f"Anomaly detected: {anomaly}")
