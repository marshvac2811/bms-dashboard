"""
points.py — BMS Point Definitions

Defines a standard set of BMS monitoring points for a typical mid-size
commercial HVAC plant — analog points (temperatures, pressures, levels)
with normal operating ranges and alarm thresholds, and digital/status
points (run/stop/fault) with expected states.

This mirrors a real BMS points schedule as would appear in a project's
I/O points list / sequence of operations document.
"""

# Analog points: (point_id, label, equipment_group, unit, normal_min, normal_max, alarm_low, alarm_high)
ANALOG_POINTS = [
    {"id": "AHU1_SAT", "label": "AHU-1 Supply Air Temp", "group": "AHU-1", "unit": "°C",
     "normal_min": 12, "normal_max": 16, "alarm_low": 10, "alarm_high": 18},
    {"id": "AHU1_RAT", "label": "AHU-1 Return Air Temp", "group": "AHU-1", "unit": "°C",
     "normal_min": 22, "normal_max": 26, "alarm_low": 18, "alarm_high": 30},
    {"id": "AHU2_SAT", "label": "AHU-2 Supply Air Temp", "group": "AHU-2", "unit": "°C",
     "normal_min": 12, "normal_max": 16, "alarm_low": 10, "alarm_high": 18},
    {"id": "AHU2_RAT", "label": "AHU-2 Return Air Temp", "group": "AHU-2", "unit": "°C",
     "normal_min": 22, "normal_max": 26, "alarm_low": 18, "alarm_high": 30},
    {"id": "CH1_CHWST", "label": "Chiller-1 CHW Supply Temp", "group": "Chiller-1", "unit": "°C",
     "normal_min": 6, "normal_max": 8, "alarm_low": 4, "alarm_high": 12},
    {"id": "CH1_CHWRT", "label": "Chiller-1 CHW Return Temp", "group": "Chiller-1", "unit": "°C",
     "normal_min": 11, "normal_max": 14, "alarm_low": 8, "alarm_high": 18},
    {"id": "CH2_CHWST", "label": "Chiller-2 CHW Supply Temp", "group": "Chiller-2", "unit": "°C",
     "normal_min": 6, "normal_max": 8, "alarm_low": 4, "alarm_high": 12},
    {"id": "PP1_DP", "label": "Primary Pump-1 Discharge Pressure", "group": "Pump-1", "unit": "bar",
     "normal_min": 2.5, "normal_max": 3.5, "alarm_low": 1.5, "alarm_high": 4.5},
    {"id": "DUCT_SP", "label": "Duct Static Pressure", "group": "AHU-1", "unit": "Pa",
     "normal_min": 200, "normal_max": 350, "alarm_low": 100, "alarm_high": 450},
    {"id": "CT_LEVEL", "label": "Cooling Tower Basin Level", "group": "Cooling Tower", "unit": "%",
     "normal_min": 60, "normal_max": 90, "alarm_low": 30, "alarm_high": 95},
]

# Digital/status points: (point_id, label, equipment_group, expected_state, possible_states)
DIGITAL_POINTS = [
    {"id": "AHU1_FAN", "label": "AHU-1 Fan Status", "group": "AHU-1",
     "expected": "Run", "states": ["Run", "Stop", "Fault"]},
    {"id": "AHU2_FAN", "label": "AHU-2 Fan Status", "group": "AHU-2",
     "expected": "Run", "states": ["Run", "Stop", "Fault"]},
    {"id": "CH1_STATUS", "label": "Chiller-1 Status", "group": "Chiller-1",
     "expected": "Run", "states": ["Run", "Standby", "Fault"]},
    {"id": "CH2_STATUS", "label": "Chiller-2 Status", "group": "Chiller-2",
     "expected": "Standby", "states": ["Run", "Standby", "Fault"]},
    {"id": "PP1_STATUS", "label": "Primary Pump-1 Status", "group": "Pump-1",
     "expected": "Run", "states": ["Run", "Standby", "Fault"]},
    {"id": "PP2_STATUS", "label": "Primary Pump-2 Status", "group": "Pump-2",
     "expected": "Standby", "states": ["Run", "Standby", "Fault"]},
]


def all_point_ids():
    return [p["id"] for p in ANALOG_POINTS] + [p["id"] for p in DIGITAL_POINTS]


def get_analog_point(point_id):
    return next((p for p in ANALOG_POINTS if p["id"] == point_id), None)


def get_digital_point(point_id):
    return next((p for p in DIGITAL_POINTS if p["id"] == point_id), None)
