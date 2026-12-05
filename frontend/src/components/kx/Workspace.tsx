import { useCallback, useEffect, useRef, useState } from "react";
import { useQuery, useQueryClient } from "@tanstack/react-query";
import { AnimatePresence, motion } from "framer-motion";
import { ArrowLeft, FileText, Layers3, LogOut, PanelRight, X } from "lucide-react";
import { Button } from "@/components/ui/button";
import { Switch } from "@/components/ui/switch";
import { Label } from "@/components/ui/label";
import {
  Sheet,
  SheetContent,
  SheetDescription,
  SheetHeader,
  SheetTitle,
} from "@/components/ui/sheet";
import { useHash, useSession } from "@/lib/session";
import { ApiError } from "@/api/client";
import type { Bundle, BundlesResponse, ChatResponse, LogResponse, WhoAmI } from "@/api/types";
import { logKey } from "@/lib/format";
import { cn } from "@/lib/utils";
import { BundlePicker, useDebounced, useSelect } from "./BundlePicker";
import { AccessLogPanel } from "./AccessLogPanel";
import { AgentWorkingOverlay } from "./AgentWorkingOverlay";
import { ChatErrorCard, ChatTranscript, Composer, type Turn } from "./ChatPanel";
import { ConceptDrawer } from "./ConceptDrawer";
import { ForecastChip } from "./Forecast";
import { ResultOnePager } from "./ResultOnePager";
import { SettingsPopover } from "./SettingsPopover";
import { BrandLogo, FloatingAgent } from "./Brand";
import { BreadBuddy } from "./BreadBuddy";
import { MessageCircle } from "lucide-react";
import { toast } from "sonner";

