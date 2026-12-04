import { useEffect, useState } from "react";

import { fetchStatus, type Status } from "../api/status";

type Load = { state: "loading" } | { state: "ready"; status: Status } | { state: "error" };

/** Phase 0 blank shell: proves the web build is served and can reach the API. */
export function App() {
  const [load, setLoad] = useState<Load>({ state: "loading" });

  useEffect(() => {
    const ctrl = new AbortController();
    fetchStatus(ctrl.signal)
      .then((status) => setLoad({ state: "ready", status }))
      .catch(() => {
        if (!ctrl.signal.aborted) setLoad({ state: "error" });
      });
    return () => ctrl.abort();
  }, []);

  return (
    <div className="flex h-full flex-col">
      <header className="flex items-center justify-between border-b border-border bg-surface-1 px-6 py-3">
        <span className="font-bold tracking-tight">Market Flow Board</span>
        <ApiBadge load={load} />
      </header>
      <main className="flex-1" data-testid="shell-main" />
      <footer className="border-t border-border px-6 py-2 text-xs text-text-muted">
        Internal use only. Labels describe computed scores, not recommendations.
      </footer>
    </div>
  );
}

function ApiBadge({ load }: { load: Load }) {
  if (load.state === "loading") return <span className="text-xs text-text-muted">API ...</span>;
  if (load.state === "error") return <span className="text-xs text-bear">API unreachable</span>;
  const { status } = load;
  return (
    <span className="num text-xs text-text-muted" data-testid="api-status">
      <span className={status.ok ? "text-bull" : "text-bear"}>{status.ok ? "API ok" : "API degraded"}</span>
      {" · "}pg {status.deps.postgres} · redis {status.deps.redis} · v{status.version}
    </span>
  );
}
