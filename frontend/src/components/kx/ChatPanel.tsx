import { useEffect, useRef, useState } from "react";
import { motion } from "framer-motion";
import {
  AlertTriangle,
  CheckCircle2,
  FileText,
  Loader2,
  ServerCrash,
  WifiOff,
  Lock,
} from "lucide-react";
import { Button } from "@/components/ui/button";
import {
  Conversation,
  ConversationContent,
  ConversationEmptyState,
  ConversationScrollButton,
} from "@/components/ai-elements/conversation";
import { Message, MessageContent } from "@/components/ai-elements/message";
import {
  PromptInput,
  PromptInputFooter,
  PromptInputSubmit,
  PromptInputTextarea,
} from "@/components/ai-elements/prompt-input";
import { Shimmer } from "@/components/ai-elements/shimmer";
import { ApiError } from "@/api/client";
import type { Bundle, ChatResponse } from "@/api/types";
import { fmtInt, fmtSec } from "@/lib/format";
import { Markdown, CitationChip } from "./Markdown";
import { CountUp } from "./CountUp";
import { ForecastVsActual } from "./Forecast";
import { DemoBadge } from "./DemoBadge";

export interface Turn {
  id: number;
  question: string;
  response?: ChatResponse;
  error?: unknown;
  pending?: boolean;
  cancelled?: boolean;
}

export function ChatErrorCard({ error, onRetry }: { error: unknown; onRetry: () => void }) {
  let icon = <WifiOff className="size-4" />,
    text = "Netzwerkfehler – der Server ist nicht erreichbar.";
  if (error instanceof ApiError) {
    if (error.status === 503) {
      icon = <Lock className="size-4" />;
      text = "Der Chat ist auf diesem Server nicht eingerichtet (kein LLM-Schlüssel).";
    } else if (error.status === 502) {
      icon = <ServerCrash className="size-4" />;
      text =
        "Der Agent konnte nicht fertig werden. Versuche es erneut oder stelle eine konkretere Frage.";
    } else if (error.code === "timeout")
      text = "Zeitüberschreitung – der Agent hat zu lange gebraucht.";
    else if (error.status === 400) text = error.message;
    else if (error.status > 0) text = error.message;
  }
  return (
    <div className="glass mb-4 border-danger/30 p-4">
      <div className="flex items-center gap-2 text-danger">
        {icon}
        <span className="text-sm text-foreground">{text}</span>
      </div>
      <Button size="sm" variant="secondary" className="mt-3" onClick={onRetry}>
        Erneut versuchen
      </Button>
    </div>
  );
}

function CounterBar({ r }: { r: ChatResponse }) {
  return (
    <div className="flex flex-wrap items-center gap-x-4 gap-y-1 text-sm text-muted-foreground">
      <span>
        {r.usage ? (
          <>
            <CountUp value={r.usage.total_tokens} format={fmtInt} fromZero /> Tokens
          </>
        ) : (
          "Tokens n/v"
        )}
      </span>
      <span>
        <CountUp value={r.sources} format={(n) => String(Math.round(n))} fromZero /> Quellen
      </span>
      <span>
        <CountUp value={r.elapsed_ms} format={fmtSec} fromZero /> s
      </span>
      <span className="text-[11px]">{r.model}</span>
    </div>
  );
}

