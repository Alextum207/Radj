// Mock backend: answers every api() call from src/mock/*.json. Kept separate from the real client.
import personas from "@/mock/personas.json";
import login from "@/mock/login.json";
import logout from "@/mock/logout.json";
import whoami from "@/mock/whoami.json";
import bundles from "@/mock/bundles.json";
import bundlesSearch from "@/mock/bundles-search.json";
import chat from "@/mock/chat.json";
import chatRemoved from "@/mock/chat-citation-removed.json";
import concept from "@/mock/concept.json";
import log from "@/mock/log.json";
import sessionNew from "@/mock/session-new.json";
import errors from "@/mock/errors.json";
import est from "@/mock/estimate.json";
import type { Estimate, LogEntry } from "./types";
import { ApiError } from "./errors";

const clone = <T,>(v: T): T => JSON.parse(JSON.stringify(v)) as T;
let selected: string[] = [...whoami.selected];
let chatCount = 0;
let playback: { start: number; entries: LogEntry[] } | null = null;
let shown: LogEntry[] = [];

function estimate(sel: string[]): Estimate {
  const table = est.bundle_tokens as Record<string, number>;
  const list = sel.map((id) => ({ id, tokens: table[id] ?? 0 }));
  const sum = list.reduce((a, b) => a + b.tokens, 0);
  const low = Math.round(est.base_tokens + sum * 0.9);
  return { tokens_low: low, tokens_high: Math.round(low + sum * est.high_factor), bundles: list, basis: est.basis };
}

const delay = (ms: number, signal?: AbortSignal) =>
  new Promise<void>((res, rej) => {
    const t = setTimeout(res, ms);
    signal?.addEventListener("abort", () => { clearTimeout(t); rej(new ApiError(0, "aborted", "Abgebrochen")); });
  });

function fail(key: keyof typeof errors): never {
  const e = errors[key] as { status: number; body: { error: string; message: string } };
  throw new ApiError(e.status, e.body.error, e.body.message);
}

function localIso(ms: number) {
  const d = new Date(ms - new Date(ms).getTimezoneOffset() * 60000);
  return d.toISOString().slice(0, 19);
}

export function resetMock() {
  selected = [...whoami.selected];
  chatCount = 0;
  playback = null;
  shown = [];
}

export async function mockApi<T>(path: string, opts: { method?: string; body?: unknown; signal?: AbortSignal }): Promise<T> {
  const url = new URL(path, "http://mock");
  const p = url.pathname;
  const body = (opts.body ?? {}) as Record<string, unknown>;
  const isLogPoll = p === "/api/log";
  if (!isLogPoll && p !== "/api/chat") await delay(600 + Math.random() * 600, opts.signal);

  let out: unknown;
  if (p === "/api/personas") out = personas;
  else if (p === "/api/login") {
    const pid = String(body["persona"] ?? "");
    const per = personas.personas.find((x) => x.id === pid);
    if (!per) throw new ApiError(400, "unknown_persona", "Unknown persona.");
    resetMock();
    out = { ...login, persona: per };
  } else if (p === "/api/logout") { resetMock(); out = logout; }
  else if (p === "/api/whoami") out = { ...whoami, selected, estimate: estimate(selected) };
  else if (p === "/api/bundles") {
    const q = url.searchParams.get("q") ?? "";
    const src = q.trim() ? bundlesSearch : bundles;
    out = { ...src, query: q, selected, bundles: src.bundles.map((b) => ({ ...b, selected: selected.includes(b.id) })) };
  } else if (p === "/api/select") {
    const ids = (body["bundles"] as string[]) ?? [];
    const mode = body["mode"];
    if (mode === "set") selected = [...ids];
    else if (mode === "add") selected = [...new Set([...selected, ...ids])];
    else selected = selected.filter((s) => !ids.includes(s));
    out = { selected, unknown: [], estimate: estimate(selected) };
  } else if (p === "/api/chat") {
    const start = Date.now();
    const entries = clone(log.entries as LogEntry[]).reverse().map((e, i) => ({ ...e, ts: localIso(start + i * 250) }));
    playback = { start, entries };
    const estNow = estimate(selected);
    await delay(2500 + entries.length * 150, opts.signal);
    shown = [...[...entries].reverse(), ...shown];
    playback = null;
    chatCount++;
    const src = chatCount % 2 === 0 ? chatRemoved : chat;
    out = { ...clone(src), question: String(body["question"] ?? src.question), estimate: estNow };
  } else if (p.startsWith("/api/concept/")) {
    const id = p.slice("/api/concept/".length);
    const cited = [...chat.citations, ...chatRemoved.citations].map((c) => c.id);
    if (id !== concept.id && !cited.includes(id)) fail("404_not_found_or_denied");
    const ref = [...chat.citations, ...chatRemoved.citations].find((c) => c.id === id);
    out = id === concept.id ? concept : { ...concept, id, title: ref?.title ?? id, bundle: ref?.bundle ?? concept.bundle };
  } else if (p === "/api/log") {
    let live: LogEntry[] = [];
    if (playback) {
      const n = Math.min(playback.entries.length, Math.floor((Date.now() - playback.start) / 250));
      live = playback.entries.slice(0, n).reverse();
    }
    const base = shown.length || playback ? shown : (log.entries as LogEntry[]);
    out = { session: log.session, entries: [...live, ...base].slice(0, Number(url.searchParams.get("limit") ?? 60)) };
  } else if (p === "/api/session/new") { shown = []; out = sessionNew; }
  else throw new ApiError(404, "not_found", "Not found.");
  return clone(out) as T;
}
