# BMS Alarm & Trend Monitoring Dashboard

A Python/Flask dashboard demonstrating Building Management System (BMS)
alarm evaluation and trend logging logic, built on a realistic points list
for a typical mid-size commercial HVAC plant.

## Why this exists

Real BMS platforms (Honeywell, Siemens, Johnson Controls, Schneider, etc.)
monitor hundreds of points continuously, evaluate each against defined
thresholds, and surface active alarms while logging historical trends. This
project implements the same core logic — points list definition, threshold
evaluation, alarm classification, and trend history — as a working, testable
application, rather than a static mockup.

**This uses simulated sensor data**, not a live BACnet/Modbus connection —
the goal is to demonstrate the monitoring and alarm-evaluation logic
architecture, which is directly transferable to a real point integration.

## What it monitors

A realistic points list covering:

- **Analog points:** AHU supply/return air temps, chiller CHW supply/return
  temps, pump discharge pressure, duct static pressure, cooling tower basin
  level — each with defined normal operating ranges and alarm thresholds
- **Digital/status points:** AHU fan status, chiller status, pump status —
  each with an expected state (Run/Standby) and fault detection

## How alarm evaluation works

Each reading is classified as:
- **Normal** — within the defined normal operating range
- **Marginal** — outside normal range but within alarm thresholds (early warning)
- **Alarm** — beyond the alarm threshold, or a digital point reporting Fault

Every reading round is logged to SQLite with a timestamp, building a trend
history viewable in the dashboard's log table.

## Tech stack

- **Backend:** Python 3, Flask
- **Database:** SQLite (trend log storage)
- **Frontend:** Server-rendered Jinja2 template, vanilla CSS (no build step)

## Getting started

```bash
git clone https://github.com/<your-username>/bms-dashboard.git
cd bms-dashboard
pip install -r requirements.txt
python app.py
```

Open **http://127.0.0.1:5004** in your browser. Click "Refresh Readings" to
simulate a new reading round and see the alarm evaluation and trend log update.

## Project structure

```
bms-dashboard/
├── app.py              # Flask routes
├── points.py             # BMS points list definitions (analog + digital)
├── simulate.py            # Reading simulation + alarm evaluation logic
├── db.py                   # SQLite trend log storage
├── requirements.txt
└── templates/
    └── index.html            # Dashboard: alarms, current readings, trend log
```

## Roadmap / possible extensions

- Real BACnet/Modbus integration for live point data
- Historical trend charts (not just tabular log)
- Alarm acknowledgment and priority levels
- Email/SMS alarm notification

## License

MIT — free to use and adapt.
