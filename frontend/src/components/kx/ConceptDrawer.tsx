import { useQuery, useQueryClient } from "@tanstack/react-query";
import { Lock, AlertTriangle, Loader2 } from "lucide-react";
import { Sheet, SheetContent, SheetHeader, SheetTitle, SheetDescription } from "@/components/ui/sheet";
import { Button } from "@/components/ui/button";
import { Badge } from "@/components/ui/badge";
import { useSession } from "@/lib/session";
import { ApiError } from "@/api/client";
import type { Concept, SelectResponse } from "@/api/types";
import { Markdown, CitationChip } from "./Markdown";
import { bundleOfConcept } from "@/lib/format";
import { toast } from "sonner";

const META_KEYS = ["owner", "maturity", "status", "verified"] as const;

function metaText(v: unknown): string {
  if (v === null || v === undefined) return "–";
  if (typeof v === "object") {
    const o = v as Record<string, unknown>;
    if ("by" in o || "at" in o) return [o["by"], o["at"]].filter(Boolean).map(String).join(" · ");
    return JSON.stringify(v);
  }
  return String(v);
}

export function ConceptBody({ id, onOpen }: { id: string; onOpen: (id: string) => void }) {
  const { call, persona, epoch } = useSession();
  const qc = useQueryClient();
  // Concept IDs contain slashes and are sent unencoded on purpose.
  const q = useQuery({
    queryKey: ["concept", epoch, persona?.id, id],
    queryFn: () => call<Concept>(`/api/concept/${id}`),
    retry: false,
  });
  if (q.isPending) return <div className="flex items-center gap-2 p-6 text-muted-foreground"><Loader2 className="size-4 animate-spin" /> Lädt …</div>;
  if (q.error) {
    const e = q.error;
    if (e instanceof ApiError && e.status === 403 && e.code === "bundle_not_selected") {
      return (
        <div className="glass m-1 border-warning/40 p-5">
          <div className="mb-2 flex items-center gap-2 font-semibold text-warning"><AlertTriangle className="size-4" /> Bundle nicht ausgewählt</div>
          <p className="mb-4 text-sm">{e.message}</p>
          <Button
            onClick={async () => {
              const r = await call<SelectResponse>("/api/select", { method: "POST", body: { bundles: [bundleOfConcept(id)], mode: "add" } });
              qc.setQueryData(["whoami", epoch, persona?.id], (old: object | undefined) => old ? { ...old, selected: r.selected, ...(r.estimate ? { estimate: r.estimate } : {}) } : old);
              void qc.invalidateQueries({ queryKey: ["bundles"] });
              void qc.invalidateQueries({ queryKey: ["log"] });
              toast("Gilt ab der nächsten Antwort");
              void q.refetch();
            }}
          >Dieses Bundle auswählen</Button>
        </div>
      );
    }
    if (e instanceof ApiError && e.status === 404) {
      return (
        <div className="glass m-1 border-danger/40 p-5">
          <div className="mb-2 flex items-center gap-2 font-semibold text-danger"><Lock className="size-4" /> Nicht verfügbar</div>
          <p className="text-sm">{e.message}</p>
        </div>
      );
    }
    return (
      <div className="glass m-1 p-5 text-sm">
        <p className="mb-3">Das Konzept konnte nicht geladen werden.</p>
        <Button variant="secondary" onClick={() => void q.refetch()}>Erneut versuchen</Button>
      </div>
    );
  }
  const c = q.data;
  return (
    <div className="space-y-5">
      <h3 className="text-xl font-semibold leading-snug">{c.title}</h3>
      <div className="flex flex-wrap gap-2">
        <Badge variant="secondary">{c.type}</Badge>
        <Badge variant="outline" className="font-mono">{c.bundle}</Badge>
        <Badge className={c.sensitivity === "confidential" ? "bg-danger/20 text-danger" : c.sensitivity === "public" ? "bg-success/20 text-success" : "bg-warning/20 text-warning"}>
          {c.sensitivity}
        </Badge>
      </div>
      {c.description && <p className="text-sm text-muted-foreground">{c.description}</p>}
      <dl className="grid grid-cols-[auto_minmax(0,1fr)] gap-x-4 gap-y-1 text-sm">
        {META_KEYS.filter((k) => k in c.metadata).map((k) => (
          <div key={k} className="contents"><dt className="text-muted-foreground">{k}</dt><dd className="truncate">{metaText(c.metadata[k])}</dd></div>
        ))}
      </dl>
      <div className="glass p-4"><Markdown text={c.body} onOpen={onOpen} /></div>
      {[["Links", c.links], ["Backlinks", c.backlinks]].map(([label, list]) => (
        (list as Concept["links"]).length > 0 && (
          <div key={label as string}>
            <h4 className="mb-2 text-xs font-semibold uppercase tracking-wide text-muted-foreground">{label as string}</h4>
            <div className="flex flex-wrap gap-1.5">
              {(list as Concept["links"]).map((l) => <CitationChip key={l.id} id={l.id} title={l.title} onOpen={onOpen} />)}
            </div>
          </div>
        )
      ))}
    </div>
  );
}

export function ConceptDrawer({ id, onOpen, onClose }: { id: string | null; onOpen: (id: string) => void; onClose: () => void }) {
  return (
    <Sheet open={!!id} onOpenChange={(o) => !o && onClose()}>
      <SheetContent className="w-full overflow-y-auto border-border bg-popover/95 backdrop-blur-xl sm:max-w-xl no-print">
        <SheetHeader>
          <SheetTitle className="font-mono text-sm break-all">{id}</SheetTitle>
          <SheetDescription className="sr-only">Konzeptdetails</SheetDescription>
        </SheetHeader>
        <div className="px-4 pb-6">{id && <ConceptBody key={id} id={id} onOpen={onOpen} />}</div>
      </SheetContent>
    </Sheet>
  );
}
