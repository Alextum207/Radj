import type { LogEntry } from "@/api/types";

const nf = (min: number, max: number) => new Intl.NumberFormat("de-DE", { minimumFractionDigits: min, maximumFractionDigits: max });
export const fmtInt = (n: number) => new Intl.NumberFormat("de-DE").format(Math.round(n));
export const fmtK = (n: number) => nf(0, 1).format(n / 1000) + "k";
export const fmtUsd = (n: number) => "$" + nf(2, 3).format(n);
export const fmtSec = (ms: number) => nf(1, 1).format(ms / 1000);
export const cost = (tokens: number, price: number) => (tokens / 1_000_000) * price;

export function fmtTime(ts: string) {
  const m = /T(\d{2}:\d{2}:\d{2})/.exec(ts);
  return m?.[1] ?? ts;
}
export const logKey = (e: LogEntry) => `${e.ts}|${e.tool}|${e.concept ?? ""}|${e.reason}`;

export const ACCESS_LABEL: Record<string, { label: string; tone: "ok" | "warn" | "bad" }> = {
  "Full access": { label: "Voller Zugriff", tone: "ok" },
  "No confidential content": { label: "Ohne vertrauliche Inhalte", tone: "warn" },
  "Public only": { label: "Nur öffentlich", tone: "bad" },
  "No access": { label: "Kein Zugriff", tone: "bad" },
};
export const bundleGroup = (id: string) => id.split("/")[0] ?? id;
export const bundleOfConcept = (id: string) => id.split("/").slice(0, 2).join("/");
