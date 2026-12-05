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

export const ACCESS_LABEL: Record<string, { label: string; tone: "ok" | "warn" | "bad" | "neutral" }> = {
  "Full access": { label: "Voller Zugriff", tone: "ok" },
  "No confidential content": { label: "Ohne vertrauliche Inhalte", tone: "warn" },
  "Public only": { label: "Nur öffentlich", tone: "bad" },
  "No access": { label: "Kein Zugriff", tone: "bad" },
};
/** `updated` may be the text "unknown" or another non-date: never guess a date. */
export function fmtUpdated(v: string): string {
  if (!/^\d{4}-\d{2}-\d{2}/.test(v)) return "unbekannt";
  const [y, m, d] = v.slice(0, 10).split("-");
  return `${d}.${m}.${y}`;
}
/** Free-form metadata value as safe plain text (rendered as text, never HTML). */
export function metaText(v: unknown): string {
  if (v === null || v === undefined) return "–";
  if (typeof v === "string") return v;
  if (typeof v === "number" || typeof v === "boolean") return String(v);
  if (Array.isArray(v) && v.every((x) => typeof x !== "object" || x === null)) return v.map(String).join(", ");
  return JSON.stringify(v, null, 2);
}
export const TOOL_LABEL: Record<string, string> = { select_bundles: "Auswahl geändert", pair: "Agent verbunden" };
export const bundleGroup = (id: string) => id.split("/")[0] ?? id;
export const bundleOfConcept = (id: string) => id.split("/").slice(0, 2).join("/");
