import { ArrowLeft, Printer, CheckCircle2, AlertTriangle } from "lucide-react";
import { Button } from "@/components/ui/button";
import type { ChatResponse } from "@/api/types";
import { useSession } from "@/lib/session";
import { Markdown } from "./Markdown";
import { DemoBadge } from "./DemoBadge";

// The whole answer as one readable document: nothing collapsed, so the printed PDF shows everything.
export function ResultOnePager({ r, onBack, onOpen }: { r: ChatResponse; onBack: () => void; onOpen: (id: string) => void }) {
  const { persona } = useSession();
  const titles = Object.fromEntries(r.citations.map((c) => [c.id, c.title]));
  const doc = r.facts !== null ? `## Was wir wissen\n\n${r.facts}\n\n## Mein Vorschlag\n\n${r.recommendation ?? ""}` : r.answer;
  const h1 = /^#\s+(.+)$/m.exec(doc);
  const title = h1?.[1]?.trim() ?? r.question;
  const body = h1 ? doc.replace(h1[0], "").trim() : doc;
  const date = new Date().toLocaleDateString("de-DE", { day: "2-digit", month: "long", year: "numeric" });

  return (
    <div className="print-root fixed inset-0 z-40 overflow-y-auto bg-background/95 backdrop-blur-xl">
      <div className="mx-auto max-w-4xl space-y-4 px-4 py-6">
        <div className="flex items-center gap-2 no-print">
          <Button variant="ghost" onClick={onBack}><ArrowLeft className="size-4" />Zurück zum Chat</Button>
          <div className="ml-auto flex items-center gap-2">
            <DemoBadge />
            <Button onClick={() => window.print()}><Printer className="size-4" />Als PDF speichern</Button>
          </div>
        </div>
        <article className="print-page rounded-2xl border border-border bg-card px-8 py-10 shadow-soft sm:px-12">
          <div className="mb-2 text-xs uppercase tracking-wider text-muted-foreground">
            3C · {persona?.name ?? ""} · {date}
          </div>
          <h1 className="text-3xl font-semibold leading-tight">{title}</h1>
          {h1 && <p className="mt-2 text-sm text-muted-foreground">Anfrage: {r.question}</p>}
          <div className="mt-6 text-[15px] leading-7 [&_h2]:mb-2 [&_h2]:mt-8 [&_h2]:border-b [&_h2]:border-border [&_h2]:pb-1 [&_h2]:text-lg [&_h2]:font-semibold [&_li]:my-1.5 [&_ol]:list-decimal [&_ol]:pl-6 [&_ul]:list-disc [&_ul]:pl-6">
            <Markdown text={body} onOpen={onOpen} titles={titles} />
          </div>
          {r.citations.length > 0 && (
            <section className="mt-10 border-t border-border pt-4 text-sm">
              <h2 className="mb-2 font-semibold">Quellen</h2>
              <ol className="list-decimal space-y-1 pl-6 text-muted-foreground">
                {r.citations.map((c) => (
                  <li key={c.id}>
                    <button className="text-left hover:text-foreground hover:underline" onClick={() => onOpen(c.id)}>{c.title}</button>
                  </li>
                ))}
              </ol>
            </section>
          )}
          <footer className="mt-6 text-xs text-muted-foreground">
            {r.citation_check.removed > 0
              ? <span className="inline-flex items-center gap-1 text-warning"><AlertTriangle className="size-3.5" />Einige Angaben wurden entfernt, weil die Quelle nicht zugänglich ist.</span>
              : <span className="inline-flex items-center gap-1 text-success"><CheckCircle2 className="size-3.5" />Alle Angaben mit geprüften Quellen belegt</span>}
          </footer>
        </article>
      </div>
    </div>
  );
}
