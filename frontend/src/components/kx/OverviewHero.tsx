import { motion } from "framer-motion";
import { CheckCircle2, Coins, FileText, Quote, ShieldCheck } from "lucide-react";
import { BreadBuddy } from "./BreadBuddy";

const CARDS = [
  { icon: Quote, title: "Zitate verifiziert", line: "jede Aussage mit Quelle", side: "left", y: 0 },
  { icon: ShieldCheck, title: "Nur freigegeben", line: "Raj liest, was du darfst", side: "left", y: 1 },
  { icon: Coins, title: "Tokens vorher klar", line: "Prognose vor dem Senden", side: "right", y: 0 },
  { icon: FileText, title: "Angebot als One-Pager", line: "fertig zum Teilen", side: "right", y: 1 },
] as const;

function MiniCard({ c, i }: { c: (typeof CARDS)[number]; i: number }) {
  const Icon = c.icon;
  return (
    <motion.div
      initial={{ opacity: 0, y: 12 }}
      animate={{ opacity: 1, y: [0, -4, 0] }}
      transition={{
        opacity: { delay: 0.15 + i * 0.08, duration: 0.4 },
        y: { delay: i * 0.6, duration: 5, repeat: Infinity, ease: "easeInOut" },
      }}
      className="relative w-52 rounded-xl border border-border bg-card p-3.5 text-left shadow-soft"
    >
      <CheckCircle2 className="absolute right-2.5 top-2.5 size-4 text-success" />
      <span className="grid size-8 place-items-center rounded-lg bg-secondary text-primary">
        <Icon className="size-4" />
      </span>
      <p className="mt-2.5 text-sm font-semibold">{c.title}</p>
      <p className="text-xs text-muted-foreground">{c.line}</p>
      <div className="mt-2.5 space-y-1.5">
        <div className="h-1.5 w-4/5 rounded-full bg-secondary" />
        <div className="h-1.5 w-3/5 rounded-full bg-secondary" />
      </div>
    </motion.div>
  );
}

export function OverviewHero() {
  return (
    <div className="mx-auto mb-10 max-w-4xl text-center">
      <motion.h1
        initial={{ opacity: 0, y: 10 }}
        animate={{ opacity: 1, y: 0 }}
        transition={{ duration: 0.5 }}
        className="text-balance text-5xl font-medium leading-[0.95] tracking-[-0.045em] sm:text-7xl"
      >
        Welches Problem
        <br />
        <span className="text-primary">löst Raj</span> für dich?
      </motion.h1>
      <p className="mx-auto mt-6 max-w-xl text-pretty text-base leading-7 text-muted-foreground">
        Tippe die passenden Bundles an, der Doppelpunkt zeigt mehr. Dann oben rechts den Chat mit
        Raj öffnen.
      </p>
      <div className="mt-8 flex items-center justify-center gap-10">
        <div className="hidden flex-col gap-4 lg:flex">
          {CARDS.filter((c) => c.side === "left").map((c, i) => (
            <MiniCard key={c.title} c={c} i={i} />
          ))}
        </div>
        <div className="relative grid place-items-center">
          <div className="absolute size-40 rounded-full bg-primary/10 blur-2xl" />
          <BreadBuddy closed={false} size={150} />
        </div>
        <div className="hidden flex-col gap-4 lg:flex">
          {CARDS.filter((c) => c.side === "right").map((c, i) => (
            <MiniCard key={c.title} c={c} i={i + 2} />
          ))}
        </div>
      </div>
    </div>
  );
}
