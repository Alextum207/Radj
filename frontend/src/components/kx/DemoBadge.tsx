import { useSession } from "@/lib/session";
export function DemoBadge({ className = "" }: { className?: string }) {
  const { mock } = useSession();
  if (!mock) return null;
  return <span className={"rounded-md border border-warning/50 bg-warning/15 px-2 py-0.5 text-[11px] font-bold tracking-wider text-warning " + className}>DEMO-DATEN</span>;
}
