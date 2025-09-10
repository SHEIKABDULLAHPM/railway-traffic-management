import csv
import json
from typing import List, Dict, Any
from dataclasses import dataclass, asdict, field
from datetime import datetime


@dataclass
class Train:
    id: str
    type: str
    scheduled_time: str
    actual_time: str
    delay: int
    priority: int


@dataclass
class Station:
    id: str
    name: str
    platforms: int


@dataclass
class Junction:
    station_id: str
    junction_name: str


@dataclass
class Block:
    id: str
    start: str
    end: str
    length_km: float = field(default=None)
    signal_start: str = field(default=None)
    signal_end: str = field(default=None)


def read_csv(file_path: str) -> List[Dict[str, str]]:
    with open(file_path, mode='r', newline='', encoding='utf-8') as f:
        return list(csv.DictReader(f))


def read_json(file_path: str) -> Dict[str, Any]:
    with open(file_path, 'r', encoding='utf-8') as f:
        return json.load(f)


def validate_time(time_str: str) -> bool:
    try:
        datetime.strptime(time_str, "%H:%M")
        return True
    except ValueError:
        return False


def validate_train_type(train_type: str) -> bool:
    return train_type in {"Express", "Local", "Freight"}


def build_train_updates_map(live_updates: Dict[str, Any]) -> Dict[str, Dict[str, Any]]:
    return {str(upd["Train_ID"]): upd for upd in live_updates.get("Train_Updates", [])}


def parse_trains(file_path: str, live_updates: Dict[str, Any]) -> List[Train]:
    rows = read_csv(file_path)
    train_updates_map = build_train_updates_map(live_updates)
    trains = []

    for row in rows:
        train_id = str(row.get("Train_ID") or row.get("`") or "").strip()
        train_type = row.get("Train_Type")
        scheduled = row.get("Scheduled_Departure_Time")
        actual = row.get("Actual_Departure_Time")
        priority = row.get("Priority")

        # Validate mandatory fields
        if not (train_id and train_type and scheduled and actual and priority):
            raise ValueError(f"Missing required field in train data: {row}")

        if not validate_train_type(train_type):
            raise ValueError(f"Invalid train type '{train_type}' in train ID {train_id}")

        if not (validate_time(scheduled) and validate_time(actual)):
            raise ValueError(f"Invalid time format in train ID {train_id}")

        delay = train_updates_map.get(train_id, {}).get("Delay_Minutes", 0)
        if delay is None or not isinstance(delay, int):
            delay = 0

        trains.append(
            Train(
                id=train_id,
                type=train_type,
                scheduled_time=scheduled,
                actual_time=actual,
                delay=delay,
                priority=int(priority)
            )
        )
    return trains


def parse_stations(file_path: str) -> List[Station]:
    rows = read_csv(file_path)
    stations = []

    for row in rows:
        station_id = row.get("Station_ID")
        name = row.get("Station_Name")
        platforms = row.get("Platforms")

        if not (station_id and name and platforms):
            raise ValueError(f"Missing required field in stations data: {row}")

        stations.append(Station(
            id=station_id.strip(),
            name=name.strip(),
            platforms=int(platforms)
        ))
    return stations


def parse_junctions(file_path: str) -> List[Junction]:
    rows = read_csv(file_path)
    junctions = []

    for row in rows:
        station_id = row.get("Station_ID")
        junction_name = row.get("Junction_Name")

        if not (station_id and junction_name):
            raise ValueError(f"Missing required field in junctions data: {row}")

        junctions.append(Junction(
            station_id=station_id.strip(),
            junction_name=junction_name.strip()
        ))
    return junctions


def parse_blocks(file_path: str) -> List[Block]:
    rows = read_csv(file_path)
    blocks = []

    for row in rows:
        block_id = row.get("Block_ID")
        start = row.get("Start_Station")
        end = row.get("End_Station")

        if not (block_id and start and end):
            raise ValueError(f"Missing required field in blocks data: {row}")

        length_km = float(row.get("Length_km", 0)) if row.get("Length_km") else None
        signal_start = row.get("Signal_At_Start")
        signal_end = row.get("Signal_At_End")

        blocks.append(Block(
            id=block_id.strip(),
            start=start.strip(),
            end=end.strip(),
            length_km=length_km,
            signal_start=signal_start.strip() if signal_start else None,
            signal_end=signal_end.strip() if signal_end else None
        ))
    return blocks


def parse_live_updates(file_path: str) -> Dict[str, Any]:
    data = read_json(file_path)
    if not ("Train_Updates" in data and "Station_Status" in data):
        raise ValueError("Invalid live_updates.json format: Missing 'Train_Updates' or 'Station_Status'")
    return data


def build_standardized_data(trains_file: str, stations_file: str, junctions_file: str, blocks_file: str, live_updates_file: str) -> Dict[str, Any]:
    live_updates = parse_live_updates(live_updates_file)
    trains = parse_trains(trains_file, live_updates)
    stations = parse_stations(stations_file)
    junctions = parse_junctions(junctions_file)
    blocks = parse_blocks(blocks_file)

    return {
        "trains": [asdict(train) for train in trains],
        "stations": [asdict(station) for station in stations],
        "junctions": [asdict(junction) for junction in junctions],
        "blocks": [asdict(block) for block in blocks],
        "live_updates": live_updates
    }


if __name__ == "__main__":
    import pprint

    data = build_standardized_data(
        trains_file="trains.csv",
        stations_file="stations.csv",
        junctions_file="junctions.csv",
        blocks_file="blocks.csv",
        live_updates_file="live_updates.json"
    )
    pprint.pprint(data)
