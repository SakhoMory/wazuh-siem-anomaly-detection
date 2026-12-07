from pathlib import Path

log_file = Path("ssh_authentication_baseline.log")

successful = 0
failed = 0

for line in log_file.read_text().splitlines():
    if "Accepted password" in line:
        successful += 1
    elif "Failed password" in line:
        failed += 1

print("Successful logins:", successful)
print("Failed logins:", failed)
print("Total authentication events:", successful + failed)
