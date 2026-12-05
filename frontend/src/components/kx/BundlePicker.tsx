import { useEffect, useMemo, useState } from "react";
import { useQuery, useQueryClient } from "@tanstack/react-query";
import { AnimatePresence, motion } from "framer-motion";
import { Search, Loader2, Users, CalendarDays, Layers, Sparkles, ArrowUpRight, Check } from "lucide-react";
import { Switch } from "@/components/ui/switch";
import { Badge } from "@/components/ui/badge";
import { Button } from "@/components/ui/button";
import { Tooltip, TooltipContent, TooltipTrigger } from "@/components/ui/tooltip";
import { useSession } from "@/lib/session";
import type { Bundle, BundlesResponse, SelectResponse } from "@/api/types";
import { ACCESS_LABEL, bundleGroup, fmtUpdated } from "@/lib/format";
import { cn } from "@/lib/utils";
import { toast } from "sonner";

export function useDebounced<T>(v: T, ms: number) {
  const [d, setD] = useState(v);
  useEffect(() => {
    const t = setTimeout(() => setD(v), ms);
    return () => clearTimeout(t);
  }, [v, ms]);
  return d;
}

export function useSelect() {
  const { call, epoch, persona } = useSession();
  const qc = useQueryClient();
  return async (id: string, mode: "add" | "remove") => {
    const r = await call<SelectResponse>("/api/select", {
      method: "POST",
      body: { bundles: [id], mode },
    });
    qc.setQueryData(["whoami", epoch, persona?.id], (old: object | undefined) => {
      if (!old) return old;
      const next: Record<string, unknown> = { ...old, selected: r.selected };
      if (r.estimate) next["estimate"] = r.estimate;
      else delete next["estimate"];
      return next;
    });
    qc.setQueriesData<BundlesResponse>({ queryKey: ["bundles"] }, (old) =>
      old
        ? {
            ...old,
            selected: r.selected,
            bundles: old.bundles.map((b) => ({ ...b, selected: r.selected.includes(b.id) })),
          }
        : old,
    );
    void qc.invalidateQueries({ queryKey: ["log"] });
    toast("Gilt ab der nächsten Antwort");
    if (r.unknown.length) toast.warning(`Unbekannte Bundles ignoriert: ${r.unknown.join(", ")}`);
    return r;
  };
}

function AccessBadge({ b }: { b: Bundle }) {
  const a = ACCESS_LABEL[b.access] ?? { label: b.access, tone: "neutral" as const };
  return (
    <Tooltip>
      <TooltipTrigger asChild>
        <span
          tabIndex={0}
          className={cn(
            "shrink-0 rounded-full px-2 py-0.5 text-[11px] font-medium",
            a.tone === "ok" && "bg-success/10 text-success",
            a.tone === "warn" && "bg-warning/10 text-warning",
            a.tone === "bad" && "bg-danger/10 text-danger",
            a.tone === "neutral" && "bg-secondary text-secondary-foreground",
          )}
        >
          {a.label}
        </span>
      </TooltipTrigger>
      <TooltipContent className="max-w-xs">{b.access_reason}</TooltipContent>
    </Tooltip>
  );
}

