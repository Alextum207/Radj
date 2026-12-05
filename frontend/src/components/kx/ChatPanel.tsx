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
import { bundleGroup, fmtInt, fmtSec } from "@/lib/format";
import { RajSays } from "./Raj";
import { Markdown, CitationChip } from "./Markdown";
import { CountUp } from "./CountUp";
import { ForecastVsActual } from "./Forecast";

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
    text = "Netzwerkfehler. Der Server ist nicht erreichbar.";
  if (error instanceof ApiError) {
    const detail = error.message && error.message !== error.code ? `${error.message} (${error.code})` : error.code;
    if (error.status === 503) {
      icon = <Lock className="size-4" />;
      text = detail;
    } else if (error.status === 502) {
      icon = <ServerCrash className="size-4" />;
      text = detail;
    } else if (error.code === "timeout") text = detail;
    else text = detail;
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
            prompt_tokens {fmtInt(r.usage.prompt_tokens)} · completion_tokens {fmtInt(r.usage.completion_tokens)} · total_tokens <CountUp value={r.usage.total_tokens} format={fmtInt} fromZero />
          </>
        ) : (
          "usage: null"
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
  onAsk?: (question: string) => void;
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
            <CitationChip key={c.id} id={c.id} title={`${c.title} · ${c.bundle}`} onOpen={onOpen} />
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
      {onAsk && r.followups.length > 0 && (
        <div className="space-y-1.5">
          <p className="text-xs font-semibold uppercase tracking-wider text-muted-foreground">followups</p>
          <div className="flex flex-wrap gap-2">
            {r.followups.map((q) => (
              <Button key={q} size="sm" variant="outline" className="h-auto whitespace-normal py-1.5 text-left" onClick={() => onAsk(q)}>
                {q}
              </Button>
            ))}
          </div>
        </div>
      )}
      {Array.isArray(r.slides) && (
        <div className="grid gap-3 sm:grid-cols-2">
          {r.slides.map((s, i) => (
            <div key={`${s.title}-${i}`} className="glass p-4">
              <h3 className="mb-2 text-sm font-semibold">{s.title}</h3>
              <ul className="space-y-1 text-sm">{s.bullets.map((b, j) => <li key={j}><Markdown text={b} onOpen={onOpen} titles={titles} /></li>)}</ul>
            </div>
          ))}
        </div>
      )}
      {r.slides === null && r.slides_error && <p className="text-sm">{r.slides_error}</p>}
      {Array.isArray(r.sentences) && (
        <ol className="glass list-decimal space-y-2 p-4 pl-8 text-sm">
          {r.sentences.map((s, i) => <li key={i}><Markdown text={s} onOpen={onOpen} titles={titles} /></li>)}
        </ol>
      )}
      {r.explain_error && <p className="text-sm">{r.explain_error}</p>}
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
  bundles,
  onOpen,
  onOnePager,
  onAsk,
}: {
  turns: Turn[];
  bundles: Bundle[];
  onOpen: (id: string) => void;
  onOnePager: (id: number) => void;
  onAsk?: (question: string) => void;
}) {
  return (
    <Conversation className="min-h-0">
      <ConversationContent className="mx-auto h-full w-full max-w-3xl gap-6 px-1 pb-6 pt-2 sm:px-3">
        {turns.length === 0 && (
          <ConversationEmptyState className="min-h-full items-start px-4 py-10 text-left sm:px-8">
            <div className="w-full max-w-2xl space-y-4">
              <RajSays
                size={96}
                text={
                  <>
                    Hi, ich bin Raj. Ich arbeite mit {bundles.length === 1 ? "diesem Wissens-Bundle" : `diesen ${bundles.length} Wissens-Bundles`} und nur mit Inhalten, die für dich freigegeben sind.
                    <span className="mt-1 block text-muted-foreground">
                      Beschreib mir die Kundenanfrage oder füge den Ausschreibungstext ein. Daraus baue ich dir dein Angebot.
                    </span>
                  </>
                }
              />
              {bundles.length > 0 && (
                <div className="ml-[108px] flex flex-wrap gap-2">
                  {bundles.map((b) => (
                    <span key={b.id} className="border-l-2 border-primary bg-card px-3 py-1.5 text-xs shadow-soft">
                      <span className="block text-[10px] font-semibold uppercase tracking-wider text-muted-foreground">{bundleGroup(b.id)}</span>
                      <span className="font-medium">{b.title}</span>
                    </span>
                  ))}
                </div>
              )}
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
                    Abgebrochen. Der Server kann die Anfrage noch zu Ende rechnen.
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
        className="[&>div]:rounded-xl [&>div]:border-border [&>div]:bg-card [&>div]:shadow-soft"
      >
        <PromptInputTextarea
          ref={ref}
          name="message"
          value={value}
          rows={2}
          aria-label="Nachricht an Raj"
          placeholder="Schreib Raj die Kundenanfrage oder füge den Ausschreibungstext ein"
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
      <Shimmer as="span">Raj liest deine Bundles …</Shimmer>
      <span className="ml-auto font-mono text-xs text-muted-foreground">{secs} s</span>
    </div>
  );
}
