from datetime import datetime, timedelta
from typing import List, Dict, Optional

# 各处理环节典型时长（小时）
PROCESS_DURATION_BASELINE = {
    "清洗区": 1.5,
    "消毒区": 1.0,
    "灭菌区": 2.5,
    "质检区": 0.5,
    "下收区": 0.5,
}

class TracebackEngine:
    def __init__(self, rfid_adapter, cssd_adapter, state_machine):
        self.rfid_adapter = rfid_adapter
        self.cssd_adapter = cssd_adapter
        self.state_machine = state_machine

    def traceback(self, pack_id: str, surgery_scheduled_time: datetime) -> List[Dict]:
        events = self.rfid_adapter.get_events_by_pack(pack_id)
        if not events:
            return [{"location": "未知", "probability": 1.0, "reason": "无RFID记录"}]

        latest_event = events[-1]
        latest_location = latest_event["location"]
        latest_time = datetime.fromisoformat(latest_event["timestamp"])
        now = datetime.now()

        # 计算距离上次事件过去多久
        elapsed_hours = (now - latest_time).total_seconds() / 3600

        results = []
        # 若在某个节点停留时长超过基线时长 × 1.5，推测滞留
        for location, baseline in PROCESS_DURATION_BASELINE.items():
            if latest_location == location:
                if elapsed_hours > baseline * 1.5:
                    results.append({
                        "location": location,
                        "probability": 0.7,
                        "reason": f"在{location}已停留{elapsed_hours:.1f}小时，超过基线{baseline}小时"
                    })
                else:
                    # 正常流程，推测已到下一节点
                    locations = list(PROCESS_DURATION_BASELINE.keys())
                    idx = locations.index(location)
                    if idx + 1 < len(locations):
                        next_location = locations[idx + 1]
                        results.append({
                            "location": next_location,
                            "probability": 0.6,
                            "reason": f"按正常流程应已转入{next_location}"
                        })

        # 若包已在手术室（已到位）
        if latest_location == "手术室" or latest_event.get("event_type") == "arrive":
            results.append({
                "location": "手术室（已到位）",
                "probability": 0.95,
                "reason": "RFID 记录显示包已在手术室"
            })

        # 若包仍在"灭菌区"且距离手术不足 3 小时，标记高危
        if latest_location == "灭菌区":
            time_to_surgery = (surgery_scheduled_time - now).total_seconds() / 3600
            if time_to_surgery < 3:
                results.insert(0, {
                    "location": "灭菌区（高危）",
                    "probability": 0.85,
                    "reason": f"灭菌过程通常需{PROCESS_DURATION_BASELINE['灭菌区']}小时，距离手术仅剩{time_to_surgery:.1f}小时"
                })

        return sorted(results, key=lambda x: x["probability"], reverse=True)