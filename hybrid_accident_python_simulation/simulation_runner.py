import random

from accident_generator import generate_events
from severity_classifier import classify_severity
from failover_simulator import route_event
from cloud_logger import CloudLogger
from performance_metrics import calculate_metrics
from results_export import (
    export_event_csv,
    export_summary_csv,
    export_summary_json,
)


def run_simulation(config):
    rng = random.Random(config.seed)

    events = generate_events(
        count=config.num_events,
        seed=config.seed,
        interval_seconds=config.event_interval_seconds,
    )

    run_dir = (
        config.results_root /
        f"run_{config.num_events}"
    )

    run_dir.mkdir(
        parents=True,
        exist_ok=True
    )

    cloud_logger = CloudLogger(
        output_file=run_dir / "event_results.jsonl",
        firebase_url=config.firebase_url,
    )

    records = []

    for event in events:
        severity = classify_severity(
            event.speed_kmh,
            event.impact_g
        )

        detected_time = (
            event.event_time +
            rng.uniform(
                config.detection_delay_min,
                config.detection_delay_max,
            )
        )

        communication = route_event(
            config,
            rng
        )

        sent_time = detected_time

        received_time = (
            sent_time +
            communication.latency_seconds
        )

        cloud_delay = rng.uniform(
            config.cloud_processing_delay_min,
            config.cloud_processing_delay_max,
        )

        dashboard_delay = rng.uniform(
            config.dashboard_delay_min,
            config.dashboard_delay_max,
        )

        dashboard_time = (
            received_time +
            cloud_delay +
            dashboard_delay
        )

        record = {
            "event_id": event.event_id,
            "vehicle_id": event.vehicle_id,
            "timestamp_utc": event.timestamp_utc,
            "speed_kmh": event.speed_kmh,
            "impact_g": event.impact_g,
            "latitude": event.latitude,
            "longitude": event.longitude,
            "severity": severity,
            "channel": communication.channel,
            "failover": communication.failover,
            "delivered": communication.delivered,

            "event_time": round(event.event_time, 4),
            "detected_time": round(detected_time, 4),
            "sent_time": round(sent_time, 4),
            "received_time": round(received_time, 4),
            "dashboard_time": round(dashboard_time, 4),

            "idt_seconds": round(
                detected_time - event.event_time,
                4
            ),

            "atd_seconds": round(
                received_time - sent_time,
                4
            ),

            "response_time_seconds": round(
                dashboard_time - event.event_time,
                4
            ),
        }

        records.append(record)
        cloud_logger.log(record)

    summary = calculate_metrics(records)

    export_event_csv(
        records,
        run_dir / "event_results.csv"
    )

    export_summary_csv(
        summary,
        run_dir / "summary_results.csv"
    )

    export_summary_json(
        summary,
        run_dir / "summary.json"
    )

    return run_dir, records, summary