export function Workspace() {
  const { call, persona, mock, setMock, signOut, epoch } = useSession();
  const qc = useQueryClient();
  const [hash, setHash] = useHash();
  const [logOpen, setLogOpen] = useState(false);
  const [mobileLogOpen, setMobileLogOpen] = useState(false);
  const [mobileBundlesOpen, setMobileBundlesOpen] = useState(false);
  const [concept, setConcept] = useState<string | null>(null);
  const [turns, setTurns] = useState<Turn[]>([]);
  const [draft, setDraft] = useState("");
  const [running, setRunning] = useState(false);
  const [overlayErr, setOverlayErr] = useState<{ error: unknown; q: string } | null>(null);
  const [baseline, setBaseline] = useState<Set<string>>(new Set());
  const [resultFor, setResultFor] = useState<number | null>(null);
  const [activeBundleId, setActiveBundleId] = useState<string | null>(null);
  const abortRef = useRef<AbortController | null>(null);
  const idRef = useRef(0);
  const select = useSelect();

  const who = useQuery({
    queryKey: ["whoami", epoch, persona?.id],
    queryFn: () => call<WhoAmI>("/api/whoami"),
    // The selection lives on the server and can be changed by another client (e.g. OpenCode).
    refetchOnWindowFocus: "always",
  });
  const all = useQuery({
    queryKey: ["bundles", epoch, persona?.id, ""],
    queryFn: () => call<BundlesResponse>("/api/bundles?q="),
  });
  const selected = who.data?.selected ?? [];
  const selKey = selected.join("|");
  useEffect(() => {
    if (!who.data) return;
    const sel = who.data.selected;
    qc.setQueriesData<BundlesResponse>({ queryKey: ["bundles"] }, (old) =>
      old ? { ...old, selected: sel, bundles: old.bundles.map((b) => ({ ...b, selected: sel.includes(b.id) })) } : old,
    );
    // eslint-disable-next-line react-hooks/exhaustive-deps
  }, [selKey, qc]);
  const titleOf = (id: string) => all.data?.bundles.find((b) => b.id === id)?.title ?? id;
  const activeBundle = all.data?.bundles.find((b) => b.id === activeBundleId);
  const chatOpen = activeBundleId !== null;

  const dq = useDebounced(draft.trim(), 800);
  const sugg = useQuery({
    queryKey: ["bundles", epoch, persona?.id, "suggest", dq],
    queryFn: () => call<BundlesResponse>(`/api/bundles?q=${encodeURIComponent(dq)}`),
    enabled: dq.length > 0,
  });
  const suggestions = new Set(
    dq ? (sugg.data?.bundles ?? []).filter((b) => b.access !== "No access").map((b) => b.id) : [],
  );

  const openConcept = useCallback(
    (id: string) => {
      setConcept(id);
      void qc.invalidateQueries({ queryKey: ["log"] });
    },
    [qc],
  );

  useEffect(() => {
    if (hash !== "ergebnis" && resultFor !== null) setResultFor(null);
  }, [hash, resultFor]);

  const openAgent = async (bundle: Bundle) => {
    if (bundle.access === "No access") return;
    if (!bundle.selected) await select(bundle.id, "add");
    setActiveBundleId(bundle.id);
    setMobileBundlesOpen(false);
    setHash("");
  };

  const ask = async (question: string) => {
    const id = ++idRef.current;
    setOverlayErr(null);
    setTurns((t) => [...t, { id, question, pending: true }]);
    setDraft("");
    await who.refetch(); // fresh server-side selection right before sending
    try {
      const snap = await call<LogResponse>("/api/log?limit=60").catch(() => ({
        entries: [] as LogResponse["entries"],
      }));
      setBaseline(new Set(snap.entries.map(logKey)));
    } catch {
      /* ignore */
    }
    qc.removeQueries({ queryKey: ["log-live"] });
    setRunning(true);
    setHash("arbeitet");
    const ctrl = new AbortController();
    abortRef.current = ctrl;
    try {
      const r = await call<ChatResponse>("/api/chat", {
        method: "POST",
        body: { question },
        signal: ctrl.signal,
        timeoutMs: 300_000,
      });
      setTurns((t) => t.map((x) => (x.id === id ? { id, question, response: r } : x)));
      setHash("");
    } catch (e) {
      if (e instanceof ApiError && e.code === "aborted") {
        setTurns((t) => t.map((x) => (x.id === id ? { id, question, cancelled: true } : x)));
      } else {
        setTurns((t) => t.filter((x) => x.id !== id));
        setOverlayErr({ error: e, q: question });
      }
    } finally {
      setRunning(false);
      abortRef.current = null;
      void qc.invalidateQueries({ queryKey: ["log"] });
    }
  };

  const cancel = () => {
    if (running) {
      abortRef.current?.abort();
      toast("Abgebrochen. Der Server kann die Anfrage noch zu Ende rechnen.");
    }
    setOverlayErr(null);
    setHash("");
  };

  const latest = [...turns].reverse().find((t) => t.response);
  const result = resultFor !== null ? turns.find((t) => t.id === resultFor)?.response : undefined;
  const openResult = (id: number) => {
    setResultFor(id);
    setHash("ergebnis");
  };
  const showOverlay = running || !!overlayErr;
  const minimized = running && hash !== "arbeitet";
  const disabledReason =
    selected.length === 0
      ? "Wähle mindestens ein Bundle aus."
      : who.data?.chat_enabled === false
        ? "Der Chat ist auf diesem Server nicht eingerichtet (kein LLM-Schlüssel)."
        : null;

  const picker = (mode: "overview" | "sidebar") => (
    <BundlePicker mode={mode} suggestions={suggestions} onOpenAgent={openAgent} />
  );

  return (
    <div className="flex h-dvh flex-col overflow-hidden bg-background">
      <header className="z-40 mx-3 mt-3 flex min-h-16 flex-wrap items-center gap-x-3 gap-y-2 rounded-2xl border border-border bg-card/95 px-3 py-2.5 shadow-soft no-print sm:mx-5 sm:px-4">
        <button
          type="button"
          className="flex min-w-0 items-center gap-2.5 rounded-xl text-left"
          onClick={() => {
            setActiveBundleId(null);
            setHash("");
          }}
          aria-label="Zur Agentenübersicht"
        >
          <BrandLogo className="size-9 sm:size-10" />
          <span className="hidden truncate text-sm font-semibold tracking-tight md:inline">
            3C Knowledge Exchange
          </span>
        </button>
        <div className="ml-auto flex flex-wrap items-center justify-end gap-1.5 sm:gap-2">
          <div className="flex items-center gap-1.5 px-1">
            <Label htmlFor="mock-top" className="text-xs text-muted-foreground">
              Mock
            </Label>
            <Switch id="mock-top" checked={mock} onCheckedChange={setMock} />
          </div>
          <SettingsPopover />
          {chatOpen && (
            <>
              <Button
                variant="ghost"
                size="sm"
                className="xl:hidden"
                aria-label="Bundles"
                onClick={() => setMobileBundlesOpen(true)}
              >
                <Layers3 className="size-4" />
                <span className="hidden sm:inline">Bundles</span>
              </Button>
              <Button
                variant="ghost"
                size="sm"
                className="2xl:hidden"
                aria-label="Protokoll"
                onClick={() => setMobileLogOpen(true)}
              >
                <PanelRight className="size-4" />
                <span className="hidden sm:inline">Protokoll</span>
              </Button>
              <Button
                variant="ghost"
                size="sm"
                className="hidden 2xl:inline-flex"
                onClick={() => setLogOpen((v) => !v)}
                aria-pressed={logOpen}
              >
                <PanelRight className="size-4" />
                Protokoll
              </Button>
            </>
          )}
          <Button variant="ghost" size="sm" aria-label="Abmelden" onClick={() => void signOut()}>
            <LogOut className="size-4" />
            <span className="hidden sm:inline">Abmelden</span>
          </Button>
        </div>
      </header>

      <AnimatePresence mode="wait" initial={false}>
        {!chatOpen ? (
          <motion.main
            key="overview"
            initial={{ opacity: 0 }}
            animate={{ opacity: 1 }}
            exit={{ opacity: 0 }}
            transition={{ duration: 0.2 }}
            className="overview-wash min-h-0 flex-1 overflow-y-auto"
          >
            <div className="mx-auto w-full max-w-5xl px-4 pb-48 pt-14 sm:px-8 sm:pt-20">
              <div className="mx-auto mb-12 max-w-3xl text-center">
                <p className="mb-4 text-xs font-semibold uppercase tracking-[0.2em] text-primary">
                  3C Wissensagenten
                </p>
                <h1 className="text-balance text-4xl font-semibold tracking-tight sm:text-5xl">
                  Welches Problem möchtest du lösen?
                </h1>
                <p className="mx-auto mt-5 max-w-2xl text-pretty text-base leading-7 text-muted-foreground sm:text-lg">
                  Tippe auf die Themen, die dich interessieren. Der Doppelpunkt zeigt dir mehr. Danach
                  öffnest du unten rechts den Chat.
                </p>
              </div>
              {picker("overview")}
            </div>
          </motion.main>
        ) : (
          <motion.div
            key="chat"
            initial={{ opacity: 0, y: 6 }}
            animate={{ opacity: 1, y: 0 }}
            exit={{ opacity: 0 }}
            transition={{ duration: 0.25 }}
            className={cn(
              "grid min-h-0 flex-1 gap-4 px-3 pb-3 pt-3 sm:px-5 sm:pb-5",
              logOpen
                ? "xl:grid-cols-[18rem_minmax(0,1fr)] 2xl:grid-cols-[18rem_minmax(0,1fr)_20rem]"
                : "xl:grid-cols-[18rem_minmax(0,1fr)]",
            )}
          >
            <aside className="glass hidden min-h-0 p-3 pb-20 xl:block">{picker("sidebar")}</aside>

            <main className="relative flex min-h-0 flex-col overflow-hidden rounded-3xl border border-border bg-card/60 shadow-soft">
              <div className="z-10 border-b border-border bg-card/90 px-3 py-3 sm:px-5">
                <div className="flex items-center gap-2">
                  <Button
                    variant="ghost"
                    size="sm"
                    className="-ml-2"
                    onClick={() => {
                      setActiveBundleId(null);
                      setHash("");
                    }}
                  >
                    <ArrowLeft className="size-4" />
                    Übersicht
                  </Button>
                  <Button
                    variant="ghost"
                    size="sm"
                    aria-label="Angebot als One-Pager öffnen"
                    disabled={!latest}
                    onClick={() => latest && openResult(latest.id)}
                  >
                    <FileText className="size-4" />
                    <span className="hidden md:inline">One-Pager</span>
                  </Button>
                  <span className="hidden min-w-0 flex-1 truncate text-center text-xs font-medium text-muted-foreground md:block">
                    {activeBundle?.title}
                  </span>
                  <span className="ml-auto hidden lg:block">
                    <ForecastChip estimate={who.data?.estimate} />
                  </span>
                </div>
                <div className="mt-2 flex max-w-full items-center gap-1.5 overflow-x-auto pb-1">
                  {selected.length === 0 && (
                    <span className="text-xs text-muted-foreground">Keine Bundles ausgewählt</span>
                  )}
                  {selected.map((id) => (
                    <span
                      key={id}
                      className="inline-flex shrink-0 items-center gap-1 rounded-full border border-primary/20 bg-accent py-0.5 pl-2.5 pr-1 text-[11px] text-accent-foreground"
                    >
                      {titleOf(id)}
                      <button
                        aria-label={`${titleOf(id)} entfernen`}
                        className="rounded-full p-0.5 hover:bg-background"
                        onClick={() => void select(id, "remove").catch(() => undefined)}
                      >
                        <X className="size-3" />
                      </button>
                    </span>
                  ))}
                </div>
              </div>

              <ChatTranscript
                turns={turns}
                activeBundle={activeBundle}
                onOpen={openConcept}
                onOnePager={openResult}
              />
              <Composer
                value={draft}
                onChange={setDraft}
                onSend={() => void ask(draft.trim())}
                disabledReason={disabledReason}
                busy={running}
              />

              {showOverlay && (
                <AgentWorkingOverlay
                  running={running}
                  baseline={baseline}
                  minimized={minimized}
                  onMinimize={(m) => setHash(m ? "" : "arbeitet")}
                  onCancel={cancel}
                  errorSlot={
                    overlayErr ? (
                      <ChatErrorCard
                        error={overlayErr.error}
                        onRetry={() => {
                          const q = overlayErr.q;
                          setOverlayErr(null);
                          void ask(q);
                        }}
                      />
                    ) : null
                  }
                />
              )}
            </main>

            {logOpen && (
              <aside className="glass hidden min-h-0 p-4 2xl:block">
                <AccessLogPanel paused={running} session={who.data?.session} />
              </aside>
            )}
          </motion.div>
        )}
      </AnimatePresence>

      {!chatOpen && (
        <ChatLauncher
          count={selected.length}
          onOpen={() => {
            const b = all.data?.bundles.find((x) => x.id === selected[0]);
            if (b) void openAgent(b);
          }}
        />
      )}
      {persona && (
        <div className="fixed bottom-4 left-4 z-30 flex max-w-[calc(100vw-12rem)] items-center gap-3 rounded-2xl border border-border bg-card/80 py-2 pl-2 pr-4 shadow-soft backdrop-blur-md no-print">
          <span className="grid size-9 shrink-0 place-items-center rounded-full bg-primary text-sm font-semibold text-primary-foreground">
            {persona.name.slice(0, 1).toUpperCase()}
          </span>
          <span className="min-w-0">
            <span className="block truncate text-sm font-semibold leading-tight">{persona.name}</span>
            <span className="block truncate text-xs text-muted-foreground">{persona.role}</span>
          </span>
        </div>
      )}

      {chatOpen && !result && <FloatingAgent title={activeBundle?.title ?? "Wissensagent"} />}

      <Sheet open={mobileBundlesOpen} onOpenChange={setMobileBundlesOpen}>
        <SheetContent side="left" className="w-[92vw] p-4 sm:max-w-md">
          <SheetHeader className="mb-4 pr-8">
            <SheetTitle>Wissens-Bundles</SheetTitle>
            <SheetDescription>Wähle ein Bundle aus oder öffne seinen Chat.</SheetDescription>
          </SheetHeader>
          <div className="h-[calc(100dvh-8rem)]">{picker("sidebar")}</div>
        </SheetContent>
      </Sheet>
      <Sheet open={mobileLogOpen} onOpenChange={setMobileLogOpen}>
        <SheetContent side="right" className="w-[92vw] p-4 sm:max-w-md">
          <SheetHeader className="mb-4 pr-8">
            <SheetTitle>Zugriffsprotokoll</SheetTitle>
            <SheetDescription>Alle Zugriffe der aktuellen Sitzung.</SheetDescription>
          </SheetHeader>
          <div className="h-[calc(100dvh-8rem)]">
            <AccessLogPanel paused={running} session={who.data?.session} />
          </div>
        </SheetContent>
      </Sheet>

      {result && (
        <ResultOnePager
          r={result}
          onBack={() => {
            setResultFor(null);
            setHash("");
          }}
          onOpen={openConcept}
        />
      )}
      <ConceptDrawer id={concept} onOpen={openConcept} onClose={() => setConcept(null)} />
    </div>
  );
}

