import csv
import time
import psutil
import subprocess
from datetime import datetime, timezone

THRESHOLD = 3.81

with open("cpu_repeated_trials.csv", "w", newline="") as f:
    writer = csv.writer(f)
    writer.writerow(["trial", "timestamp", "cpu_percent",
                     "threshold", "anomaly"])

    for trial in range(1, 11):
        process = subprocess.Popen(["python3", "cpu_workload.py"])
        time.sleep(2)

        cpu = psutil.cpu_percent(interval=1)
        anomaly = cpu > THRESHOLD

        writer.writerow([
            trial,
            datetime.now(timezone.utc).isoformat(),
            cpu, THRESHOLD, anomaly
        ])
        f.flush()

        print(f"Trial {trial}/10: CPU={cpu}%, Anomaly={anomaly}")

        process.wait()
        time.sleep(5)
