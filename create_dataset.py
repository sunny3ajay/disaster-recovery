
from pathlib import Path
import argparse
import csv
import os

parser = argparse.ArgumentParser()
parser.add_argument("--size-mb", type=int, default=5)
parser.add_argument("--output", default="data/sample")
args = parser.parse_args()

if args.size_mb <= 0:
    raise ValueError("Dataset size must be positive.")

base = Path(args.output)
(base / "documents").mkdir(parents=True, exist_ok=True)
(base / "logs").mkdir(parents=True, exist_ok=True)
(base / "images").mkdir(parents=True, exist_ok=True)
(base / "database").mkdir(parents=True, exist_ok=True)

(base / "documents/report.txt").write_text(
    "Disaster Recovery RTO Verification Project\n" * 1000
)

with open(base / "logs/system.log", "w") as f:
    for i in range(10000):
        f.write(f"INFO Recovery test log entry {i}\n")

with open(base / "database/records.csv", "w", newline="") as f:
    writer = csv.writer(f)
    writer.writerow(["ID", "Name", "Department", "Status"])
    for i in range(1, 5001):
        writer.writerow([i, f"Student_{i}", "CSE", "Active"])

# Fill the remaining space with binary data.
target_bytes = args.size_mb * 1024 * 1024
existing_bytes = sum(
    p.stat().st_size for p in base.rglob("*") if p.is_file()
)

remaining = max(0, target_bytes - existing_bytes)

with open(base / "images/image_data.bin", "wb") as f:
    chunk_size = 1024 * 1024
    while remaining > 0:
        amount = min(chunk_size, remaining)
        f.write(os.urandom(amount))
        remaining -= amount

actual_bytes = sum(
    p.stat().st_size for p in base.rglob("*") if p.is_file()
)

print(f"Dataset created: {base}")
print(f"Target size: {args.size_mb} MB")
print(f"Actual size: {actual_bytes / (1024 * 1024):.2f} MB")
