# 手术器械包 RFID 状态追踪与延误预警系统

## 项目简介

在手术室日常运营中，护士长经常面临「找不到器械包」导致手术延误的痛点。本系统对接 RFID 事件日志、CSSD 灭菌记录与手术主刀排班表，建立器械包状态机，当手术临近但包未到位时，自动触发倒查引擎，输出「包当前最可能在哪个处理节点」的排查清单。

## 核心功能

- **多源数据对齐**：RFID 事件 + CSSD 灭菌记录 + 手术排班表三方联动
- **器械包状态机**：7 状态流转（待清洗→清洗中→消毒中→灭菌中→质检中→已下收→已到位）
- **延误倒查引擎**：当包未到位时，按时间倒序推测当前最可能位置
- **CLI + Web 大屏双触点**：CLI 供护士长日常查询，Web 大屏供手术室实时展示

## 技术栈

- Python（核心引擎 + CLI）
- TypeScript/Node.js（Web 大屏 API + 可视化）

## 快速开始

### 1. 安装 Python 依赖

```bash
cd instrument-rfid-tracker
pip install -r requirements.txt
```

### 2. 生成模拟数据

```bash
python data/generate_rfid_data.py
```

### 3. 使用 CLI 工具

```bash
# 查询器械包状态
python -m src.cli status --pack-id PK-001

# 倒查器械包位置
python -m src.cli trace --pack-id PK-001 --surgery-id SUR-001

# 查询即将进行的手术
python -m src.cli upcoming --hours 24

# 生成延误风险报告
python -m src.cli delay-report --hours 6
```

### 4. 启动 Web 大屏

```bash
cd web
npm install
npm run build
npm start
# 打开 http://localhost:3000/templates/dashboard.html
```

## 项目结构

```
instrument-rfid-tracker/
├── src/
│   ├── models.py          # 数据模型定义
│   ├── rfid_adapter.py     # RFID 数据适配层
│   ├── cssd_adapter.py    # CSSD 数据适配层
│   ├── schedule_adapter.py # 手术排班数据适配层
│   ├── state_machine.py   # 器械包状态机引擎
│   ├── traceback_engine.py # 延误倒查引擎
│   ├── risk_level.py      # 延误等级判断
│   └── cli.py             # CLI 主入口
├── web/
│   ├── src/
│   │   ├── index.ts       # Express 服务器入口
│   │   ├── routes.ts      # API 路由
│   │   └── types.ts       # 共享类型定义
│   └── package.json
├── data/
│   ├── generate_rfid_data.py # 模拟数据生成器
│   └── simulated_data.json   # 模拟数据文件
├── templates/
│   └── dashboard.html     # Web 大屏页面
├── bin/
│   └── instrument-tracker # CLI 可执行脚本
├── docs/
│   └── cli-guide.md       # CLI 使用指南
├── README.md
└── requirements.txt
```

## 核心模块说明

### 数据适配层

- `rfid_adapter.py`：读取 RFID 事件日志（来自 Alien/Impinj 等 Reader）
- `cssd_adapter.py`：读取 CSSD 灭菌记录（来自国药科技/洁盟等系统）
- `schedule_adapter.py`：读取 HIS 手术排班表

### 业务引擎

- `state_machine.py`：基于 RFID 事件类型推断器械包当前状态
- `traceback_engine.py`：当包延误时，结合历史处理时长基线倒查最可能位置
- `risk_level.py`：基于时间到手术的剩余量和器械包当前状态综合判断延误等级

## 使用场景

1. **护士长日常查询**：使用 CLI 查询某器械包当前状态
2. **手术室大屏**：启动 Web 大屏，全屏展示延误风险和手术排班
3. **信息科运维**：监控 RFID Reader 在线状态

## 免责声明

本系统仅供内部模拟验证使用，不替代真实医疗器械管理系统。所有数据均为模拟生成。

## 一键启动

```bash
# CLI 快捷命令
./run_cli.sh          # Linux/macOS
.\run_cli.bat         # Windows

# Web 大屏
cd web && ./start.sh  # Linux/macOS
cd web && start.bat   # Windows
```

---

## 支持作者

如果您觉得这个项目对您有帮助，欢迎打赏支持！
Wechat:gdgdmp
![Buy Me a Coffee](buymeacoffee.png)

**Buy me a coffee (crypto)**

| 币种 | 地址 |
|------|------|
| BTC | `bc1qc0f5tv577z7yt59tw8sqaq3tey98xehy32frzd` |
| ETH / USDT | `0x3b7b6c47491e4778157f0756102f134d05070704` |
| SOL | `6Xuk373zc6x6XWcAAuqvbWW92zabJdCmN3CSwpsVM6sd` |