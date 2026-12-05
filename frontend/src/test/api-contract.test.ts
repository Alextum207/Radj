import { describe, expect, it } from "vitest";
import { shapeIssues } from "@/api/schemas";
import { fmtUpdated, metaText } from "@/lib/format";
import { chatBody } from "@/lib/offerModes";

const persona = { id: "x", name: "X", role: "R", team: null };
const estimate = { tokens_low: 100, tokens_high: 200, bundles: [{ id: "portfolio/sap", tokens: 10 }], basis: "basis" };
const whoami = { persona, session: "s", selected: ["portfolio/sap"], chat_enabled: true, estimate, skills: [{ name: "bid-strategy", description: "d" }] };
const bundle = {
  id: "portfolio/sap", title: "t", description: "d", owner_team: "portfolio-sap", contact: "c",
  concepts_visible: 1, updated: "2026-11-03", stale: 0, access: "Full access", access_reason: "why",
  selected: true, matches: [],
};
const chat = {
  question: "q", answer: "a", facts: null, recommendation: null, citations: [],
  citation_check: { removed: 0, note: null }, sources: 0, usage: null, model: "m", elapsed_ms: 1,
  estimate, followups: ["next"],
};

describe("response shapes match the backend", () => {
  const cases: [string, unknown][] = [
    ["/api/personas", { personas: [persona] }],
    ["/api/login", { token: "t", persona }],
    ["/api/logout", { ok: true }],
    ["/api/whoami", whoami],
    ["/api/bundles", { query: "", selected: [], bundles: [bundle] }],
    ["/api/select", { selected: [], unknown: [], estimate }],
    ["/api/chat", chat],
    ["/api/chat", { ...chat, mode: "proposal", investment_warning: null }],
    ["/api/chat", { ...chat, mode: "proposal", investment_warning: "Zahl ohne Beleg" }],
    ["/api/chat", { ...chat, slides: [{ title: "Investment", bullets: ["nach Absprache"] }], slides_error: null, mode: "proposal_deck" }],
    ["/api/chat", { ...chat, slides: null, slides_error: "unreadable" }],
    ["/api/chat", { ...chat, sentences: ["Ein Satz."], explain_error: null, mode: "proposal_explain" }],
    ["/api/concept/portfolio/sap/x", {
      id: "portfolio/sap/x", title: "t", bundle: "portfolio/sap", type: "Item", description: "d",
      sensitivity: "internal", metadata: {}, body: "", links: [], backlinks: [],
    }],
    ["/api/log", { session: "s", entries: [{ ts: "2026-12-05T13:51:53", tool: "read_concept", concept: null, decision: "denied", reason: "Not found, or not accessible with your access rights." }] }],
    ["/api/session/new", { session: "s2" }],
  ];
  it.each(cases)("%s", (path, data) => expect(shapeIssues(path, data)).toEqual([]));
  it("reports drift by field path", () => {
    expect(shapeIssues("/api/whoami", { ...whoami, chat_enabled: "yes" })).toEqual(["chat_enabled"]);
  });
});

describe("offer mode request", () => {
  it("sends the same chat body plus the chosen mode", () => {
    expect(chatBody("q", "answer")).toEqual({ question: "q", mode: "answer" });
    expect(chatBody("q", "proposal", ["bid-strategy"])).toEqual({ question: "q", mode: "proposal", skills: ["bid-strategy"] });
    expect(chatBody("q", "proposal_deck")).toEqual({ question: "q", mode: "proposal_deck" });
    expect(chatBody("q", "proposal_explain")).toEqual({ question: "q", mode: "proposal_explain" });
  });
});

describe("display rules", () => {
  it("shows 'unbekannt' for non-date updated", () => {
    expect(fmtUpdated("unknown")).toBe("unbekannt");
    expect(fmtUpdated("2026-11-03")).toBe("03.11.2026");
  });
  it("renders metadata lists and objects as text", () => {
    expect(metaText(["a", "b"])).toBe("a, b");
    expect(metaText({ by: "x" })).toContain('"by": "x"');
    expect(metaText("<b>x</b>")).toBe("<b>x</b>");
  });
});
