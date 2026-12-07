import csv
import time
import subprocess
from datetime import datetime, timezone

with open("cpu_small_trial_windows.csv", "w", newline="") as f:
    writer = csv.writer(f)
    writer.writerow([
        "trial", "target_cpu", "duration",
        "start_utc", "end_utc"
    ])

    trial = 0

    for target in [5, 10, 20]:
        for repeat in range(5):
            trial += 1
            start = datetime.now(timezone.utc).isoformat()

            subprocess.run([
                "python3", "cpu_small_workload.py",
                str(target), "3"
            ], check=True)

            end = datetime.now(timezone.utc).isoformat()

            writer.writerow([trial, target, 3, start, end])
            f.flush()

            print(f"Trial {trial}/15 completed")
            time.sleep(10)

print("All 15 trials completed.")
