import time
import sys

target = float(sys.argv[1])
duration = float(sys.argv[2])

duty = target / 50
cycle = 0.1

end = time.monotonic() + duration

while time.monotonic() < end:
    start = time.monotonic()

    while time.monotonic() < min(start + cycle * duty, end):
        pass

    time.sleep(max(0, min(start + cycle, end) - time.monotonic()))

print(f"Workload complete: {target}% for {duration}s")
