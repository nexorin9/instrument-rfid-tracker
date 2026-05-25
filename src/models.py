from dataclasses import dataclass, field
from datetime import datetime
from typing import Optional, List
from enum import Enum

class PackStatus(Enum):
    PENDING_CLEANING = "待清洗"
    CLEANING = "清洗中"
    DISINFECTING = "消毒中"
    STERILIZING = "灭菌中"
    QC_PASSED = "质检中"
    DISPATCHED = "已下收"
    ARRIVED = "已到位"

@dataclass
class RFIDEvent:
    pack_id: str
    reader_id: str
    location: str
    timestamp: datetime
    event_type: str  # in/out/clean/disinfect/sterilize/qc/dispatch/arrive


@dataclass
class CSSDRecord:
    pack_id: str
    process_type: str  # clean/disinfect/sterilize
    operator: str
    start_time: datetime
    end_time: datetime
    result: str  # pass/fail
    machine_id: str

@dataclass
class ScheduleSurgery:
    surgery_id: str
    patient_id: str
    surgery_name: str
    scheduled_time: datetime
    main_surgeon: str
    required_packs: List[str]
    OR_room: str

@dataclass
class InstrumentPack:
    pack_id: str
    pack_name: str
    category: str  # 普外/骨科/心外等
    current_status: PackStatus
    last_rfid_event: Optional[RFIDEvent] = None
    estimated_arrival: Optional[datetime] = None