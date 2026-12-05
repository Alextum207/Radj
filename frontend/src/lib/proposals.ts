import type { ChatResponse } from "@/api/types";

export interface Proposal { key: string; title: string; short: string; full: string; ids: string[]; conceptId?: string }
export interface ProposalSet { mode: "sections" | "concepts"; intro: string | null; items: Proposal[] }

const ID_RE = /`([a-z0-9][\w.-]*\/[\w.-]+\/[\w./-]+)`/gi;
export const idsIn = (t: string) => [...new Set([...t.matchAll(ID_RE)].map((m) => m[1] ?? ""))].filter(Boolean);

const stripMd = (t: string) => t.replace(/`[^`]*`/g, "").replace(/[*_#>]/g, "").replace(/\s+/g, " ").replace(/\(\s*\)/g, "").replace(/\s+([,.;:!?])/g, "$1").trim();
export function firstSentence(t: string) {
  const s = stripMd(t);
  const m = /^(.+?[.!?])(\s|$)/.exec(s);
  return (m?.[1] ?? s).trim();
}

function sentences(t: string) {
  return t.replace(/\n+/g, " ").split(/(?<=[.!?])\s+(?=[A-ZÄÖÜ(`])/);
}

export function deriveProposals(r: ChatResponse): ProposalSet {
  const text = (r.recommendation ?? r.answer ?? "").trim();
  const lines = text.split("\n");
  // a) headings
  if (lines.some((l) => /^#{2,3}\s/.test(l))) {
    const items: Proposal[] = [];
    let cur: { title: string; body: string[] } | null = null;
    const intro: string[] = [];
    for (const l of lines) {
      const h = /^#{2,3}\s+(.*)$/.exec(l);
      if (h) { if (cur) items.push(mk(items.length, cur.title, cur.body.join("\n"))); cur = { title: h[1] ?? "", body: [] }; }
      else if (cur) cur.body.push(l); else intro.push(l);
    }
    if (cur) items.push(mk(items.length, cur.title, cur.body.join("\n")));
    return { mode: "sections", intro: intro.join("\n").trim() || null, items };
  }
  // a) top-level list
  if (lines.some((l) => /^([-*+]|\d+[.)])\s/.test(l))) {
    const items: Proposal[] = [];
    const intro: string[] = [];
    let cur: string[] | null = null;
    for (const l of lines) {
      if (/^([-*+]|\d+[.)])\s/.test(l)) { if (cur) items.push(mk(items.length, null, cur.join("\n"))); cur = [l.replace(/^([-*+]|\d+[.)])\s+/, "")]; }
      else if (cur) cur.push(l); else intro.push(l);
    }
    if (cur) items.push(mk(items.length, null, cur.join("\n")));
    return { mode: "sections", intro: intro.join("\n").trim() || null, items };
  }
  // b) prose: one proposal per cited concept
  const cited = idsIn(text);
  const order = [...cited, ...r.citations.map((c) => c.id).filter((id) => !cited.includes(id))];
  const sents = sentences(text);
  const items = order.map((id, i) => {
    const c = r.citations.find((x) => x.id === id);
    const s = sents.find((x) => x.includes("`" + id + "`"));
    return { key: "c" + i, title: c?.title ?? id, short: s ? stripMd(s) : "", full: "", ids: [id], conceptId: id };
  });
  return { mode: "concepts", intro: text || null, items };
}

function mk(i: number, title: string | null, body: string): Proposal {
  const b = body.trim();
  return { key: "s" + i, title: title ? stripMd(title) : firstSentence(b), short: title ? firstSentence(b) : "", full: b, ids: idsIn((title ?? "") + "\n" + b) };
}
