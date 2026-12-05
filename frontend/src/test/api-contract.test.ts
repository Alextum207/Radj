import { describe, expect, it } from "vitest";
import { shapeIssues } from "@/api/schemas";
import { fmtUpdated, metaText } from "@/lib/format";
import personas from "@/mock/personas.json";
import login from "@/mock/login.json";
import logout from "@/mock/logout.json";
import whoami from "@/mock/whoami.json";
import bundles from "@/mock/bundles.json";
import bundlesSearch from "@/mock/bundles-search.json";
import select from "@/mock/select.json";
import chat from "@/mock/chat.json";
import chatRemoved from "@/mock/chat-citation-removed.json";
import concept from "@/mock/concept.json";
import log from "@/mock/log.json";
import sessionNew from "@/mock/session-new.json";

describe("mocks match the backend schemas", () => {
  const cases: [string, unknown][] = [
    ["/api/personas", personas], ["/api/login", login], ["/api/logout", logout], ["/api/whoami", whoami],
    ["/api/bundles", bundles], ["/api/bundles?q=sap", bundlesSearch], ["/api/select", select],
    ["/api/chat", chat], ["/api/chat", chatRemoved], ["/api/concept/portfolio/sap/x", concept],
    ["/api/log", log], ["/api/session/new", sessionNew],
  ];
  it.each(cases)("%s", (path, data) => expect(shapeIssues(path, data)).toEqual([]));
  it("reports drift by field path", () => {
    expect(shapeIssues("/api/whoami", { ...whoami, chat_enabled: "yes" })).toEqual(["chat_enabled"]);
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
