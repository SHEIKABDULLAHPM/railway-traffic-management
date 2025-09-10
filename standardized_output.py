# standardized_output.py

from typing import List, Dict, Any
from input_parser import build_standardized_data


class DataProvider:
    def __init__(
        self,
        trains_file: str,
        stations_file: str,
        junctions_file: str,
        blocks_file: str,
        live_updates_file: str,
    ):
        # Load and parse all data once during initialization
        self.data = build_standardized_data(
            trains_file,
            stations_file,
            junctions_file,
            blocks_file,
            live_updates_file,
        )

    def get_train_data(self) -> List[Dict[str, Any]]:
        """
        Returns list of dicts describing trains.

        Schema:
        [
            {
                "id": str,                  # Unique Train_ID
                "type": str,                # Train type e.g., "Express", "Local", "Freight"
                "scheduled_time": str,      # Scheduled departure time "HH:MM"
                "actual_time": str,         # Recorded actual departure time "HH:MM"
                "delay": int,               # Delay in minutes
                "priority": int             # Priority ranking integer
            },
            ...
        ]
        """
        return self.data.get("trains", [])

    def get_station_data(self) -> List[Dict[str, Any]]:
        """
        Returns list of dicts describing stations.

        Schema:
        [
            {
                "id": str,             # Station_ID
                "name": str,           # Station name
                "platforms": int       # Number of platforms available
            },
            ...
        ]
        """
        return self.data.get("stations", [])

    def get_junction_data(self) -> List[Dict[str, Any]]:
        """
        Returns list of dicts describing junction stations.

        Schema:
        [
            {
                "station_id": str,     # Station_ID at junction
                "junction_name": str   # Junction name (usually same as station)
            },
            ...
        ]
        """
        return self.data.get("junctions", [])

    def get_block_data(self) -> List[Dict[str, Any]]:
        """
        Returns list of dicts describing track blocks.

        Schema:
        [
            {
                "id": str,             # Block_ID
                "start": str,          # Start Station_ID
                "end": str,            # End Station_ID
                "length_km": float,    # Track length in kilometers
                "signal_start": str,   # Signal status at start e.g., "Yes"/"No"
                "signal_end": str      # Signal status at end e.g., "Yes"/"No"
            },
            ...
        ]
        """
        return self.data.get("blocks", [])

    def get_live_updates(self) -> Dict[str, Any]:
        """
        Returns live updates dict containing:
         - Train_Updates: list of trains with current delay and platform status
         - Station_Status: list of stations with available platforms count

        Schema example:
        {
            "Train_Updates": [
                {
                    "Train_ID": str or int,
                    "Delay_Minutes": int,
                    "Platform": str,
                    "Platform_Status": str
                }, ...
            ],
            "Station_Status": [
                {
                    "Station_ID": str,
                    "Available_Platforms": int
                }, ...
            ]
        }
        """
        return self.data.get("live_updates", {})


# Example usage:
if __name__ == "__main__":
    dp = DataProvider(
        trains_file="trains.csv",
        stations_file="stations.csv",
        junctions_file="junctions.csv",
        blocks_file="blocks.csv",
        live_updates_file="live_updates.json",
    )

    trains = dp.get_train_data()
    stations = dp.get_station_data()
    junctions = dp.get_junction_data()
    blocks = dp.get_block_data()
    live_updates = dp.get_live_updates()

    import pprint

    print("Train Data Sample:")
    pprint.pprint(trains[:2])

    print("\nStation Data Sample:")
    pprint.pprint(stations[:2])

    print("\nJunction Data Sample:")
    pprint.pprint(junctions[:2])

    print("\nBlock Data Sample:")
    pprint.pprint(blocks[:2])

    print("\nLive Updates Sample:")
    pprint.pprint(live_updates)
