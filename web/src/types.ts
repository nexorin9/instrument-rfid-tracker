export interface RFIDEvent {
  pack_id: string;
  reader_id: string;
  location: string;
  timestamp: string;
  event_type: string;
}

export interface Surgery {
  surgery_id: string;
  patient_id: string;
  surgery_name: string;
  scheduled_time: string;
  main_surgeon: string;
  required_packs: string[];
  OR_room: string;
}

export interface InstrumentPack {
  pack_id: string;
  pack_name: string;
  category: string;
}

export interface TraceResult {
  location: string;
  probability: number;
  reason: string;
}

export interface DelayReportEntry {
  surgery_id: string;
  scheduled_time: string;
  pack_id: string;
  risk_level: 'high' | 'normal';
  suspected_location: string;
}