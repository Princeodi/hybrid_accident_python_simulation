from dataclasses import dataclass
from pathlib import Path


@dataclass
class SimulationConfig:
    num_events: int = 100
    seed: int = 20260822

    event_interval_seconds: float = 10.0
    detection_delay_min: float = 0.5
    detection_delay_max: float = 1.5

    gprs_failure_probability: float = 0.20
    gprs_latency_min: float = 0.60
    gprs_latency_max: float = 1.00

    # The Node-RED simulation used a 5-second extra satellite delay.
    satellite_extra_delay_seconds: float = 5.0
    satellite_latency_min: float = 0.60
    satellite_latency_max: float = 1.00

    gprs_delivery_probability: float = 0.99
    satellite_delivery_probability: float = 0.99

    cloud_processing_delay_min: float = 0.20
    cloud_processing_delay_max: float = 0.60
    dashboard_delay_min: float = 0.20
    dashboard_delay_max: float = 0.60

    # Leave empty for local-only simulation.
    firebase_url: str = "https://hybrid-accident-reporting-default-rtdb.firebaseio.com/"

    results_root: Path = Path("results")
