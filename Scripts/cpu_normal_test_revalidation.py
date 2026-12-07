import csv
import psutil
from datetime import datetime, timezone

with open("cpu_normal_test_revalidation.csv", "w", newline="") as f:
    writer = csv.writer(f)
    writer.writerow(["timestamp", "cpu_percent"])

    for i in range(300):
        cpu = psutil.cpu_percent(interval=1)
        timestamp = datetime.now(timezone.utc).isoformat()
        writer.writerow([timestamp, cpu])
        f.flush()
        print(f"Sample {i+1}/30: {cpu}%")

print("CPU baseline collection complete.")
