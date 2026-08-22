from statistics import mean


def percentage(numerator: int, denominator: int) -> float:
    if denominator == 0:
        return 0.0
    return (numerator / denominator) * 100.0


def calculate_metrics(records: list[dict]) -> dict:
    total = len(records)

    delivered = sum(1 for r in records if r["delivered"])

    failover_attempts = sum(
        1 for r in records if r["failover"]
    )

    successful_failovers = sum(
        1 for r in records
        if r["failover"] and r["delivered"]
    )

    gprs_records = [
        r for r in records if r["channel"] == "GPRS"
    ]

    satellite_records = [
        r for r in records if r["channel"] == "SATELLITE"
    ]

    idt_values = [r["idt_seconds"] for r in records]
    atd_values = [r["atd_seconds"] for r in records]
    rt_values = [r["response_time_seconds"] for r in records]

    return {
        "total_events": total,
        "delivered_events": delivered,
        "failed_events": total - delivered,

        "packet_delivery_ratio_percent": round(
            percentage(delivered, total), 4
        ),

        "failover_events": failover_attempts,

        "failover_percentage_of_events": round(
            percentage(failover_attempts, total), 4
        ),

        "successful_failovers": successful_failovers,

        "failover_success_rate_percent": round(
            percentage(successful_failovers, failover_attempts), 4
        ),

        "average_idt_seconds": round(
            mean(idt_values), 4
        ) if idt_values else 0.0,

        "average_atd_seconds": round(
            mean(atd_values), 4
        ) if atd_values else 0.0,

        "average_response_time_seconds": round(
            mean(rt_values), 4
        ) if rt_values else 0.0,

        "average_gprs_latency_seconds": round(
            mean([r["atd_seconds"] for r in gprs_records]), 4
        ) if gprs_records else 0.0,

        "average_satellite_latency_seconds": round(
            mean([r["atd_seconds"] for r in satellite_records]), 4
        ) if satellite_records else 0.0,

        "critical_events": sum(
            1 for r in records if r["severity"] == "CRITICAL"
        ),

        "serious_events": sum(
            1 for r in records if r["severity"] == "SERIOUS"
        ),

        "minor_events": sum(
            1 for r in records if r["severity"] == "MINOR"
        ),
    }
