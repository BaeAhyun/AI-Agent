export interface ApiError {
  code: string;
  message: string;
  details?: unknown;
}

export interface ApiResponse<T> {
  success: boolean;
  data: T;
  error: ApiError | null;
  request_id: string;
}

export interface Health {
  backend: string;
  database: string;
  ollama: "ready" | "error" | "not_installed";
  model: string;
  models: string[];
}

export interface Agent {
  id: string;
  name: string;
  name_en?: string;
  age: number;
  role: string;
  personality: string;
  speech_style: string;
}

export interface Place {
  id: string;
  name: string;
  name_en?: string;
  description: string;
  metadata: Record<string, unknown>;
}

export interface Plan {
  day: number;
  start_minute: number;
  end_minute: number;
  place_id: string;
  purpose: string;
}

export interface Memory {
  id: number;
  owner_id: string;
  fact: string;
  confidence: number;
  round_id?: number;
}

export interface Relation {
  observer_id: string;
  target_id: string;
  day: number;
  affinity: number;
  caution: number;
  reflection: string;
  evidence_round_ids: number[];
  affinity_delta?: number;
  caution_delta?: number;
}

export interface Simulation {
  id: string;
  status: string;
  current_day: number;
  current_tick: number;
  model: string;
  seed: number;
  last_completed_round_id?: number;
}

export interface Message {
  speaker_id: string;
  content: string;
  sequence: number;
}

export interface Round {
  id: number;
  simulation_id: string;
  day: number;
  tick: number;
  place_id: string;
  participants: string[];
  messages: Message[];
  facts: unknown[];
}

