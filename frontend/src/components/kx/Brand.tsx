import logo from "@/assets/3c-logo.png.asset.json";
import agent from "@/assets/kawaii-brot-agent.png.asset.json";
import { cn } from "@/lib/utils";

export function BrandLogo({ className }: { className?: string }) {
  return (
    <img
      src={logo.url}
      alt="3C Knowledge Exchange"
      className={cn("size-10 shrink-0 rounded-xl object-contain", className)}
    />
  );
}

export function RajBadge() {
  return (
    <div className="flex items-center gap-2.5">
      <span className="relative shrink-0">
        <img src={agent.url} alt="" className="size-9 rounded-lg border border-border bg-card object-contain" />
        <span className="absolute -bottom-0.5 -right-0.5 size-3 rounded-full border-2 border-card bg-success" />
      </span>
      <span className="leading-tight">
        <span className="block text-sm font-semibold">Raj</span>
        <span className="block text-[11px] text-success">aktiv, baut dein Angebot</span>
      </span>
    </div>
  );
}
