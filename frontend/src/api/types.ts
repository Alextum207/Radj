export interface Persona { id: string; name: string; role: string; team: string | null }
export interface Estimate { tokens_low: number; tokens_high: number; bundles: { id: string; tokens: number }[]; basis: string }
export interface Skill { name: string; description: string }
export interface WhoAmI { persona: Persona; session: string; selected: string[]; chat_enabled: boolean; estimate?: Estimate; skills?: Skill[] }
export interface Bundle {
  id: string; title: string; description: string; owner_team: string; contact: string;
  concepts_visible: number; updated: string; stale: number; access: string; access_reason: string;
  selected: boolean; matches: string[];
}
export interface BundlesResponse { query: string; selected: string[]; bundles: Bundle[] }
export interface SelectResponse { selected: string[]; unknown: string[]; estimate?: Estimate }
export interface Citation { id: string; title: string; bundle: string }
export interface Slide { title: string; bullets: string[] }
export interface ChatResponse {
  question: string; answer: string; facts: string | null; recommendation: string | null;
  citations: Citation[]; citation_check: { removed: number; note: string | null };
  sources: number; usage: { prompt_tokens: number; completion_tokens: number; total_tokens: number } | null;
  model: string; elapsed_ms: number; estimate?: Estimate;
  followups: string[];
  mode?: string;
  investment_warning?: string | null;
  slides?: Slide[] | null;
  slides_error?: string | null;
  sentences?: string[] | null;
  explain_error?: string | null;
}
export interface ConceptRef { id: string; title: string; bundle: string }
export interface Concept {
  id: string; title: string; bundle: string; type: string; description: string; sensitivity: string;
  metadata: Record<string, unknown>; body: string; links: ConceptRef[]; backlinks: ConceptRef[];
}
export interface LogEntry { ts: string; tool: string; concept: string | null; decision: "allowed" | "denied"; reason: string }
export interface LogResponse { session: string; entries: LogEntry[] }