export function AnswerCard({
  r,
  onOpen,
  onOnePager,
  onAsk,
}: {
  r: ChatResponse;
  onOpen: (id: string) => void;
  onOnePager: () => void;
  onAsk?: ((question: string) => void) | undefined;
}) {
  const titles = Object.fromEntries(r.citations.map((c) => [c.id, c.title]));
  return (
    <motion.div
      initial={{ opacity: 0, y: 8 }}
      animate={{ opacity: 1, y: 0 }}
      transition={{ duration: 0.25 }}
      className="w-full space-y-3"
    >
      <div className="flex items-center gap-2">
        <DemoBadge />
      </div>
      {r.facts !== null ? (
        <div className="grid gap-3 xl:grid-cols-2">
          <div className="glass p-4">
            <h3 className="mb-2 text-xs font-semibold uppercase tracking-wider text-muted-foreground">
              Fakten
            </h3>
            <Markdown text={r.facts} onOpen={onOpen} titles={titles} />
          </div>
          <div className="glass border-primary/20 p-4">
            <h3 className="mb-2 text-xs font-semibold uppercase tracking-wider text-primary">
              Empfehlung
            </h3>
            <Markdown text={r.recommendation ?? ""} onOpen={onOpen} titles={titles} />
          </div>
        </div>
      ) : (
        <div className="glass p-4">
          <h3 className="mb-2 text-xs font-semibold uppercase tracking-wider text-muted-foreground">
            Antwort
          </h3>
          <Markdown text={r.answer} onOpen={onOpen} titles={titles} />
        </div>
      )}
      {r.citations.length > 0 && (
        <div className="flex flex-wrap gap-1.5">
          {r.citations.map((c) => (
            <CitationChip key={c.id} id={c.id} title={c.title} onOpen={onOpen} />
          ))}
        </div>
      )}
      {r.citation_check.removed > 0 ? (
        <div className="flex items-start gap-2 rounded-xl border border-warning/30 bg-warning/10 p-3 text-sm">
          <AlertTriangle className="mt-0.5 size-4 shrink-0 text-warning" />
          {r.citation_check.note}
        </div>
      ) : (
        <div className="inline-flex items-center gap-1.5 text-xs text-success">
          <CheckCircle2 className="size-3.5" />
          Alle Zitate verifiziert
        </div>
      )}
      {onAsk && r.followups && r.followups.length > 0 && (
        <div className="space-y-1.5">
          <p className="text-xs font-semibold uppercase tracking-wider text-muted-foreground">Mehr erfahren</p>
          <div className="flex flex-wrap gap-2">
            {r.followups.map((q) => (
              <Button key={q} size="sm" variant="outline" className="h-auto whitespace-normal py-1.5 text-left" onClick={() => onAsk(q)}>
                {q}
              </Button>
            ))}
          </div>
        </div>
      )}
      <CounterBar r={r} />
      <ForecastVsActual r={r} />
      <Button size="sm" variant="secondary" onClick={onOnePager}>
        <FileText className="size-4" />
        Als One-Pager öffnen
      </Button>
    </motion.div>
  );
}

export function ChatTranscript({
  turns,
  activeBundle,
  onOpen,
  onOnePager,
  onAsk,
}: {
  turns: Turn[];
  activeBundle: Bundle | undefined;
  onOpen: (id: string) => void;
  onOnePager: (id: number) => void;
  onAsk?: (question: string) => void;
}) {
  return (
    <Conversation className="min-h-0">
      <ConversationContent className="mx-auto h-full w-full max-w-3xl gap-6 px-1 pb-6 pt-2 sm:px-3">
        {turns.length === 0 && (
          <ConversationEmptyState className="min-h-full px-4 py-10 sm:px-8">
            <div className="max-w-xl">
              <p className="mb-4 text-xs font-semibold uppercase tracking-[0.18em] text-primary">
                Dabei hilft dir dieser Agent
              </p>
              <h1 className="text-balance text-3xl font-semibold tracking-tight text-foreground sm:text-4xl">
                {activeBundle?.title ?? "Wissensagent"}
              </h1>
              <p className="mt-5 text-pretty text-base leading-7 text-muted-foreground sm:text-lg">
                {activeBundle?.description ??
                  "Stelle eine Frage zu den ausgewählten Wissens-Bundles."}
              </p>
              {activeBundle && (
                <p className="mt-6 text-sm text-muted-foreground">
                  {activeBundle.owner_team} · {activeBundle.concepts_visible} Konzepte
                </p>
              )}
              <p className="mt-8 text-sm text-muted-foreground">
                Beschreibe unten deine Kundenanfrage oder füge den Ausschreibungstext ein.
              </p>
            </div>
          </ConversationEmptyState>
        )}
        {turns.map((t) => (
          <div key={t.id} className="space-y-5">
            <Message from="user" className="max-w-[88%] sm:max-w-[80%]">
              <MessageContent className="rounded-2xl rounded-br-md bg-primary px-4 py-3 text-primary-foreground shadow-soft">
                <p className="whitespace-pre-wrap">{t.question}</p>
              </MessageContent>
            </Message>
            <Message from="assistant" className="max-w-full">
              <MessageContent className="w-full bg-transparent px-0 text-foreground">
                {t.pending && <Thinking />}
                {t.cancelled && (
                  <p className="text-xs text-muted-foreground">
                    Abgebrochen – der Server kann die Anfrage noch zu Ende rechnen.
                  </p>
                )}
                {t.response && (
                  <AnswerCard r={t.response} onOpen={onOpen} onOnePager={() => onOnePager(t.id)} onAsk={onAsk} />
                )}
              </MessageContent>
            </Message>
          </div>
        ))}
      </ConversationContent>
      <ConversationScrollButton
        aria-label="Zu den neuesten Nachrichten"
        className="bottom-3 shadow-soft"
      />
    </Conversation>
  );
}

