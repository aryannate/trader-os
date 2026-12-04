export type DepState = "ok" | "down";

export interface Status {
  ok: boolean;
  service: string;
  version: string;
  server_time_utc: string;
  market_time_ist: string;
  market: "pre_open" | "open" | "closed" | "holiday" | null;
  feed: { health: "live" | "delayed" | "disconnected"; last_tick: string | null };
  engine: { last_compute: string | null };
  deps: { postgres: DepState; redis: DepState };
}

export async function fetchStatus(signal?: AbortSignal): Promise<Status> {
  const resp = await fetch("/api/v1/status", { signal });
  if (!resp.ok) throw new Error(`status ${resp.status}`);
  return (await resp.json()) as Status;
}
