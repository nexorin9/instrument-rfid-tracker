#!/usr/bin/env python3
import argparse
import json
import sys
from datetime import datetime
from pathlib import Path
from .rfid_adapter import RFIDAdapter
from .cssd_adapter import CSSDAdapter
from .schedule_adapter import ScheduleAdapter
from .state_machine import InstrumentStateMachine
from .traceback_engine import TracebackEngine
from rich.console import Console
from rich.table import Table
from rich.panel import Panel
from rich import print as rprint

console = Console()

def main():
    parser = argparse.ArgumentParser(description="手术器械包 RFID 状态追踪与延误预警系统")
    sub = parser.add_subparsers(dest="cmd")

    p_status = sub.add_parser("status", help="查询器械包当前状态")
    p_status.add_argument("--pack-id", required=True, help="器械包ID")

    p_trace = sub.add_parser("trace", help="倒查器械包位置")
    p_trace.add_argument("--pack-id", required=True, help="器械包ID")
    p_trace.add_argument("--surgery-id", required=True, help="关联手术ID")

    p_upcoming = sub.add_parser("upcoming", help="查询即将进行的手术")
    p_upcoming.add_argument("--hours", type=int, default=24, help="查询时间范围（小时）")


    p_delay = sub.add_parser("delay-report", help="生成延误风险报告")
    p_delay.add_argument("--hours", type=int, default=6, help="手术预警窗口（小时）")

    args = parser.parse_args()
    data_path = Path(__file__).parent.parent / "data" / "simulated_data.json"

    if args.cmd == "status":
        rfid = RFIDAdapter(str(data_path))
        sm = InstrumentStateMachine(rfid)
        status = sm.infer_current_status(args.pack_id)
        history = sm.get_status_history(args.pack_id)
        console.print(Panel(f"[bold]器械包 {args.pack_id}[/bold] 当前状态：[cyan]{status.value}[/cyan]"))
        table = Table(show_header=True)
        table.add_column("时间")
        table.add_column("位置")
        table.add_column("状态")
        for h in history[-5:]:
            table.add_row(h["timestamp"], h["location"], h["status"])
        console.print(table)

    elif args.cmd == "trace":
        rfid = RFIDAdapter(str(data_path))
        cssd = CSSDAdapter(str(data_path))
        sched = ScheduleAdapter(str(data_path))
        sm = InstrumentStateMachine(rfid)
        engine = TracebackEngine(rfid, cssd, sm)
        surgery = sched.get_surgery_by_id(args.surgery_id)
        if not surgery:
            console.print("[red]未找到手术记录[/red]")
            return
        st = surgery["scheduled_time"] if isinstance(surgery["scheduled_time"], datetime) else datetime.fromisoformat(surgery["scheduled_time"])
        results = engine.traceback(args.pack_id, st)
        console.print(Panel(f"[bold]器械包 {args.pack_id} 倒查结果[/bold]"))
        table = Table(show_header=True)
        table.add_column("推测位置")
        table.add_column("概率")
        table.add_column("依据")
        for r in results:
            table.add_row(r["location"], f"{r['probability']:.0%}", r["reason"])
        console.print(table)

    elif args.cmd == "upcoming":
        sched = ScheduleAdapter(str(data_path))
        surgeries = sched.get_upcoming_surgeries(args.hours)
        console.print(Panel(f"[bold]未来 {args.hours} 小时手术排班[/bold]"))
        table = Table(show_header=True)
        table.add_column("手术ID")
        table.add_column("名称")
        table.add_column("时间")
        table.add_column("主刀")
        table.add_column("所需器械包")
        for s in surgeries:
            table.add_row(s["surgery_id"], s["surgery_name"], s["scheduled_time"], s["main_surgeon"], ", ".join(s["required_packs"]))
        console.print(table)

    elif args.cmd == "delay-report":
        rfid = RFIDAdapter(str(data_path))
        sched = ScheduleAdapter(str(data_path))
        sm = InstrumentStateMachine(rfid)
        cssd = CSSDAdapter(str(data_path))
        engine = TracebackEngine(rfid, cssd, sm)
        surgeries = sched.get_upcoming_surgeries(args.hours)
        console.print(Panel(f"[bold]延误风险报告（{args.hours}小时窗口）[/bold]"))
        table = Table(show_header=True)
        table.add_column("手术")
        table.add_column("时间")
        table.add_column("器械包")
        table.add_column("延误风险")
        table.add_column("推测位置")
        from datetime import datetime as dt
        for s in surgeries:
            st = s["scheduled_time"] if isinstance(s["scheduled_time"], dt) else dt.fromisoformat(s["scheduled_time"])
            for pack_id in s["required_packs"]:
                if sm.is_pack_delayed(pack_id, st, threshold_hours=2.0):
                    trace = engine.traceback(pack_id, st)
                    location = trace[0]["location"] if trace else "未知"
                    table.add_row(s["surgery_id"], s["scheduled_time"], pack_id, "[red]高风险[/red]", location)
                else:
                    table.add_row(s["surgery_id"], s["scheduled_time"], pack_id, "[green]正常[/green]", "已到位")
        console.print(table)

    else:
        parser.print_help()


if __name__ == "__main__":
    main()