function BundleCard({
  b,
  showMatches,
  suggested,
  onOpenAgent,
}: {
  b: Bundle;
  showMatches: boolean;
  suggested: boolean;
  onOpenAgent?: ((bundle: Bundle) => Promise<void>) | undefined;
}) {
  const select = useSelect();
  const [busy, setBusy] = useState(false);
  const [opening, setOpening] = useState(false);
  const noAccess = b.access === "No access";
  const open = async () => {
    if (!onOpenAgent) return;
    setOpening(true);
    try {
      await onOpenAgent(b);
    } catch (e) {
      toast.error(e instanceof Error ? e.message : "Chat konnte nicht geöffnet werden");
    } finally {
      setOpening(false);
    }
  };
  return (
    <motion.article
      layout
      initial={{ opacity: 0, y: 8 }}
      animate={{ opacity: 1, y: 0 }}
      transition={{ duration: 0.22 }}
      className={cn(
        "glass flex h-full flex-col p-5 transition-all duration-200 hover:-translate-y-0.5 hover:shadow-soft",
        b.selected && "border-primary/40",
        noAccess && "opacity-55",
        suggested && "ring-1 ring-primary/30",
      )}
    >
      <div className="flex items-start justify-between gap-3">
        <div className="min-w-0">
          <div className="flex flex-wrap items-center gap-1.5">
            <h3 className="font-semibold leading-tight tracking-tight">{b.title}</h3>
            {suggested && (
              <Badge className="gap-1 bg-accent text-accent-foreground">
                <Sparkles className="size-3" />
                Vorschlag
              </Badge>
            )}
          </div>
          <p className="mt-1 font-mono text-[11px] text-muted-foreground">{b.id}</p>
        </div>
        <AccessBadge b={b} />
      </div>
      <p className="mt-3 text-sm leading-6 text-muted-foreground">{b.description}</p>
      <div className="mt-4 flex flex-wrap gap-x-3 gap-y-1.5 text-[12px] text-muted-foreground">
        <span className="inline-flex items-center gap-1">
          <Users className="size-3" />
          {b.owner_team}
          {b.contact ? ` · ${b.contact}` : ""}
        </span>
        <span className="inline-flex items-center gap-1">
          <Layers className="size-3" />
          {b.concepts_visible} Konzepte
        </span>
        <span className="inline-flex items-center gap-1">
          <CalendarDays className="size-3" />
          aktualisiert {fmtUpdated(b.updated)}
        </span>
        {b.stale > 0 && (
          <span className="rounded bg-warning/10 px-1.5 text-warning">veraltet: {b.stale}</span>
        )}
      </div>
      {showMatches && b.matches.length > 0 && (
        <ul className="mt-3 space-y-0.5 border-l-2 border-primary/30 pl-2 text-[12px]">
          {b.matches.slice(0, 3).map((m) => (
            <li key={m} className="truncate">
              {m}
            </li>
          ))}
        </ul>
      )}
      <div className="mt-auto pt-5">
        <div className="flex items-center justify-between gap-3 border-t border-border pt-4">
          <label htmlFor={`sel-${b.id}`} className="text-xs text-muted-foreground">
            Im Chat verwenden
          </label>
          <div className="flex items-center gap-2">
            {busy && <Loader2 className="size-3.5 animate-spin text-muted-foreground" />}
            <Switch
              id={`sel-${b.id}`}
              checked={b.selected}
              disabled={noAccess || busy || opening}
              onCheckedChange={async (v) => {
                setBusy(true);
                try {
                  await select(b.id, v ? "add" : "remove");
                } catch (e) {
                  toast.error(e instanceof Error ? e.message : "Fehler");
                } finally {
                  setBusy(false);
                }
              }}
            />
          </div>
        </div>
        {onOpenAgent && (
          <Button
            className="mt-3 w-full"
            variant={b.selected ? "default" : "secondary"}
            disabled={noAccess || opening || busy}
            onClick={() => void open()}
          >
            {opening ? (
              <Loader2 className="size-4 animate-spin" />
            ) : (
              <ArrowUpRight className="size-4" />
            )}
            Chat öffnen
          </Button>
        )}
      </div>
    </motion.article>
  );
}


