import csv
import os
import time
from datetime import datetime, timezone

def available_memory_mb():
    with open("/proc/meminfo") as f:
        for line in f:
            if line.startswith("MemAvailable:"):
                return round(int(line.split()[1]) / 1024, 2)

with open("baseline.csv", "a", newline="") as file:
    writer = csv.writer(file)

    for i in range(30):
        timestamp = datetime.now(timezone.utc).isoformat()
        cpu_load = round(os.getloadavg()[0], 2)
        memory_mb = available_memory_mb()

        writer.writerow([timestamp, cpu_load, memory_mb])
        file.flush()

        print(f"{i + 1}/30: CPU load={cpu_load}, RAM={memory_mb} MB")
        time.sleep(10)

print("Baseline collection complete.")
