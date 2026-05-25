import { Router, Request, Response } from 'express';
import * as fs from 'fs';
import * as path from 'path';

const router = Router();


function readSharedData() {
  const dataPath = path.join(__dirname, '..', '..', 'data', 'simulated_data.json');
  return JSON.parse(fs.readFileSync(dataPath, 'utf-8'));
}

// GET /api/status/:packId
router.get('/api/status/:packId', (req: Request, res: Response) => {
  const { packId } = req.params;
  const data = readSharedData();
  const events = (data.rfid_events || []).filter((e: any) => e.pack_id === packId);
  if (!events.length) {
    res.json({ pack_id: packId, status: '未知', history: [] });
    return;
  }
  const latest = events[events.length - 1];
  const statusMap: Record<string, string> = {
    in: '待清洗', clean: '清洗中', disinfect: '消毒中',
    sterilize: '灭菌中', qc: '质检中', dispatch: '已下收', arrive: '已到位'
  };
  res.json({ pack_id: packId, status: statusMap[latest.event_type] || '未知', latest_event: latest });
});

// GET /api/trace/:packId/:surgeryId
router.get('/api/trace/:packId/:surgeryId', (req: Request, res: Response) => {
  const { packId, surgeryId } = req.params;
  const data = readSharedData();
  const surgery = (data.surgeries || []).find((s: any) => s.surgery_id === surgeryId);
  if (!surgery) {
    res.status(404).json({ error: '手术记录未找到' });
    return;
  }
  // 简化倒查逻辑（实际调用 Python CLI）
  res.json({ pack_id: packId, surgery_id: surgeryId, trace_results: [{ location: '灭菌区（高危）', probability: 0.85, reason: '模拟数据' }] });
});

// GET /api/upcoming?hours=24
router.get('/api/upcoming', (req: Request, res: Response) => {
  const hours = parseInt(req.query.hours as string) || 24;
  const data = readSharedData();
  res.json({ surgeries: data.surgeries || [], hours });
});


// GET /api/delay-report?hours=6
router.get('/api/delay-report', (req: Request, res: Response) => {
  const hours = parseInt(req.query.hours as string) || 6;
  const data = readSharedData();
  // 返回简化延误报告
  res.json({ delay_report: [], hours, note: '数据来自模拟数据文件' });
});

export default router;