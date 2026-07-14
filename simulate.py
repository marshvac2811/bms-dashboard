"""
simulate.py — Reading Simulation

Generates simulated live sensor readings for each defined BMS point.
Most readings fall within the normal operating range; a small percentage
are deliberately generated outside normal range (but not always alarm-level)
or at alarm-level, to demonstrate realistic alarm behavior rather than a
dashboard that never alarms.
"""
import random
import points as pts


def simulate_analog_reading(point: dict) -> float:
    """Generate a simulated analog value. ~75% normal range, ~15% marginal
    (outside normal but not alarm), ~10% alarm-level."""
    roll = random.random()
    span = point["normal_max"] - point["normal_min"]

    if roll < 0.75:
        # Normal range
        value = random.uniform(point["normal_min"], point["normal_max"])
    elif roll < 0.90:
        # Marginal — just outside normal but inside alarm thresholds
        if random.random() < 0.5:
            value = random.uniform(point["alarm_low"], point["normal_min"])
        else:
            value = random.uniform(point["normal_max"], point["alarm_high"])
    else:
        # Alarm-level — beyond threshold
        if random.random() < 0.5:
            value = point["alarm_low"] - random.uniform(0.1, span * 0.3 + 0.5)
        else:
            value = point["alarm_high"] + random.uniform(0.1, span * 0.3 + 0.5)

    return round(value, 2)


def simulate_digital_reading(point: dict) -> str:
    """Generate a simulated status. ~85% expected state, ~15% other states
    (including Fault where applicable)."""
    if random.random() < 0.85:
        return point["expected"]
    other_states = [s for s in point["states"] if s != point["expected"]]
    return random.choice(other_states)


def evaluate_analog_alarm(point: dict, value: float) -> str:
    """Returns 'Normal', 'Marginal', or 'Alarm'."""
    if value < point["alarm_low"] or value > point["alarm_high"]:
        return "Alarm"
    if value < point["normal_min"] or value > point["normal_max"]:
        return "Marginal"
    return "Normal"


def evaluate_digital_alarm(point: dict, state: str) -> str:
    """Returns 'Normal' or 'Alarm'."""
    if state == "Fault":
        return "Alarm"
    if state != point["expected"]:
        return "Marginal"
    return "Normal"


def generate_all_readings() -> list:
    """Generates one simulated reading round for every defined point.
    Returns a list of dicts ready for DB storage / display."""
    readings = []

    for point in pts.ANALOG_POINTS:
        value = simulate_analog_reading(point)
        alarm_status = evaluate_analog_alarm(point, value)
        readings.append({
            "point_id": point["id"],
            "label": point["label"],
            "group": point["group"],
            "type": "analog",
            "value": value,
            "unit": point["unit"],
            "alarm_status": alarm_status,
        })

    for point in pts.DIGITAL_POINTS:
        state = simulate_digital_reading(point)
        alarm_status = evaluate_digital_alarm(point, state)
        readings.append({
            "point_id": point["id"],
            "label": point["label"],
            "group": point["group"],
            "type": "digital",
            "value": state,
            "unit": "",
            "alarm_status": alarm_status,
        })

    return readings
