import time

end_time = time.monotonic() + 10
count = 0

while time.monotonic() < end_time:
    count += 1

print("Workload complete.")
print("Iterations:", count)
