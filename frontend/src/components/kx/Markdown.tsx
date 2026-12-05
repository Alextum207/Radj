import ReactMarkdown, { type Components } from "react-markdown";
import remarkGfm from "remark-gfm";
import { Tooltip, TooltipContent, TooltipTrigger } from "@/components/ui/tooltip";
import { cn } from "@/lib/utils";

const CONCEPT_RE = /^[a-z0-9][\w.-]*\/[\w.-]+\/[\w./-]+$/i;
const REMOVED = "[citation removed]";

export function CitationChip({ id, title, onOpen, className }: { id: string; title?: string; onOpen: (id: string) => void; className?: string }) {
  const chip = (
    <button
      type="button"
      onClick={() => onOpen(id)}
      className={cn(
        "inline-flex max-w-full items-center rounded-md border border-primary/30 bg-primary/10 px-1.5 py-0.5 align-baseline font-mono text-[0.78em] text-primary transition-colors duration-200 hover:bg-primary/20",
        className,
      )}
    >
      <span className="truncate">{id}</span>
    </button>
  );
  if (!title) return chip;
  return (
    <Tooltip>
      <TooltipTrigger asChild>{chip}</TooltipTrigger>
      <TooltipContent>{title}</TooltipContent>
    </Tooltip>
  );
}

export function RemovedPill() {
  return (
    <Tooltip>
      <TooltipTrigger asChild>
        <span tabIndex={0} className="inline-flex rounded-full bg-muted px-2 py-0.5 text-[0.78em] text-muted-foreground line-through">
          citation removed
        </span>
      </TooltipTrigger>
      <TooltipContent>Dieses Zitat konnte nicht verifiziert werden</TooltipContent>
    </Tooltip>
  );
}

export function Markdown({ text, onOpen, titles, plain = false }: { text: string; onOpen: (id: string) => void; titles?: Record<string, string>; plain?: boolean }) {
  const src = plain ? text : text.split(REMOVED).join("`" + REMOVED + "`");
  const components: Components = {
    code({ children, className }) {
      const raw = String(children ?? "").replace(/\n$/, "");
      if (plain) return <>{raw}</>;
      const id = raw.trim();
      if (!className && id === REMOVED) return <RemovedPill />;
      if (!className && CONCEPT_RE.test(id)) {
        const t = titles?.[id];
        return t ? <CitationChip id={id} title={t} onOpen={onOpen} /> : <CitationChip id={id} onOpen={onOpen} />;
      }
      return <code className="rounded bg-muted px-1 py-0.5 font-mono text-[0.85em]">{children}</code>;
    },
    a({ children, href }) {
      if (plain) return <>{children}</>;
      return <a href={href} target="_blank" rel="noreferrer noopener">{children}</a>;
    },
  };
  return (
    <div className="prose-kx">
      <ReactMarkdown remarkPlugins={[remarkGfm]} skipHtml components={components}>{src}</ReactMarkdown>
    </div>
  );
}