export function Composer({
  value,
  onChange,
  onSend,
  disabledReason,
  busy,
}: {
  value: string;
  onChange: (v: string) => void;
  onSend: () => void;
  disabledReason: string | null;
  busy: boolean;
}) {
  const ref = useRef<HTMLTextAreaElement>(null);
  useEffect(() => {
    const el = ref.current;
    if (!el) return;
    el.style.height = "auto";
    el.style.height = Math.min(el.scrollHeight, 240) + "px";
  }, [value]);
  useEffect(() => {
    if (!busy) ref.current?.focus();
  }, [busy]);
  const disabled = !!disabledReason || busy || !value.trim();
  return (
    <div className="mx-auto w-full max-w-3xl px-1 pb-1 pt-3 sm:px-3">
      <PromptInput
        onSubmit={() => {
          if (!disabled) onSend();
        }}
        className="[&>div]:rounded-3xl [&>div]:border-border [&>div]:bg-card [&>div]:shadow-soft"
      >
        <PromptInputTextarea
          ref={ref}
          name="message"
          value={value}
          rows={2}
          aria-label="Frage an den Agenten"
          placeholder="Kundenanfrage erklären oder Ausschreibungstext einfügen …"
          onChange={(e) => onChange(e.target.value)}
          disabled={!!disabledReason || busy}
          className="max-h-60 min-h-16 px-2 text-sm leading-6 placeholder:text-muted-foreground"
        />
        <PromptInputFooter className="px-2 pb-2">
          <span className="pl-2 text-[11px] text-muted-foreground sm:text-xs">
            {disabledReason ?? "Enter sendet · Umschalt+Enter neue Zeile"}
          </span>
          <PromptInputSubmit
            status={busy ? "submitted" : "ready"}
            disabled={disabled}
            aria-label="Frage senden"
            className="size-9 shrink-0 rounded-full"
          />
        </PromptInputFooter>
      </PromptInput>
    </div>
  );
}

export function Thinking() {
  const [secs, setSecs] = useState(0);
  useEffect(() => {
    const t = setInterval(() => setSecs((s) => s + 1), 1000);
    return () => clearInterval(t);
  }, []);
  return (
    <div className="glass flex items-center gap-3 p-4 text-sm">
      <Loader2 className="size-4 animate-spin text-primary" />
      <Shimmer as="span">Der Agent durchsucht die Bundles …</Shimmer>
      <span className="ml-auto font-mono text-xs text-muted-foreground">{secs} s</span>
    </div>
  );
}
