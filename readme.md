```markdown
# Railway Traffic Management - Data & Input Layer

## Overview

This module provides structured railway input data parsing for the GA, DPS, and Simulation components. It reads standardized CSV and JSON files containing train schedules, station details, block sections, and live updates. The parser validates, processes, and outputs clean Python objects to ensure consistency and ease of integration across the project.

---

## Data Files and Schema

### 1. `trains.csv`

Contains train schedule and priority details.

| Column                | Description                              | Example    |
|-----------------------|----------------------------------------|------------|
| Train_ID              | Unique train identifier (string/number) | 101        |
| Train_Type            | Type of train (Express / Local / Freight) | Express    |
| Scheduled_Departure_Time | Scheduled departure time (HH:MM)       | 08:00      |
| Actual_Departure_Time  | Actual departure time (HH:MM)           | 08:10      |
| Priority              | Numeric priority level (integer)        | 1          |

---

### 2. `stations.csv`

Details for stations including available platforms.

| Column      | Description                 | Example   |
|-------------|-----------------------------|-----------|
| Station_ID  | Unique station identifier   | S1        |
| Station_Name| Human-readable station name | Alpha     |
| Platforms   | Number of platforms         | 3         |

---

### 3. `junctions.csv`

(Optionally) identifies stations where multiple lines meet.

| Column      | Description                 | Example   |
|-------------|-----------------------------|-----------|
| Station_ID  | Station identifier          | S2        |
| Junction_Name| Junction name              | Beta      |

---

### 4. `blocks.csv`

Describes track sections between stations and signal presence.

| Column        | Description                      | Example |
|---------------|---------------------------------|---------|
| Block_ID      | Unique block section identifier | B1      |
| Start_Station | Starting station ID              | S1      |
| End_Station   | Ending station ID                | S2      |
| Length_km     | Length of block in kilometers   | 12      |
| Signal_At_Start| Signal at start (Yes/No)        | Yes     |
| Signal_At_End | Signal at end (Yes/No)           | Yes     |

---

### 5. `live_updates.json`

Current real-time update info on delays and platform statuses.

```
{
  "Train_Updates": [
    {
      "Train_ID": 101,
      "Delay_Minutes": 10,
      "Platform": "S1-P1",
      "Platform_Status": "Occupied"
    }
  ],
  "Station_Status": [
    {
      "Station_ID": "S1",
      "Available_Platforms": 2
    }
  ]
}
```

---

## How to Use `input_parser.py`

### Import and Build Standardized Data

```
from input_parser import build_standardized_data

data = build_standardized_data(
    trains_file="trains.csv",
    stations_file="stations.csv",
    junctions_file="junctions.csv",
    blocks_file="blocks.csv",
    live_updates_file="live_updates.json"
)
```

### Access Parsed Data

```
trains = data["trains"]         # List of trains with delays and priorities
stations = data["stations"]     # Station info with platform counts
junctions = data["junctions"]   # Junction station details
blocks = data["blocks"]         # Track block segments and signals
live_updates = data["live_updates"]  # Up-to-date delays and platform occupancy
```

### Data Format

Each list contains dictionaries with keys matching the CSV/JSON column names. Time fields are strings formatted as `"HH:MM"`. Delays are integers in minutes. Platform statuses are strings (`"Occupied"` or `"Free"`).

---

## Live Updates Refresh (Optional)

For dynamic systems, implement a background reloader to refresh `live_updates.json` every few seconds to keep GA and Simulation working with the latest data.

---

## Validation and Errors

- The parser checks for required fields and valid time formats (HH:MM).
- Train types are validated to be one of `Express`, `Local`, or `Freight`.
- Missing critical data or format errors raise exceptions.

---

## Summary

This module acts as the **data bridge**, providing consistent, clean, and validated railway input data for downstream AI scheduling, decision support, and real-time simulations. Keeping these schemas fixed ensures smooth team integration and system reliability.

---

## Contact

For questions or support, contact the data/input layer engineer (Member 1).

---

*End of README.md*
```

***
