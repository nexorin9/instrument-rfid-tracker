from datetime import datetime, timedelta
from typing import Literal

def calculate_risk_level(pack_status: str, surgery_scheduled_time: datetime, now: datetime = None) -> Literal["red", "yellow", "green"]:
    if now is None:
        now = datetime.now()
    time_to_surgery = (surgery_scheduled_time - now).total_seconds() / 3600
    if pack_status == "已到位":
        return "green"
    if time_to_surgery <= 1:
        return "red"
    if time_to_surgery <= 3:
        return "yellow"
    return "green"