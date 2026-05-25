import json
from datetime import datetime
from typing import List, Optional
from pathlib import Path

class CSSDAdapter:
    def __init__(self, data_path: str):
        self.data_path = data_path
        self._records = []
        self._load()

    def _load(self):
        with open(self.data_path, "r", encoding="utf-8") as f:
            raw = json.load(f)
        # 模拟 CSSD 记录（实际从 CSSD 系统接口读取）
        self._records = raw.get("cssd_records", [])


    def get_records_by_pack(self, pack_id: str) -> List[dict]:
        return [r for r in self._records if r.get("pack_id") == pack_id]

    def get_latest_record(self, pack_id: str) -> Optional[dict]:
        records = self.get_records_by_pack(pack_id)
        if not records:
            return None
        return max(records, key=lambda r: r["end_time"])