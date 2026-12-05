import { AnimatePresence, motion } from "framer-motion";
import { BreadBuddy } from "./BreadBuddy";
import { cn } from "@/lib/utils";

export const AGENT_NAME = "Raj";

/** Raj mit Sprechblase. `text` wechselt mit sanfter Animation. */
export function RajSays({
  text,
  size = 72,
  className,
  side = "right",
}: {
  text: React.ReactNode;
  size?: number;
  className?: string;
  side?: "right" | "left";
}) {
  return (
    <div className={cn("flex items-end gap-3", side === "left" && "flex-row-reverse", className)}>
      <div className="shrink-0">
        <BreadBuddy closed={false} size={size} />
      </div>
      <AnimatePresence mode="wait">
        <motion.div
          key={typeof text === "string" ? text : "node"}
          initial={{ opacity: 0, y: 6, scale: 0.97 }}
          animate={{ opacity: 1, y: 0, scale: 1 }}
          exit={{ opacity: 0, y: -4 }}
          transition={{ type: "spring", stiffness: 280, damping: 24 }}
          className={cn(
            "relative mb-3 min-w-0 border border-border bg-card px-4 py-3 text-sm leading-6 text-foreground shadow-soft",
            side === "right" ? "rounded-2xl rounded-bl-none" : "rounded-2xl rounded-br-none",
          )}
        >
          <span className="mb-0.5 block text-[10px] font-bold uppercase tracking-[0.18em] text-primary">
            {AGENT_NAME}
          </span>
          {text}
        </motion.div>
      </AnimatePresence>
    </div>
  );
}
