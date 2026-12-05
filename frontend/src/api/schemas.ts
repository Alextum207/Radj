// zod shapes of every backend response (docs/API.md). Extra fields are allowed (loose objects).
import { z } from "zod";

const persona = z.looseObject({ id: z.string(), name: z.string(), role: z.string(), team: z.string().nullable() });
const estimate = z.looseObject({
  tokens_low: z.number(), tokens_high: z.number(),
  bundles: z.array(z.looseObject({ id: z.string(), tokens: z.number() })), basis: z.string(),
});
const bundle = z.looseObject({
  id: z.string(), title: z.string(), description: z.string(), owner_team: z.string(), contact: z.string(),
  concepts_visible: z.number(), updated: z.string(), stale: z.number(), access: z.string(), access_reason: z.string(),
  selected: z.boolean(), matches: z.array(z.string()),
});
const ref = z.looseObject({ id: z.string(), title: z.string(), bundle: z.string() });

export const schemas = {
  personas: z.looseObject({ personas: z.array(persona) }),
  login: z.looseObject({ token: z.string(), persona }),
  logout: z.looseObject({ ok: z.boolean() }),
  whoami: z.looseObject({
    persona, session: z.string(), selected: z.array(z.string()), chat_enabled: z.boolean(), estimate: estimate.optional(),
    skills: z.array(z.looseObject({ name: z.string(), description: z.string() })).optional(),
  }),
  bundles: z.looseObject({ query: z.string(), selected: z.array(z.string()), bundles: z.array(bundle) }),
  select: z.looseObject({ selected: z.array(z.string()), unknown: z.array(z.string()), estimate: estimate.optional() }),
  chat: z.looseObject({
    question: z.string(), answer: z.string(), facts: z.string().nullable(), recommendation: z.string().nullable(),
    citations: z.array(ref), citation_check: z.looseObject({ removed: z.number(), note: z.string().nullable() }),
    sources: z.number(),
    usage: z.looseObject({ prompt_tokens: z.number(), completion_tokens: z.number(), total_tokens: z.number() }).nullable(),
    model: z.string(), elapsed_ms: z.number(), estimate: estimate.optional(),
    followups: z.array(z.string()),
    mode: z.string().optional(),
    investment_warning: z.string().nullable().optional(),
    slides: z.array(z.looseObject({ title: z.string(), bullets: z.array(z.string()) })).nullable().optional(),
    slides_error: z.string().nullable().optional(),
    sentences: z.array(z.string()).nullable().optional(),
    explain_error: z.string().nullable().optional(),
  }),
  concept: z.looseObject({
    id: z.string(), title: z.string(), bundle: z.string(), type: z.string(), description: z.string(),
    sensitivity: z.string(), metadata: z.record(z.string(), z.unknown()), body: z.string(),
    links: z.array(ref), backlinks: z.array(ref),
  }),
  log: z.looseObject({
    session: z.string(),
    entries: z.array(z.looseObject({
      ts: z.string(), tool: z.string(), concept: z.string().nullable(),
      decision: z.enum(["allowed", "denied"]), reason: z.string(),
    })),
  }),
  sessionNew: z.looseObject({ session: z.string() }),
} as const;

/** Picks the schema for an API path (query and concept id ignored). */
export function schemaFor(path: string): { name: string; schema: z.ZodType } | null {
  const p = path.split("?")[0] ?? path;
  const map: Record<string, keyof typeof schemas> = {
    "/api/personas": "personas", "/api/login": "login", "/api/logout": "logout", "/api/whoami": "whoami",
    "/api/bundles": "bundles", "/api/select": "select", "/api/chat": "chat", "/api/log": "log",
    "/api/session/new": "sessionNew",
  };
  const key = p.startsWith("/api/concept/") ? "concept" : map[p];
  return key ? { name: p.startsWith("/api/concept/") ? "/api/concept/*" : p, schema: schemas[key] } : null;
}

/** Field paths that do not match. Never contains values. */
export function shapeIssues(path: string, data: unknown): string[] {
  const s = schemaFor(path);
  if (!s) return [];
  const r = s.schema.safeParse(data);
  return r.success ? [] : r.error.issues.map((i) => i.path.join(".") || "(root)");
}

/** Dev only: warn with endpoint and field paths, never token or content. */
export function checkShape(path: string, data: unknown) {
  if (!import.meta.env.DEV) return;
  const issues = shapeIssues(path, data);
  if (issues.length) console.warn(`[api-schema] ${schemaFor(path)?.name}: abweichende Felder: ${[...new Set(issues)].join(", ")}`);
}
