import argparse
import os

from config import SimulationConfig
from simulation_runner import run_simulation


def main():
    parser = argparse.ArgumentParser(
        description="Hybrid IoT Accident Reporting Python Simulation"
    )

    parser.add_argument(
        "--events",
        type=int,
        default=100,
        help="Number of accident events to simulate."
    )

    parser.add_argument(
        "--seed",
        type=int,
        default=20260822,
        help="Random seed for reproducibility."
    )

    parser.add_argument(
        "--gprs-failure",
        type=float,
        default=0.20,
        help="Probability of primary GPRS failure, from 0 to 1."
    )

    parser.add_argument(
        "--firebase-url",
        default=os.getenv("https://hybrid-accident-reporting-default-rtdb.firebaseio.com/", ""),
    )

    args = parser.parse_args()

    if args.events < 1:
        raise SystemExit("--events must be at least 1.")

    if not 0 <= args.gprs_failure <= 1:
        raise SystemExit(
            "--gprs-failure must be between 0 and 1."
        )

    config = SimulationConfig(
        num_events=args.events,
        seed=args.seed,
        gprs_failure_probability=args.gprs_failure,
        firebase_url=args.firebase_url,
    )

    run_dir, records, summary = run_simulation(config)

    print("\nSimulation completed.")
    print(f"Events: {summary['total_events']}")
    print(f"Delivered: {summary['delivered_events']}")
    print(
        f"PDR: "
        f"{summary['packet_delivery_ratio_percent']:.2f}%"
    )

    print(
        "Failover events: "
        f"{summary['failover_events']} "
        f"({summary['failover_percentage_of_events']:.2f}%)"
    )

    print(
        "Failover success rate: "
        f"{summary['failover_success_rate_percent']:.2f}%"
    )

    print(
        "Average IDT: "
        f"{summary['average_idt_seconds']:.3f} s"
    )

    print(
        "Average ATD: "
        f"{summary['average_atd_seconds']:.3f} s"
    )

    print(
        "Average response time: "
        f"{summary['average_response_time_seconds']:.3f} s"
    )

    print(
        f"\nResults saved to: "
        f"{run_dir.resolve()}"
    )


if __name__ == "__main__":
    main()
