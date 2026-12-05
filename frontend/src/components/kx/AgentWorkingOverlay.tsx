import { useEffect, useMemo, useRef, useState } from "react";
import { useQuery } from "@tanstack/react-query";
import { AnimatePresence, motion } from "framer-motion";
import { Minimize2, Maximize2, X, Loader2, CheckCircle2, Circle, Bot } from "lucide-react";
import { Button } from "@/components/ui/button";
import { useSession } from "@/lib/session";
import type { LogEntry, LogResponse } from "@/api/types";
import { bundleOfConcept, fmtTime, logKey } from "@/lib/format";
import { DecisionPill, ToolBadge } from "./LogRows";

type Phase = "wartet" | "läuft" | "erledigt";
// find_bundles, list_bundles and whoami are not logged by the backend: "Bundles finden" runs from
// sending until the first search or read_concept entry appears.
const PHASES: { name: string; tools: string[] }[] = [
  { name: "Suchen", tools: ["search", "browse"] },
  { name: "Lesen", tools: ["read_concept", "links"] },
];

function useElapsed(running: boolean) {
  const [start] = useState(() => Date.now());
  const [now, setNow] = useState(start);
  useEffect(() => {
    if (!running) return;
    const t = setInterval(() => setNow(Date.now()), 1000);
    return () => clearInterval(t);
  }, [running]);
  return Math.floor((now - start) / 1000);
}

function PhaseCard({ name, status }: { name: string; status: Phase }) {
  return (
    <div
      className={`glass flex items-center gap-3 p-3 transition-colors duration-200 ${status === "läuft" ? "border-primary/60" : ""}`}
    >
      {status === "erledigt" ? (
        <CheckCircle2 className="size-5 text-success" />
      ) : status === "läuft" ? (
        <Loader2 className="size-5 animate-spin text-primary" />
      ) : (
        <Circle className="size-5 text-muted-foreground" />
      )}
      <div>
        <div className="text-sm font-medium">{name}</div>
        <div className="text-[11px] text-muted-foreground">{status}</div>
      </div>
    </div>
  );
}

