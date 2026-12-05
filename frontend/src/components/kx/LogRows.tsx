import { Lock, Check } from "lucide-react";
import type { LogEntry } from "@/api/types";
import { TOOL_LABEL, fmtTime } from "@/lib/format";
import { Tooltip, TooltipContent, TooltipTrigger } from "@/components/ui/tooltip";

export function DecisionPill({ d }: { d: LogEntry["decision"] }) {
  return d === "allowed"
    ? <span className="inline-flex items-center gap-1 rounded-full bg-success/15 px-2 py-0.5 text-[11px] font-medium text-success"><Check className="size-3" />erlaubt</span>
    : <span className="inline-flex items-center gap-1 rounded-full bg-danger/15 px-2 py-0.5 text-[11px] font-medium text-danger"><Lock className="size-3" />verweigert</span>;
}

export function ToolBadge({ tool }: { tool: string }) {
  const label = TOOL_LABEL[tool];
  return <span title={tool} className={`rounded-md bg-secondary px-1.5 py-0.5 text-[11px] ${label ? "" : "font-mono"}`}>{label ?? tool}</span>;
}

export function LogRow({ e }: { e: LogEntry }) {
  return (
    <div className="space-y-1 border-b border-border px-1 py-2 last:border-0">
      <div className="flex items-center gap-2">
        <span className="font-mono text-[11px] text-muted-foreground">{fmtTime(e.ts)}</span>
        <ToolBadge tool={e.tool} />
        <span className="ml-auto"><DecisionPill d={e.decision} /></span>
      </div>
      <div className="truncate font-mono text-[12px]">{e.concept ?? <span className="italic text-muted-foreground">gesperrt</span>}</div>
      <Tooltip>
        <TooltipTrigger asChild>
          <p tabIndex={0} className="truncate text-[11px] text-muted-foreground">{e.reason}</p>
        </TooltipTrigger>
        <TooltipContent className="max-w-xs">{e.reason}</TooltipContent>
      </Tooltip>
    </div>
  );
}
