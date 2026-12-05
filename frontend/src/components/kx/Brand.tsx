import { motion, useReducedMotion } from "framer-motion";
import logo from "@/assets/3c-knowledge-exchange-logo.png.asset.json";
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

export function FloatingAgent({ title }: { title: string }) {
  const reduceMotion = useReducedMotion();
  return (
    <motion.aside
      initial={{ opacity: 0, y: -8, scale: 0.96 }}
      animate={
        reduceMotion ? { opacity: 1, y: 0, scale: 1 } : { opacity: 1, scale: 1, y: [0, -5, 0] }
      }
      transition={
        reduceMotion
          ? { duration: 0.2 }
          : { opacity: { duration: 0.2 }, y: { duration: 4, repeat: Infinity, ease: "easeInOut" } }
      }
      className="pointer-events-none fixed right-3 top-[7.5rem] z-30 flex flex-col items-end no-print sm:right-5 sm:top-44"
      aria-label={`Aktiver AI-Agent: ${title}`}
    >
      <div className="relative rounded-2xl border border-border bg-card p-1.5 shadow-agent">
        <img src={agent.url} alt="" className="size-11 rounded-xl object-contain sm:size-14" />
        <span className="absolute -bottom-0.5 -right-0.5 size-3 rounded-full border-2 border-card bg-success" />
      </div>
      <div className="mt-2 hidden max-w-36 rounded-xl bg-card/95 px-3 py-2 text-right shadow-soft sm:block">
        <p className="text-[10px] font-semibold uppercase tracking-widest text-primary">
          AI-Agent aktiv
        </p>
        <p className="mt-0.5 truncate text-xs font-medium text-foreground">{title}</p>
      </div>
    </motion.aside>
  );
}
