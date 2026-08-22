import csv
import json
from pathlib import Path


EVENT_FIELDS = [
    "event_id",
    "vehicle_id",
    "timestamp_utc",
    "speed_kmh",
    "impact_g",
    "latitude",
    "longitude",
    "severity",
    "channel",
    "failover",
    "delivered",
    "event_time",
    "detected_time",
    "sent_time",
    "received_time",
    "dashboard_time",
    "idt_seconds",
    "atd_seconds",
    "response_time_seconds",
]


def export_event_csv(records: list[dict], path: Path):
    path.parent.mkdir(parents=True, exist_ok=True)

    with path.open("w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(
            f,
            fieldnames=EVENT_FIELDS
        )
        writer.writeheader()
        writer.writerows(records)


def export_summary_csv(summary: dict, path: Path):
    path.parent.mkdir(parents=True, exist_ok=True)

    with path.open("w", newline="", encoding="utf-8") as f:
        writer = csv.writer(f)
        writer.writerow(["Metric", "Value"])

        for key, value in summary.items():
            writer.writerow([key, value])


def export_summary_json(summary: dict, path: Path):
    path.parent.mkdir(parents=True, exist_ok=True)

    with path.open("w", encoding="utf-8") as f:
        json.dump(summary, f, indent=2)
