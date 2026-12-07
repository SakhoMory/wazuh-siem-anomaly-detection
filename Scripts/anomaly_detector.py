import csv
import os
from datetime import datetime, timezone

CPU_MEAN = 0.032
CPU_STD = 0.044
RAM_MEAN = 689.18
RAM_STD = 5.38

def get_available_ram():
    with open("/proc/meminfo") as f:
        for line in f:
            if line.startswith("MemAvailable:"):
                return int(line.split()[1]) / 1024

cpu = os.getloadavg()[0]
ram = get_available_ram()

cpu_z = (cpu - CPU_MEAN) / CPU_STD
ram_z = (ram - RAM_MEAN) / RAM_STD

timestamp = datetime.now(timezone.utc).isoformat()

anomaly = abs(cpu_z) > 3 or abs(ram_z) > 3

with open("anomaly_results.csv", "a", newline="") as f:
    writer = csv.writer(f)
    if f.tell() == 0:
        writer.writerow([
            "timestamp", "cpu_load", "ram_mb",
            "cpu_z", "ram_z", "anomaly"
        ])
    writer.writerow([
        timestamp, round(cpu, 3), round(ram, 2),
        round(cpu_z, 2), round(ram_z, 2), anomaly
    ])

print("CPU load:", round(cpu, 3))
print("Available RAM:", round(ram, 2), "MB")
print("CPU Z-score:", round(cpu_z, 2))
print("RAM Z-score:", round(ram_z, 2))
print("Anomaly detected:", anomaly)
