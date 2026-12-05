import { useCallback, useEffect, useRef, useState } from "react";
import { useQuery, useQueryClient } from "@tanstack/react-query";
import { AnimatePresence, motion } from "framer-motion";
import { ArrowLeft, FileText, Layers3, LogOut, PanelRight, X } from "lucide-react";
import { Button } from "@/components/ui/button";
import {
  Sheet,
  SheetContent,
  SheetDescription,
  SheetHeader,
  SheetTitle,
} from "@/components/ui/sheet";
import { useHash, useSession } from "@/lib/session";
import { ApiError } from "@/api/client";
import type { BundlesResponse, ChatResponse, LogResponse, WhoAmI } from "@/api/types";
import { bundleGroup, logKey } from "@/lib/format";
import { cn } from "@/lib/utils";
import { BundlePicker, useDebounced, useSelect } from "./BundlePicker";
import { AccessLogPanel } from "./AccessLogPanel";
import { AgentWorkingOverlay } from "./AgentWorkingOverlay";
import { ChatErrorCard, ChatTranscript, Composer, type Turn } from "./ChatPanel";
import { ConceptDrawer } from "./ConceptDrawer";
import { useForecastText } from "./Forecast";
import { ResultOnePager } from "./ResultOnePager";
import { SettingsPopover } from "./SettingsPopover";
import { BrandLogo, RajBadge } from "./Brand";
import { RajSays } from "./Raj";
import { OverviewHero } from "./OverviewHero";
import { BreadBuddy } from "./BreadBuddy";
import { MessageCircle } from "lucide-react";
import { chatBody, OFFER_MODES, type OfferMode } from "@/lib/offerModes";
import { toast } from "sonner";

