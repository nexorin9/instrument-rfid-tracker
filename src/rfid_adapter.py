import json
from datetime import datetime
from typing import List, Optional

class RFIDAdapter:
    def __init__(self, data_path: str):
        self.data_path = data_path
        self._events = []
        self._load()

    def _load(self):
        with open(self.data_path, "r", encoding="utf-8") as f:
            raw = json.load(f)
        self._events = raw.get("rfid_events", [])

    def get_events_by_pack(self, pack_id: str) -> List[dict]:
        return sorted(
            [e for e in self._events if e["pack_id"] == pack_id],
            key=lambda e: e["timestamp"]
        )

    def get_latest_event(self, pack_id: str) -> Optional[dict]:
        events = self.get_events_by_pack(pack_id)
        if not events:
            return None
        return events[-1]

    def get_events_in_time_range(self, pack_id: str, hours: int = 24) -> List[dict]:
        from datetime import timedelta
        now = datetime.now()
        cutoff = now - timedelta(hours=hours)
        events = self.get_events_by_pack(pack_id)
        return [e for e in events if datetime.fromisoformat(e["timestamp"]) >= cutoff]