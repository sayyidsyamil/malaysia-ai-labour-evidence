import csv
import hashlib
import io
import json
from datetime import datetime, timezone
from pathlib import Path
from urllib.request import urlopen

ROOT = Path(__file__).resolve().parents[1]
NAMES = ("lfs_month", "lfs_month_youth")


def main():
    destination = ROOT / "data/refresh" / datetime.now(timezone.utc).strftime("%Y%m%dT%H%M%SZ")
    destination.mkdir(parents=True, exist_ok=False)
    manifest = {"retrieved_at_utc": datetime.now(timezone.utc).isoformat(), "datasets": {}}
    for name in NAMES:
        url = f"https://storage.dosm.gov.my/labour/{name}.csv"
        with urlopen(url, timeout=45) as response:
            content = response.read()
        rows = list(csv.DictReader(io.StringIO(content.decode("utf-8-sig"))))
        if not rows or "date" not in rows[0]:
            raise ValueError(f"Invalid CSV from {url}")
        (destination / f"{name}.csv").write_bytes(content)
        manifest["datasets"][name] = {"url": url, "sha256": hashlib.sha256(content).hexdigest(), "rows": len(rows), "latest_observation": max(row["date"] for row in rows)}
    (destination / "manifest.json").write_text(json.dumps(manifest, indent=2) + "\n")
    print(f"New snapshot saved separately: {destination.relative_to(ROOT)}; frozen analysis inputs unchanged")


if __name__ == "__main__":
    main()
