import { CheckCircle2, AlertCircle, Coins } from "lucide-react";
import { Tooltip, TooltipContent, TooltipTrigger } from "@/components/ui/tooltip";
import type { ChatResponse, Estimate } from "@/api/types";
import { fmtInt, fmtK } from "@/lib/format";
import { useCountUp } from "./CountUp";

export function ForecastChip({ estimate }: { estimate: Estimate | undefined }) {
  const low = useCountUp(estimate?.tokens_low ?? 0);
  const high = useCountUp(estimate?.tokens_high ?? 0);
  if (!estimate) return null;
  return (
    <Tooltip>
      <TooltipTrigger asChild>
        <span tabIndex={0} className="inline-flex items-center gap-1.5 rounded-full border border-primary/30 bg-primary/10 px-3 py-1 text-xs text-foreground">
          <Coins className="size-3.5 text-primary" />
          ≈ {fmtK(low)} bis {fmtK(high)} Tokens (tokens_low–tokens_high)
        </span>
      </TooltipTrigger>
      <TooltipContent className="max-w-sm">
        <p className="mb-2">{estimate.basis}</p>
        <ul className="space-y-0.5 font-mono text-[11px]">
          {estimate.bundles.map((b) => <li key={b.id}>{b.id}: {fmtInt(b.tokens)}</li>)}
        </ul>
      </TooltipContent>
    </Tooltip>
  );
}

export function ForecastVsActual({ r, small }: { r: ChatResponse; small?: boolean }) {
  const e = r.estimate;
  const total = r.usage?.total_tokens;
  if (!e && total === undefined) return null;
  const inRange = e && total !== undefined ? total >= e.tokens_low && total <= e.tokens_high : null;
  return (
    <div className={`flex flex-wrap items-center gap-1.5 ${small ? "text-[11px]" : "text-xs"} text-muted-foreground`}>
      {inRange === true && <CheckCircle2 className="size-3.5 text-success" />}
      {inRange === false && <AlertCircle className="size-3.5 text-warning" />}
      {e && <span>Prognose {fmtInt(e.tokens_low)} bis {fmtInt(e.tokens_high)}</span>}
      {e && total !== undefined && <span>vs.</span>}
      {total !== undefined && (
        <span className={inRange === false ? "text-warning" : inRange ? "text-success" : ""}>
          tatsächlich {fmtInt(total)} Tokens (total_tokens)
        </span>
      )}
    </div>
  );
}

/** Klartext-Prognose, wie Raj sie sagt. */
export function useForecastText(estimate: Estimate | undefined) {
  if (!estimate) return null;
  return `Eine Anfrage verbraucht ungefähr ${fmtK(estimate.tokens_low)} bis ${fmtK(estimate.tokens_high)} Tokens (tokens_low–tokens_high).`;
}