export function AgentWorkingOverlay({
  running,
  baseline,
  minimized,
  onMinimize,
  onCancel,
  errorSlot,
}: {
  running: boolean;
  baseline: Set<string>;
  minimized: boolean;
  onMinimize: (m: boolean) => void;
  onCancel: () => void;
  errorSlot: React.ReactNode;
}) {
  const { call, epoch, persona } = useSession();
  const q = useQuery({
    queryKey: ["log-live", epoch, persona?.id],
    queryFn: () => call<LogResponse>("/api/log?limit=60"),
    refetchInterval: running ? 1500 : false,
    enabled: running,
  });
  const fresh = useMemo<LogEntry[]>(() => {
    const list = (q.data?.entries ?? []).filter((e) => !baseline.has(logKey(e)));
    return [...list].reverse();
  }, [q.data, baseline]);

  const tools = fresh.map((e) => e.tool);
  const lastIdx = (ts: string[]) => Math.max(-1, ...tools.map((t, i) => (ts.includes(t) ? i : -1)));
  const idx = PHASES.map((p) => lastIdx(p.tools));
  const maxIdx = Math.max(...idx);
  const statuses: Phase[] = PHASES.map((_, i) => {
    const v = idx[i] ?? -1;
    if (v < 0) return "wartet";
    if (!running && !errorSlot) return "erledigt";
    return v === maxIdx ? "läuft" : "erledigt";
  });
  const found = tools.some((t) => t === "search" || t === "read_concept");
  const findStatus: Phase = found || (!running && !errorSlot) ? "erledigt" : running ? "läuft" : "wartet";
  const secs = useElapsed(running);
  const readAny = fresh.some((e) => e.tool === "read_concept");
  const check: Phase = !running && !errorSlot ? "erledigt" : readAny ? "läuft" : "wartet";

  const reads = new Set(
    fresh
      .filter((e) => e.tool === "read_concept" && e.decision === "allowed" && e.concept)
      .map((e) => e.concept),
  );
  const bundles = new Set(
    fresh.filter((e) => e.concept).map((e) => bundleOfConcept(e.concept ?? "")),
  );
  const denied = fresh.filter((e) => e.decision === "denied").length;

  const scroller = useRef<HTMLDivElement>(null);
  useEffect(() => {
    scroller.current?.scrollTo({ top: scroller.current.scrollHeight, behavior: "smooth" });
  }, [fresh.length]);

  if (minimized) {
    return (
      <div className="glass absolute inset-x-4 top-3 z-20 flex items-center gap-3 px-4 py-2 no-print">
        <Loader2 className="size-4 animate-spin text-primary" />
        <span className="text-sm">Agent arbeitet … {secs} s · {fresh.length} Schritte</span>
        <Button size="sm" variant="ghost" className="ml-auto" onClick={() => onMinimize(false)}>
          <Maximize2 className="size-4" />
          Öffnen
        </Button>
      </div>
    );
  }
  return (
    <motion.div
      initial={{ opacity: 0, scale: 0.98 }}
      animate={{ opacity: 1, scale: 1 }}
      transition={{ duration: 0.2 }}
      className="glass absolute inset-2 z-20 flex flex-col bg-popover/90 p-3 no-print sm:p-5"
      role="dialog"
      aria-label="Agent arbeitet"
    >
      <div className="mb-4 flex items-center gap-3">
        <div className="grid size-9 place-items-center rounded-xl bg-primary/15 text-primary">
          <Bot className="size-5" />
        </div>
        <div>
          <h2 className="font-semibold">Agent arbeitet</h2>
          <p className="text-xs text-muted-foreground">
            Live aus dem Zugriffsprotokoll{running ? ` · läuft seit ${secs} s` : ""}
          </p>
        </div>
        <div className="ml-auto flex gap-2">
          {running && (
            <Button size="sm" variant="ghost" onClick={() => onMinimize(true)}>
              <Minimize2 className="size-4" />
              Minimieren
            </Button>
          )}
          <Button size="sm" variant="secondary" onClick={onCancel}>
            <X className="size-4" />
            {running ? "Abbrechen" : "Schließen"}
          </Button>
        </div>
      </div>
      {errorSlot}
      <div className="mb-4 grid grid-cols-2 gap-3 lg:grid-cols-4">
        <PhaseCard name="Bundles finden" status={findStatus} />
        {PHASES.map((p, i) => (
          <PhaseCard key={p.name} name={p.name} status={statuses[i] ?? "wartet"} />
        ))}
        <PhaseCard name="Antwort prüfen" status={check} />
      </div>
      <div className="grid min-h-0 flex-1 grid-cols-1 gap-4 lg:grid-cols-[minmax(0,1fr)_10rem]">
        <div ref={scroller} className="min-h-0 overflow-y-auto rounded-xl border border-border p-2">
          {fresh.length === 0 && (
            <p className="p-3 text-sm text-muted-foreground">Warte auf die ersten Schritte …</p>
          )}
          <AnimatePresence initial={false}>
            {fresh.map((e, i) => (
              <motion.div
                key={logKey(e) + "#" + i}
                initial={{ opacity: 0, y: 6 }}
                animate={{ opacity: 1, y: 0 }}
                transition={{ duration: 0.18 }}
                className="grid grid-cols-[4.5rem_auto_minmax(0,1fr)_auto] items-center gap-2 border-b border-border px-2 py-1.5 text-sm last:border-0"
              >
                <span className="font-mono text-[11px] text-muted-foreground">{fmtTime(e.ts)}</span>
                <ToolBadge tool={e.tool} />
                <div className="min-w-0">
                  <div className="truncate font-mono text-[12px]">
                    {e.concept ?? <span className="italic text-muted-foreground">gesperrt</span>}
                  </div>
                  <div className="truncate text-[11px] text-muted-foreground">{e.reason}</div>
                </div>
                <DecisionPill d={e.decision} />
              </motion.div>
            ))}
          </AnimatePresence>
        </div>
        <div className="grid grid-cols-3 gap-2 lg:block lg:space-y-3">
          {[
            ["Gelesene Konzepte", reads.size],
            ["Beteiligte Bundles", bundles.size],
            ["Verweigerte Zugriffe", denied],
          ].map(([l, v]) => (
            <div key={l as string} className="glass p-3">
              <div className="text-2xl font-semibold">{v as number}</div>
              <div className="text-[11px] text-muted-foreground">{l as string}</div>
            </div>
          ))}
        </div>
      </div>
    </motion.div>
  );
}
