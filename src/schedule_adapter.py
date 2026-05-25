import json
from datetime import datetime, timedelta
from typing import List, Optional


class ScheduleAdapter:
    def __init__(self, data_path: str):
        self.data_path = data_path
        self._surgeries = []
        self._load()

    def _load(self):
        with open(self.data_path, "r", encoding="utf-8") as f:
            raw = json.load(f)
        self._surgeries = raw.get("surgeries", [])

    def get_upcoming_surgeries(self, hours: int = 24) -> List[dict]:
        now = datetime.now()
        cutoff = now + timedelta(hours=hours)
        result = []
        for s in self._surgeries:
            st = datetime.fromisoformat(s["scheduled_time"])
            if now <= st <= cutoff:
                result.append(s)
        return sorted(result, key=lambda s: s["scheduled_time"])

    def get_surgery_by_id(self, surgery_id: str) -> Optional[dict]:
        for s in self._surgeries:
            if s["surgery_id"] == surgery_id:
                return s
        return None