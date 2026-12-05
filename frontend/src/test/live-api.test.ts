import { describe, expect, it } from "vitest";
import { api, ApiError } from "@/api/client";

const live = process.env["RADJ_LIVE_API"] === "1";

describe.skipIf(!live)("live API through the frontend client", () => {
  it("logs in and surfaces llm_not_configured", async () => {
    localStorage.setItem("kx.baseUrl", "http://127.0.0.1:8000");
    const user = process.env["RADJ_E2E_USER"];
    const password = process.env["RADJ_E2E_PASSWORD"];
    const body = user && password ? { username: user, password } : { persona: "claudia" };
    const login = await api<{ token: string; persona: { id: string } }>({ token: null }, "/api/login", { method: "POST", body });
    expect(login.persona.id.length).toBeGreaterThan(0);
    expect(login.token.length).toBeGreaterThan(0);
    const who = await api<{ persona: { id: string }; chat_enabled: boolean }>({ token: login.token }, "/api/whoami");
    expect(who.persona.id).toBe(login.persona.id);
    try {
      await api({ token: login.token }, "/api/logout", { method: "POST" });
    } catch { /* cookie clear is optional for this check */ }
    try {
      await api({ token: login.token }, "/api/chat", {
        method: "POST",
        body: { question: "ping" },
        timeoutMs: 30_000,
      });
      throw new Error("chat should have failed without an LLM key");
    } catch (e) {
      expect(e).toBeInstanceOf(ApiError);
      const err = e as ApiError;
      expect(err.status).toBe(503);
      expect(err.code).toBe("llm_not_configured");
      expect(err.message).toContain("no LLM key");
    }
  });

  it("shows invalid_credentials for a wrong password", async () => {
    localStorage.setItem("kx.baseUrl", "http://127.0.0.1:8000");
    try {
      await api({ token: null }, "/api/login", { method: "POST", body: { username: "nobody-e2e", password: "wrong-password" } });
      throw new Error("login should have failed");
    } catch (e) {
      expect(e).toBeInstanceOf(ApiError);
      expect(e).toMatchObject({ status: 401, code: "invalid_credentials" });
    }
  });
});
