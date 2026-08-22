def classify_severity(speed_kmh: float, impact_g: float) -> str:
    # CRITICAL: speed >= 80 km/h AND impact >= 4 g
    # SERIOUS:  speed >= 60 km/h OR impact >= 3 g
    # MINOR:    otherwise

    if speed_kmh >= 80 and impact_g >= 4:
        return "CRITICAL"

    if speed_kmh >= 60 or impact_g >= 3:
        return "SERIOUS"

    return "MINOR"
