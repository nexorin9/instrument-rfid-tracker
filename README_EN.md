# Surgical Instrument Pack RFID Status Tracking & Delay Warning System

## Project Overview

In daily operating room operations, head nurses often face the pain point of instrument packs going missing, causing surgical delays. This system integrates RFID event logs, CSSD sterilization records, and surgical attending schedules to build an instrument pack state machine. When a surgery is approaching but the pack has not arrived, it automatically triggers a traceback engine that outputs a checklist of "where the pack is most likely currently at" in the processing pipeline.

## Core Features

- **Multi-source Data Alignment**: RFID events + CSSD sterilization records + surgical schedule tables working in tandem
- **Instrument Pack State Machine**: 7-state transition (Pending Wash → Washing → Disinfecting → Sterilizing → Quality Check → Collected → In Position)
- **Delay Traceback Engine**: When a pack is delayed, reverse-infer its most likely current location by chronological history
- **CLI + Web Dashboard Dual Touchpoints**: CLI for daily head nurse queries, Web dashboard for real-time operating room display

## Tech Stack

- Python (core engine + CLI)
- TypeScript/Node.js (Web dashboard API + visualization)

## Quick Start

### 1. Install Python Dependencies

```bash
cd instrument-rfid-tracker
pip install -r requirements.txt
```

### 2. Generate Simulated Data

```bash
python data/generate_rfid_data.py
```

### 3. Use CLI Tools

```bash
# Query instrument pack status
python -m src.cli status --pack-id PK-001

# Trace instrument pack location
python -m src.cli trace --pack-id PK-001 --surgery-id SUR-001

# Query upcoming surgeries
python -m src.cli upcoming --hours 24

# Generate delay risk report
python -m src.cli delay-report --hours 6
```

### 4. Start Web Dashboard

```bash
cd web
npm install
npm run build
npm start
# Open http://localhost:3000/templates/dashboard.html
```

## Project Structure

```
instrument-rfid-tracker/
├── src/
│   ├── models.py          # Data model definitions
│   ├── rfid_adapter.py     # RFID data adapter layer
│   ├── cssd_adapter.py    # CSSD data adapter layer
│   ├── schedule_adapter.py # Surgical schedule data adapter layer
│   ├── state_machine.py   # Instrument pack state machine engine
│   ├── traceback_engine.py # Delay traceback engine
│   ├── risk_level.py      # Delay level assessment
│   └── cli.py             # CLI main entry point
├── web/
│   ├── src/
│   │   ├── index.ts       # Express server entry point
│   │   ├── routes.ts      # API routes
│   │   └── types.ts       # Shared type definitions
│   └── package.json
├── data/
│   ├── generate_rfid_data.py # Simulated data generator
│   └── simulated_data.json   # Simulated data file
├── templates/
│   └── dashboard.html     # Web dashboard page
├── bin/
│   └── instrument-tracker # CLI executable script
├── docs/
│   └── cli-guide.md       # CLI usage guide
├── README.md
└── requirements.txt
```

## Core Module Description

### Data Adapter Layers

- `rfid_adapter.py`: Reads RFID event logs (from Alien/Impinj and other readers)
- `cssd_adapter.py`: Reads CSSD sterilization records (from Guoyao Technology/Jieming and other systems)
- `schedule_adapter.py`: Reads HIS surgical schedule table

### Business Engine

- `state_machine.py`: Infers current instrument pack status based on RFID event types
- `traceback_engine.py`: When a pack is delayed, trace back to its most likely location using historical processing duration baselines
- `risk_level.py`: Comprehensively assesses delay risk level based on remaining time to surgery and the pack's current status

## Usage Scenarios

1. **Head Nurse Daily Query**: Use CLI to check the current status of an instrument pack
2. **Operating Room Dashboard**: Start Web dashboard for full-screen display of delay risks and surgical schedules
3. **IT Operations & Maintenance**: Monitor RFID Reader online status

## Disclaimer

This system is for internal simulation and validation purposes only and does not replace actual medical device management systems. All data is artificially generated.

## One-Click Startup

```bash
# CLI shortcut commands
./run_cli.sh          # Linux/macOS
.\run_cli.bat         # Windows

# Web Dashboard
cd web && ./start.sh  # Linux/macOS
cd web && start.bat   # Windows
```

---

## Support the Author

If you find this project helpful, feel free to buy me a coffee! ☕

![Buy Me a Coffee](buymeacoffee.png)

**Buy me a coffee (crypto)**

| Chain | Address |
|-------|---------|
| BTC | `bc1qc0f5tv577z7yt59tw8sqaq3tey98xehy32frzd` |
| ETH / USDT | `0x3b7b6c47491e4778157f0756102f134d05070704` |
| SOL | `6Xuk373zc6x6XWcAAuqvbWW92zabJdCmN3CSwpsVM6sd` |
