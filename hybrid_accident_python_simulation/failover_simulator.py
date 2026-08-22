from communication_simulator import transmit_gprs, transmit_satellite


def route_event(config, rng):
    # Models the Node-RED Failover Switch:
    # GPRS is attempted first. If unavailable/fails, use satellite.

    gprs = transmit_gprs(config, rng)

    if gprs.delivered:
        return gprs

    satellite = transmit_satellite(config, rng)
    return satellite
