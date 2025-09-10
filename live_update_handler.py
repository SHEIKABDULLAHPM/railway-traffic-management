# live_update_handler.py

import json
import time
from threading import Thread, Lock
from typing import Dict, Any


class LiveUpdateHandler:
    def __init__(self, live_updates_file: str, refresh_interval_sec: int = 10):
        self.live_updates_file = live_updates_file
        self.refresh_interval = refresh_interval_sec
        self.live_updates_data: Dict[str, Any] = {}
        self.lock = Lock()
        self._stop_flag = False
        self._thread = Thread(target=self._refresh_loop, daemon=True)

    def start(self):
        """Start background thread to refresh live updates periodically."""
        self._stop_flag = False
        self._thread.start()

    def stop(self):
        """Stop the background refresh thread."""
        self._stop_flag = True
        self._thread.join()

    def _refresh_loop(self):
        while not self._stop_flag:
            try:
                with open(self.live_updates_file, "r", encoding="utf-8") as f:
                    data = json.load(f)
                with self.lock:
                    self.live_updates_data = data
                # Optionally print refresh info or log it
                # print(f"Live updates refreshed at {time.strftime('%X')}")
            except Exception as e:
                print(f"Error loading live updates: {e}")
            time.sleep(self.refresh_interval)

    def get_live_updates(self) -> Dict[str, Any]:
        """Return the latest live updates safely."""
        with self.lock:
            # Return a copy to avoid external modification
            return json.loads(json.dumps(self.live_updates_data))

    def update_train_delay(self, train_id: str, delay: int):
        """Optional: Update delay for a specific train in memory."""
        with self.lock:
            for train_update in self.live_updates_data.get("Train_Updates", []):
                if str(train_update.get("Train_ID")) == str(train_id):
                    train_update["Delay_Minutes"] = delay
                    return True
            # If train_id not found, add it
            self.live_updates_data.setdefault("Train_Updates", []).append({
                "Train_ID": train_id,
                "Delay_Minutes": delay,
                "Platform": None,
                "Platform_Status": None
            })
            return True


# Example usage:
if __name__ == "__main__":
    handler = LiveUpdateHandler("live_updates.json", refresh_interval_sec=5)
    handler.start()

    try:
        while True:
            live_data = handler.get_live_updates()
            print(f"Current live updates snapshot (trains count: {len(live_data.get('Train_Updates', []))})")
            time.sleep(10)
    except KeyboardInterrupt:
        handler.stop()
        print("Live update handler stopped.")
