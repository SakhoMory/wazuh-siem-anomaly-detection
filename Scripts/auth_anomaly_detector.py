import csv

THRESHOLD = 5

with open("auth_synthetic_test.csv") as f:
    for row in csv.DictReader(f):
        failed = int(row["failed"])
        expected = row["expected_anomaly"] == "True"
        detected = failed >= THRESHOLD

        print(
            f"Window {row['window']}: "
            f"Failures={failed}, "
            f"Detected={detected}, "
            f"Expected={expected}, "
            f"Correct={detected == expected}"
        )
