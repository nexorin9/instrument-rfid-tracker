# CLI 命令参考

## 环境准备

```bash
pip install -r requirements.txt
python data/generate_rfid_data.py
```

## 常用命令

### status — 查询器械包状态

```bash
python -m src.cli status --pack-id PK-001
```

输出示例：
```
╭──────────────────────────────────────────────────╮
│  器械包 PK-001 当前状态：灭菌中                    │
╰──────────────────────────────────────────────────╯
```


### trace — 倒查器械包位置

```bash
python -m src.cli trace --pack-id PK-001 --surgery-id SUR-001
```

### upcoming — 查询即将进行的手术

```bash
python -m src.cli upcoming --hours 24
```

### delay-report — 延误风险报告

```bash
python -m src.cli delay-report --hours 6
```