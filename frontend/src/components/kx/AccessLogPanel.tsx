import { useEffect, useState } from "react";
import { useQuery, useQueryClient } from "@tanstack/react-query";
import { RefreshCw, Download, RotateCcw, Loader2 } from "lucide-react";
import { Button } from "@/components/ui/button";
import { useSession } from "@/lib/session";
import type { LogResponse } from "@/api/types";
import { LogRow } from "./LogRows";

function useVisible() {
  const [v, setV] = useState(true);
  useEffect(() => {
    const on = () => setV(document.visibilityState === "visible");
    document.addEventListener("visibilitychange", on);
    return () => document.removeEventListener("visibilitychange", on);
  }, []);
  return v;
}

export function useLog(paused: boolean) {
  const { call, epoch, persona } = useSession();
  const visible = useVisible();
  return useQuery({
    queryKey: ["log", epoch, persona?.id],
    queryFn: () => call<LogResponse>("/api/log?limit=60"),
    refetchInterval: !paused && visible ? 10_000 : false,
  });
}

export function AccessLogPanel({ paused, session }: { paused: boolean; session: string | undefined }) {
  const { call } = useSession();
  const qc = useQueryClient();
  const log = useLog(paused);
  const entries = log.data?.entries ?? [];
  const allowed = entries.filter((e) => e.decision === "allowed").length;
  const [busy, setBusy] = useState(false);

  return (
    <div className="flex h-full min-h-0 flex-col">
      <div className="mb-3 space-y-2">
        <div className="flex items-center justify-between">
          <h2 className="font-semibold">Zugriffsprotokoll</h2>
          <Button variant="ghost" size="icon" aria-label="Aktualisieren" onClick={() => void log.refetch()}>
            <RefreshCw className={`size-4 ${log.isFetching ? "animate-spin" : ""}`} />
          </Button>
        </div>
        <p className="font-mono text-[11px] text-muted-foreground">Sitzung: {log.data?.session ?? session ?? "–"}</p>
        <div className="flex flex-wrap gap-2">
          <Button size="sm" variant="secondary" disabled={busy} onClick={async () => {
            setBusy(true);
            try {
              await call<{ session: string }>("/api/session/new", { method: "POST" });
              await qc.invalidateQueries({ queryKey: ["whoami"] });
              await qc.invalidateQueries({ queryKey: ["log"] });
            } finally { setBusy(false); }
          }}>{busy ? <Loader2 className="size-3.5 animate-spin" /> : <RotateCcw className="size-3.5" />}Neue Sitzung starten</Button>
          <Button size="sm" variant="secondary" disabled={!entries.length} onClick={() => {
            const blob = new Blob([JSON.stringify({ session: log.data?.session, entries }, null, 2)], { type: "application/json" });
            const a = document.createElement("a");
            a.href = URL.createObjectURL(blob);
            a.download = `zugriffsprotokoll-${log.data?.session ?? "sitzung"}.json`;
            a.click();
            URL.revokeObjectURL(a.href);
          }}><Download className="size-3.5" />Als JSON exportieren</Button>
        </div>
        <p className="text-sm"><span className="text-success">{allowed} erlaubt</span>, <span className="text-danger">{entries.length - allowed} verweigert</span></p>
      </div>
      <div className="min-h-0 flex-1 overflow-y-auto pb-24">
        {log.isPending && <div className="glass shimmer h-24" />}
        {log.error && <p className="text-sm text-muted-foreground">Protokoll konnte nicht geladen werden.</p>}
        {log.data && entries.length === 0 && <p className="text-sm text-muted-foreground">Noch keine Zugriffe in dieser Sitzung.</p>}
        {entries.map((e, i) => <LogRow key={i + e.ts + e.tool} e={e} />)}
      </div>
    </div>
  );
}
