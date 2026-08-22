from dataclasses import dataclass
from datetime import datetime, timezone
import random


@dataclass
class AccidentEvent:
    event_id: str
    vehicle_id: str
    event_time: float
    timestamp_utc: str
    speed_kmh: float
    impact_g: float
    latitude: float
    longitude: float


def iso_from_epoch(epoch_seconds: float) -> str:
    return datetime.fromtimestamp(
        epoch_seconds, tz=timezone.utc
    ).isoformat()


def generate_event(index: int, event_time: float, rng: random.Random) -> AccidentEvent:
    speed = round(rng.uniform(20.0, 110.0), 2)
    impact = round(rng.uniform(0.5, 6.0), 2)

    # Simulation coordinates around the ATBU/Bauchi study area.
    latitude = round(rng.uniform(10.25, 10.36), 6)
    longitude = round(rng.uniform(9.72, 9.85), 6)

    return AccidentEvent(
        event_id=f"A{index:03d}",
        vehicle_id=f"V{rng.randint(1, 25):02d}",
        event_time=event_time,
        timestamp_utc=iso_from_epoch(event_time),
        speed_kmh=speed,
        impact_g=impact,
        latitude=latitude,
        longitude=longitude,
    )


def generate_events(count: int, seed: int, interval_seconds: float):
    rng = random.Random(seed)
    start = datetime(
        2026, 8, 22, 10, 0, 0, tzinfo=timezone.utc
    ).timestamp()

    events = []
    for i in range(1, count + 1):
        event_time = start + ((i - 1) * interval_seconds)
        events.append(generate_event(i, event_time, rng))

    return events