function ChatLauncher({ count, onOpen }: { count: number; onOpen: () => void }) {
  const ready = count > 0;
  return (
    <div className="fixed bottom-5 right-5 z-30 flex flex-col items-end no-print">
      <AnimatePresence>
        <motion.div
          key={ready ? "ready" : "idle"}
          initial={{ opacity: 0, y: 6, scale: 0.95 }}
          animate={{ opacity: 1, y: 0, scale: 1 }}
          exit={{ opacity: 0 }}
          transition={{ type: "spring", stiffness: 260, damping: 22 }}
          className="mb-1 mr-24 rounded-2xl rounded-br-sm border border-border bg-card px-3 py-2 text-xs font-medium shadow-soft"
        >
          {ready
            ? `${count} ${count === 1 ? "Thema" : "Themen"} gewählt. Los geht's!`
            : "Wähle ein Thema, dann helfe ich dir."}
        </motion.div>
      </AnimatePresence>
      <div className="relative">
        <motion.div
          className="pointer-events-none absolute -top-[4.5rem] right-2"
          animate={{ y: ready ? [0, -6, 0] : 0 }}
          transition={{ duration: 2.4, repeat: Infinity, ease: "easeInOut" }}
        >
          <BreadBuddy closed={false} size={84} />
        </motion.div>
        <motion.div whileHover={{ scale: ready ? 1.04 : 1 }} whileTap={{ scale: 0.97 }}>
          <Button
            size="lg"
            disabled={!ready}
            onClick={onOpen}
            className="relative h-14 rounded-full px-6 text-base shadow-bubble"
          >
            <MessageCircle className="size-5" />
            Chat öffnen
            {ready && (
              <span className="ml-1 grid size-6 place-items-center rounded-full bg-primary-foreground text-xs font-bold text-primary">
                {count}
              </span>
            )}
          </Button>
        </motion.div>
      </div>
    </div>
  );
}
