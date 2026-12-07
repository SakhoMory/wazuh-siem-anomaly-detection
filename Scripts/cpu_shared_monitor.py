import psutil
import json
from datetime import datetime, timezone

cpu = psutil.cpu_percent(interval=1)

print(json.dumps({
    "timestamp": datetime.now(timezone.utc).isoformat(),
    "cpu_percent": cpu,
    "threshold": 3.81,
    "anomaly": cpu > 3.81
}))
