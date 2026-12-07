import csv
import time
import subprocess
from datetime import datetime, timezone

with open("cpu_shared_trial_windows.csv", "w", newline="") as f:
    writer = csv.writer(f)
    writer.writerow(["trial", "start_utc", "end_utc"])

    for trial in range(1, 11):
        start = datetime.now(timezone.utc).isoformat()

        subprocess.run(["python3", "cpu_workload.py"], check=True)

        end = datetime.now(timezone.utc).isoformat()

        writer.writerow([trial, start, end])
        f.flush()

        print(f"Trial {trial}/10 completed")

        time.sleep(10)

print("All ten trials completed.")
