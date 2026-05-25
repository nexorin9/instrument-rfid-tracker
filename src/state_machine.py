from datetime import datetime
from typing import List, Optional, Dict
from .models import PackStatus, RFIDEvent

EVENT_TYPE_TO_STATUS = {
    "in": PackStatus.PENDING_CLEANING,
    "clean": PackStatus.CLEANING,
    "disinfect": PackStatus.DISINFECTING,
    "sterilize": PackStatus.STERILIZING,
    "qc": PackStatus.QC_PASSED,
    "dispatch": PackStatus.DISPATCHED,
    "arrive": PackStatus.ARRIVED,
}

class InstrumentStateMachine:
    def __init__(self, rfid_adapter):
        self.rfid_adapter = rfid_adapter

    def infer_current_status(self, pack_id: str) -> PackStatus:
        events = self.rfid_adapter.get_events_by_pack(pack_id)
        if not events:
            return PackStatus.PENDING_CLEANING
        latest_event_type = events[-1]["event_type"]
        return EVENT_TYPE_TO_STATUS.get(latest_event_type, PackStatus.PENDING_CLEANING)


    def get_status_history(self, pack_id: str) -> List[Dict]:
        events = self.rfid_adapter.get_events_by_pack(pack_id)
        history = []
        for e in events:
            history.append({
                "timestamp": e["timestamp"],
                "location": e["location"],
                "status": EVENT_TYPE_TO_STATUS.get(e["event_type"], PackStatus.PENDING_CLEANING).value,
                "event_type": e["event_type"]
            })
        return history

    def is_pack_delayed(self, pack_id: str, surgery_scheduled_time: datetime, threshold_hours: float = 2.0) -> bool:
        status = self.infer_current_status(pack_id)
        if status == PackStatus.ARRIVED:
            return False
        # 粗略估算：若状态机停在非到位状态，且距离手术不足 threshold_hours，则视为延误
        from datetime import timedelta
        time_to_surgery = (surgery_scheduled_time - datetime.now()).total_seconds() / 3600
        return time_to_surgery <= threshold_hours and time_to_surgery > 0