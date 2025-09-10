from standardized_output import DataProvider
import pprint

def test_mock_data():
    dp = DataProvider(
        trains_file="Trains.csv",
        stations_file="Stations.csv",
        junctions_file="Junctions.csv",
        blocks_file="Blocks.csv",
        live_updates_file="Live_Updates.json"
    )
    
    trains = dp.get_train_data()
    stations = dp.get_station_data()
    junctions = dp.get_junction_data()
    blocks = dp.get_block_data()
    live_updates = dp.get_live_updates()

    print("Trains:")
    pprint.pprint(trains)
    print("Stations:")
    pprint.pprint(stations)
    print("Junctions:")
    pprint.pprint(junctions)
    print("Blocks:")
    pprint.pprint(blocks)
    print("Live Updates:")
    pprint.pprint(live_updates)

    # Simple assertions to check required fields for DPS/GA
    assert all("id" in t and "priority" in t for t in trains), "Train data missing required fields"
    assert len(stations) >= 1, "No station data loaded"
    assert len(blocks) >= 1, "No block data loaded"
    assert "Train_Updates" in live_updates, "Live updates missing train updates"

    print("Mock data test passed successfully.")

if __name__ == "__main__":
    test_mock_data()
