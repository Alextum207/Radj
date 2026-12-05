import { useMemo, useState } from "react";
import { ArrowLeft, ChevronDown, Printer, Award, CheckCircle2, AlertTriangle } from "lucide-react";
import { Button } from "@/components/ui/button";
import { Badge } from "@/components/ui/badge";
import type { ChatResponse } from "@/api/types";
import { deriveProposals, type Proposal } from "@/lib/proposals";
import { useSession } from "@/lib/session";
import { Markdown, CitationChip } from "./Markdown";
import { ConceptBody } from "./ConceptDrawer";
import { SolutionMap } from "./SolutionMap";
import { ForecastVsActual } from "./Forecast";
import { DemoBadge } from "./DemoBadge";

function ProposalItem({ p, open, onToggle, onOpen, titles }: { p: Proposal; open: boolean; onToggle: () => void; onOpen: (id: string) => void; titles: Record<string, string> }) {
  return (
    <li className="border-b border-border py-2 last:border-0">
      <div className="flex items-start gap-3">
        <div className="min-w-0 flex-1">
          <div className="font-medium">{p.title}</div>
          {p.short && <p className="text-sm text-muted-foreground">{p.short}</p>}
          {p.ids.length > 0 && <div className="mt-1 flex flex-wrap gap-1">{p.ids.map((id) => <CitationChip key={id} id={id} title={titles[id] ?? id} onOpen={onOpen} />)}</div>}
        </div>
        <Button size="sm" variant="ghost" onClick={onToggle} aria-expanded={open} className="no-print shrink-0">
          Mehr<ChevronDown className={`size-4 transition-transform duration-200 ${open ? "rotate-180" : ""}`} />
        </Button>
      </div>
      {open && (
        <div className="mt-2 rounded-xl border border-border p-3 print-hide-body">
          {p.conceptId ? <ConceptBody id={p.conceptId} onOpen={onOpen} /> : <Markdown text={p.full} onOpen={onOpen} titles={titles} />}
        </div>
      )}
    </li>
  );
}

export function ResultOnePager({ r, onBack, onOpen }: { r: ChatResponse; onBack: () => void; onOpen: (id: string) => void }) {
  const { persona } = useSession();
  const set = useMemo(() => deriveProposals(r), [r]);
  const titles = Object.fromEntries(r.citations.map((c) => [c.id, c.title]));
  const [open, setOpen] = useState<Set<string>>(new Set());
  const [factsOpen, setFactsOpen] = useState(false);

  return (
    <div className="fixed inset-0 z-40 overflow-y-auto bg-background/95 backdrop-blur-xl">
      <div className="print-page mx-auto max-w-5xl space-y-5 px-6 py-6">
        <div className="flex items-center gap-2 no-print">
          <Button variant="ghost" onClick={onBack}><ArrowLeft className="size-4" />Zurück zum Arbeitsbereich</Button>
          <div className="ml-auto flex items-center gap-2">
            <DemoBadge />
            <Button onClick={() => { setOpen(new Set()); setFactsOpen(false); setTimeout(() => window.print(), 50); }}><Printer className="size-4" />Als PDF drucken</Button>
          </div>
        </div>
        <header>
          <div className="mb-1 flex items-center gap-2 text-xs uppercase tracking-wider text-muted-foreground">3C Knowledge Exchange · Angebot <span className="hidden print:inline"><DemoBadge /></span></div>
          <h1 className="text-2xl font-semibold leading-snug">{r.question}</h1>
        </header>
        <section className="glass p-3">
          <h2 className="mb-1 px-1 text-xs font-semibold uppercase tracking-wider text-muted-foreground">Lösungslandkarte</h2>
          <SolutionMap r={r} set={set} onOpen={onOpen} />
        </section>
        <section className="glass border-primary/30 p-4">
          <div className="mb-2 flex items-center gap-2">
            <h2 className="font-semibold">Vorschläge</h2>
            <Badge className="gap-1 bg-primary/20 text-primary"><Award className="size-3" />Unsere Empfehlung</Badge>
          </div>
          {set.mode === "concepts" && set.intro && <div className="mb-2 text-sm"><Markdown text={set.intro} onOpen={onOpen} titles={titles} /></div>}
          {set.mode === "sections" && set.intro && <div className="mb-2 text-sm"><Markdown text={set.intro} onOpen={onOpen} titles={titles} /></div>}
          {set.items.length === 0 ? <p className="text-sm text-muted-foreground">Keine Vorschläge in dieser Antwort.</p> : (
            <ul>{set.items.map((p) => (
              <ProposalItem key={p.key} p={p} open={open.has(p.key)} titles={titles} onOpen={onOpen}
                onToggle={() => setOpen((s) => { const n = new Set(s); if (n.has(p.key)) n.delete(p.key); else n.add(p.key); return n; })} />
            ))}</ul>
          )}
        </section>
        {r.facts && (
          <section className="glass p-4">
            <button className="flex w-full items-center justify-between text-left" onClick={() => setFactsOpen((v) => !v)} aria-expanded={factsOpen}>
              <h2 className="font-semibold">Belegte Fakten</h2>
              <ChevronDown className={`size-4 transition-transform duration-200 no-print ${factsOpen ? "rotate-180" : ""}`} />
            </button>
            {factsOpen && <div className="mt-2 print-hide-body"><Markdown text={r.facts} onOpen={onOpen} titles={titles} /></div>}
          </section>
        )}
        <footer className="flex flex-wrap items-center gap-x-5 gap-y-1 border-t border-border pt-3 text-xs text-muted-foreground">
          {r.citation_check.removed > 0
            ? <span className="inline-flex items-center gap-1 text-warning"><AlertTriangle className="size-3.5" />{r.citation_check.note}</span>
            : <span className="inline-flex items-center gap-1 text-success"><CheckCircle2 className="size-3.5" />Alle Zitate verifiziert</span>}
          <span>{r.sources} Quellen</span>
          <span>{r.model}</span>
          {persona && <span>{persona.name}</span>}
          <ForecastVsActual r={r} small />
        </footer>
      </div>
    </div>
  );
}