function BundleBubble({ b, suggested }: { b: Bundle; suggested: boolean }) {
  const select = useSelect();
  const [busy, setBusy] = useState(false);
  const [open, setOpen] = useState(false);
  const noAccess = b.access === "No access";
  const toggle = async () => {
    if (noAccess || busy) return;
    setBusy(true);
    try {
      await select(b.id, b.selected ? "remove" : "add");
    } catch (e) {
      toast.error(e instanceof Error ? e.message : "Fehler");
    } finally {
      setBusy(false);
    }
  };
  return (
    <motion.div
      layout
      initial={{ opacity: 0, scale: 0.96 }}
      animate={{ opacity: 1, scale: 1 }}
      transition={{ type: "spring", stiffness: 260, damping: 24 }}
      className={cn("min-w-0", open && "basis-full")}
    >
      <div
        className={cn(
          "inline-flex max-w-full items-center rounded-full border backdrop-blur-md transition-all duration-300",
          b.selected
            ? "border-primary bg-primary text-primary-foreground shadow-bubble"
            : "border-border/80 bg-card/50 text-foreground hover:-translate-y-0.5 hover:border-primary/40 hover:bg-card/80",
          suggested && !b.selected && "ring-2 ring-primary/25",
          noAccess && "opacity-50",
        )}
      >
        <button
          type="button"
          aria-pressed={b.selected}
          disabled={noAccess || busy}
          onClick={() => void toggle()}
          className="flex min-w-0 items-center gap-2 py-2.5 pl-5 pr-1 text-left text-sm font-medium disabled:cursor-not-allowed"
        >
          {busy ? (
            <Loader2 className="size-3.5 shrink-0 animate-spin" />
          ) : (
            b.selected && <Check className="size-3.5 shrink-0" />
          )}
          <span className="truncate">{b.title}</span>
        </button>
        <button
          type="button"
          aria-expanded={open}
          aria-label={`Beschreibung von ${b.title} ${open ? "schließen" : "anzeigen"}`}
          onClick={() => setOpen((v) => !v)}
          className={cn(
            "mr-1.5 grid size-7 shrink-0 place-items-center rounded-full text-base font-bold leading-none transition-colors",
            b.selected ? "hover:bg-primary-foreground/20" : "text-primary hover:bg-accent",
          )}
        >
          <motion.span animate={{ rotate: open ? 90 : 0 }} transition={{ type: "spring", stiffness: 300, damping: 20 }}>
            :
          </motion.span>
        </button>
      </div>
      <AnimatePresence initial={false}>
        {open && (
          <motion.div
            initial={{ opacity: 0, height: 0 }}
            animate={{ opacity: 1, height: "auto" }}
            exit={{ opacity: 0, height: 0 }}
            transition={{ duration: 0.25 }}
            className="overflow-hidden"
          >
            <div className="mt-2 max-w-2xl rounded-3xl border border-border/70 bg-card/70 p-5 shadow-soft backdrop-blur-md">
              <div className="flex items-start justify-between gap-3">
                <p className="font-mono text-[11px] text-muted-foreground">{b.id}</p>
                <AccessBadge b={b} />
              </div>
              <p className="mt-2 text-sm leading-6 text-muted-foreground">{b.description}</p>
              <div className="mt-3 flex flex-wrap gap-x-3 gap-y-1.5 text-[12px] text-muted-foreground">
                <span className="inline-flex items-center gap-1">
                  <Users className="size-3" />
                  {b.owner_team}
                  {b.contact ? ` · ${b.contact}` : ""}
                </span>
                <span className="inline-flex items-center gap-1">
                  <Layers className="size-3" />
                  {b.concepts_visible} Konzepte
                </span>
                <span className="inline-flex items-center gap-1">
                  <CalendarDays className="size-3" />
                  aktualisiert {fmtUpdated(b.updated)}
                </span>
                {b.stale > 0 && (
                  <span className="rounded bg-warning/10 px-1.5 text-warning">veraltet: {b.stale}</span>
                )}
              </div>
              {b.matches.length > 0 && (
                <ul className="mt-3 space-y-0.5 border-l-2 border-primary/30 pl-2 text-[12px]">
                  {b.matches.slice(0, 3).map((m) => (
                    <li key={m} className="truncate">{m}</li>
                  ))}
                </ul>
              )}
            </div>
          </motion.div>
        )}
      </AnimatePresence>
    </motion.div>
  );
}