export function Workspace() {
  const { call, persona, signOut, epoch } = useSession();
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
  const [chatOpen, setChatOpen] = useState(false);
  const [offerMode, setOfferMode] = useState<OfferMode>("answer");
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
  const selectedBundles = (all.data?.bundles ?? []).filter((b) => selected.includes(b.id));
  const forecast = useForecastText(who.data?.estimate);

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

  const openChat = () => {
    setChatOpen(true);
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
        body: chatBody(question, offerMode),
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
  const disabledReason = selected.length === 0 ? "Wähle mindestens ein Bundle aus." : null;

  const picker = (mode: "overview" | "sidebar") => (
    <BundlePicker mode={mode} suggestions={suggestions} />
  );

  return (
    <div className="flex h-dvh flex-col overflow-hidden bg-background">
      <header className="z-40 flex min-h-16 flex-wrap items-center gap-x-3 gap-y-2 border-b border-border bg-card px-3 py-2.5 no-print sm:px-5">
        <button
          type="button"
          className="flex min-w-0 items-center gap-2.5 rounded-xl text-left"
          onClick={() => {
            setChatOpen(false);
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
            className="min-h-0 flex-1 overflow-y-auto bg-canvas"
          >
            <div className="mx-auto w-full max-w-5xl px-4 pb-28 pt-12 sm:px-8 sm:pt-16">
              <OverviewHero />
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
              "grid min-h-0 flex-1",
              logOpen
                ? "xl:grid-cols-[20rem_minmax(0,1fr)] 2xl:grid-cols-[20rem_minmax(0,1fr)_20rem]"
                : "xl:grid-cols-[20rem_minmax(0,1fr)]",
            )}
          >
            <aside className="hidden min-h-0 flex-col border-r border-border bg-card px-3 pb-24 pt-4 xl:flex">
              <div className="mb-3 px-1">
                <p className="text-[10px] font-bold uppercase tracking-[0.18em] text-primary">Schritt 1</p>
                <h2 className="text-sm font-semibold">Wissens-Bundles für dein Angebot</h2>
                <p className="mt-0.5 text-xs text-muted-foreground">Haken setzen, Raj nutzt alle markierten.</p>
              </div>
              <div className="min-h-0 flex-1">{picker("sidebar")}</div>
            </aside>

            <main className="relative flex min-h-0 flex-col overflow-hidden bg-background">
              <div className="z-10 border-b border-border bg-card px-3 py-3 sm:px-5">
                <div className="flex items-center gap-2">
                  <Button
                    variant="ghost"
                    size="sm"
                    className="-ml-2"
                    onClick={() => {
                      setChatOpen(false);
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
                  <span className="ml-auto">
                    <RajBadge />
                  </span>
                </div>
                <div className="mt-3 flex max-w-full items-stretch gap-2 overflow-x-auto pb-1">
                  <span className="flex shrink-0 items-center pr-1 text-[10px] font-bold uppercase tracking-[0.16em] text-muted-foreground">
                    Raj nutzt
                  </span>
                  {selected.length === 0 && (
                    <span className="self-center text-xs text-muted-foreground">noch keine Wissens-Bundles</span>
                  )}
                  {selected.map((id) => (
                    <span
                      key={id}
                      className="inline-flex shrink-0 items-center gap-2 rounded-md border border-primary/25 border-l-[3px] border-l-primary bg-accent py-1.5 pl-3 pr-1.5 text-accent-foreground"
                    >
                      <span className="leading-tight">
                        <span className="block text-[10px] font-semibold uppercase tracking-wider opacity-70">
                          Bundle · {bundleGroup(id)}
                        </span>
                        <span className="block text-sm font-medium">{titleOf(id)}</span>
                      </span>
                      <button
                        aria-label={`${titleOf(id)} entfernen`}
                        className="rounded p-1 hover:bg-background"
                        onClick={() => void select(id, "remove").catch(() => undefined)}
                      >
                        <X className="size-3.5" />
                      </button>
                    </span>
                  ))}
                </div>
              </div>

              <ChatTranscript
                turns={turns}
                bundles={selectedBundles}
                onOpen={openConcept}
                onOnePager={openResult}
                onAsk={(q) => void ask(q)}
              />
              {forecast && (
                <div className="mx-auto w-full max-w-3xl px-1 pt-2 sm:px-3">
                  <RajSays size={48} text={forecast} />
                </div>
              )}
              <div className="mx-auto flex w-full max-w-3xl flex-wrap items-center gap-2 px-1 pt-2 text-xs sm:px-3">
                <span className="text-muted-foreground">Modus:</span>
                {OFFER_MODES.map((m) => (
                  <button key={m.id} type="button" aria-pressed={offerMode === m.id}
                    onClick={() => setOfferMode(m.id)}
                    className={cn("rounded-full border px-3 py-1 transition-colors",
                      offerMode === m.id ? "border-primary/40 bg-primary/15 text-primary" : "border-border text-muted-foreground")}>
                    {m.label}
                  </button>
                ))}
                {who.data?.chat_enabled === false && <span className="text-muted-foreground">chat_enabled: false</span>}
              </div>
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
              <aside className="hidden min-h-0 border-l border-border bg-card p-4 2xl:block">
                <AccessLogPanel paused={running} session={who.data?.session} />
              </aside>
            )}
          </motion.div>
        )}
      </AnimatePresence>

      {!chatOpen && (
        <ChatLauncher
          count={selected.length}
          forecast={forecast}
          onOpen={openChat}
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


      <Sheet open={mobileBundlesOpen} onOpenChange={setMobileBundlesOpen}>
        <SheetContent side="left" className="w-[92vw] p-4 sm:max-w-md">
          <SheetHeader className="mb-4 pr-8">
            <SheetTitle>Wissens-Bundles</SheetTitle>
            <SheetDescription>Haken setzen, Raj nutzt alle markierten.</SheetDescription>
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

function ChatLauncher({ count, forecast, onOpen }: { count: number; forecast: string | null; onOpen: () => void }) {
  const ready = count > 0;
  return (
    <div className="pointer-events-none fixed right-4 top-[4.75rem] z-30 flex w-72 flex-col items-end gap-2 no-print sm:right-5">
      <motion.div className="pointer-events-auto" whileHover={{ scale: ready ? 1.03 : 1 }} whileTap={{ scale: 0.97 }}>
        <Button
          disabled={!ready}
          onClick={onOpen}
          className="h-11 rounded-full bg-foreground px-5 text-background shadow-soft hover:bg-foreground/90"
        >
          <MessageCircle className="size-4" />
          Chat mit Raj öffnen
          {ready && (
            <span className="ml-1 grid size-5 place-items-center rounded-full bg-primary text-[11px] font-bold text-primary-foreground">
              {count}
            </span>
          )}
        </Button>
      </motion.div>
      <AnimatePresence mode="wait">
        <motion.div
          key={ready ? `r${count}` : "idle"}
          initial={{ opacity: 0, y: -6, scale: 0.97 }}
          animate={{ opacity: 1, y: 0, scale: 1 }}
          exit={{ opacity: 0, y: -4 }}
          transition={{ type: "spring", stiffness: 280, damping: 24 }}
          className="pointer-events-auto flex items-start gap-2 rounded-2xl rounded-tr-none border border-border bg-card px-3 py-2.5 text-xs leading-5 shadow-soft"
        >
          <BreadBuddy closed={false} size={44} />
          <span>
            <span className="block text-[10px] font-bold uppercase tracking-[0.18em] text-primary">Raj</span>
            {ready
              ? `${count} ${count === 1 ? "Bundle" : "Bundles"} gewählt. ${forecast ?? ""}`
              : "Wähl Bundles, dann sag ich dir, was eine Anfrage kostet."}
          </span>
        </motion.div>
      </AnimatePresence>
    </div>
  );
}
