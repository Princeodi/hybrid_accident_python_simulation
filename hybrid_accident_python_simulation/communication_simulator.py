from dataclasses import dataclass
import random


@dataclass
class CommunicationResult:
    channel: str
    latency_seconds: float
    delivered: bool
    failover: bool
    failure_reason: str = ""


def transmit_gprs(config, rng: random.Random) -> CommunicationResult:
    # First model primary-network availability.
    if rng.random() < config.gprs_failure_probability:
        return CommunicationResult(
            channel="GPRS",
            latency_seconds=0.0,
            delivered=False,
            failover=False,
            failure_reason="PRIMARY_NETWORK_UNAVAILABLE",
        )

    latency = rng.uniform(
        config.gprs_latency_min,
        config.gprs_latency_max
    )

    delivered = rng.random() < config.gprs_delivery_probability

    return CommunicationResult(
        channel="GPRS",
        latency_seconds=round(latency, 4),
        delivered=delivered,
        failover=False,
        failure_reason="" if delivered else "GPRS_DELIVERY_FAILURE",
    )


def transmit_satellite(config, rng: random.Random) -> CommunicationResult:
    base_latency = rng.uniform(
        config.satellite_latency_min,
        config.satellite_latency_max
    )

    latency = base_latency + config.satellite_extra_delay_seconds
    delivered = rng.random() < config.satellite_delivery_probability

    return CommunicationResult(
        channel="SATELLITE",
        latency_seconds=round(latency, 4),
        delivered=delivered,
        failover=True,
        failure_reason="" if delivered else "SATELLITE_DELIVERY_FAILURE",
    )