export function BundlePicker({
  suggestions,
  onOpenAgent,
  mode = "sidebar",
}: {
  suggestions: Set<string>;
  onOpenAgent?: (bundle: Bundle) => Promise<void>;
  mode?: "overview" | "sidebar";
}) {
  const { call, epoch, persona } = useSession();
  const [q, setQ] = useState("");
  const dq = useDebounced(q.trim(), 350);
  const overview = mode === "overview";
  const res = useQuery({
    queryKey: ["bundles", epoch, persona?.id, dq],
    queryFn: () => call<BundlesResponse>(`/api/bundles?q=${encodeURIComponent(dq)}`),
    placeholderData: (p) => p,
  });
  const groups = useMemo(() => {
    if (!res.data || dq) return null;
    const m = new Map<string, Bundle[]>();
    for (const b of res.data.bundles) {
      const g = bundleGroup(b.id);
      m.set(g, [...(m.get(g) ?? []), b]);
    }
    return [...m.entries()];
  }, [res.data, dq]);

  const cards = (list: Bundle[], showMatches: boolean) =>
    overview ? (
      <div className="flex flex-wrap gap-3">
        {list.map((b) => (
          <BundleBubble key={b.id} b={b} suggested={suggestions.has(b.id)} />
        ))}
      </div>
    ) : (
    <div className={overview ? "grid gap-4 md:grid-cols-2 2xl:grid-cols-3" : "space-y-3"}>
      {list.map((b) => (
        <BundleCard
          key={b.id}
          b={b}
          showMatches={showMatches}
          suggested={suggestions.has(b.id)}
          onOpenAgent={onOpenAgent}
        />
      ))}
    </div>
  );

  return (
    <div className={overview ? "flex flex-col" : "flex h-full min-h-0 flex-col"}>
      <div className={cn("relative", overview ? "mx-auto mb-10 w-full max-w-2xl" : "mb-3")}>
        <Search className="pointer-events-none absolute left-4 top-3.5 size-4 text-muted-foreground" />
        <textarea
          aria-label="Bundles suchen"
          value={q}
          onChange={(e) => setQ(e.target.value)}
          rows={overview ? 1 : 2}
          placeholder="Thema oder Anforderung beschreiben …"
          className={cn(
            "w-full resize-none border border-input bg-card pl-11 pr-10 text-sm shadow-soft placeholder:text-muted-foreground focus-visible:outline-2",
            overview ? "rounded-full py-3.5" : "rounded-2xl py-2.5",
          )}
        />
        {res.isFetching && (
          <Loader2 className="absolute right-4 top-3.5 size-4 animate-spin text-muted-foreground" />
        )}
      </div>
      <div
        className={
          overview ? "space-y-10 pb-16" : "min-h-0 flex-1 space-y-3 overflow-y-auto pr-1 pb-4"
        }
      >
        {res.isPending && (
          <div className={overview ? "flex flex-wrap gap-3" : "space-y-3"}>
            {Array.from({ length: overview ? 6 : 3 }).map((_, i) => (
              <div key={i} className={cn("glass shimmer", overview ? "h-11 w-48 rounded-full" : "h-64")} />
            ))}
          </div>
        )}
        {res.error && (
          <div className="glass p-4 text-sm">
            <p>Bundles konnten nicht geladen werden.</p>
            <Button
              size="sm"
              variant="secondary"
              className="mt-2"
              onClick={() => void res.refetch()}
            >
              Erneut versuchen
            </Button>
          </div>
        )}
        {res.data && res.data.bundles.length === 0 && (
          <div className="p-4 text-center text-sm text-muted-foreground">
            <p>Keine passenden Bundles</p>
            {dq && (
              <Button size="sm" variant="secondary" className="mt-3" onClick={() => setQ("")}>
                Alle anzeigen
              </Button>
            )}
          </div>
        )}
        {groups
          ? groups.map(([g, list]) => (
              <section key={g} className={overview ? "space-y-4" : "space-y-3"}>
                <h2 className="px-1 pt-1 text-xs font-semibold uppercase tracking-[0.14em] text-muted-foreground">
                  {g}
                </h2>
                {cards(list, false)}
              </section>
            ))
          : res.data && cards(res.data.bundles, true)}
      </div>
    </div>
  );
}
