import { createContext, useCallback, useContext, useEffect, useMemo, useState, type ReactNode } from "react";
import { useQueryClient } from "@tanstack/react-query";
import { api, ApiError, type ApiOpts } from "@/api/client";
import type { Persona } from "@/api/types";

interface SessionCtx {
  token: string | null;
  persona: Persona | null;
  call: <T>(path: string, opts?: ApiOpts) => Promise<T>;
  signIn: (personaId: string) => Promise<void>;
  signInPassword: (username: string, password: string) => Promise<void>;
  signOut: () => Promise<void>;
  epoch: number;
}
const Ctx = createContext<SessionCtx | null>(null);

export function SessionProvider({ children }: { children: ReactNode }) {
  const qc = useQueryClient();
  // Token lives only in memory: never in storage, URL or logs.
  const [token, setToken] = useState<string | null>(null);
  const [persona, setPersona] = useState<Persona | null>(null);
  const [epoch, setEpoch] = useState(0);

  const clearAll = useCallback(() => {
    setToken(null);
    setPersona(null);
    qc.clear();
    setEpoch((e) => e + 1);
    if (typeof window !== "undefined" && window.location.hash) history.replaceState(null, "", window.location.pathname + window.location.search);
  }, [qc]);

  const call = useCallback(async <T,>(path: string, opts?: ApiOpts) => {
    try {
      return await api<T>({ token }, path, opts);
    } catch (e) {
      if (e instanceof ApiError && e.status === 401 && token) clearAll();
      throw e;
    }
  }, [token, clearAll]);

  const finishLogin = useCallback(async (body: { persona: string } | { username: string; password: string }) => {
    const r = await api<{ token: string; persona: Persona }>({ token: null }, "/api/login", { method: "POST", body });
    qc.clear();
    setToken(r.token);
    setPersona(r.persona);
  }, [qc]);

  const signIn = useCallback(async (pid: string) => {
    await finishLogin({ persona: pid });
  }, [finishLogin]);

  const signInPassword = useCallback(async (username: string, password: string) => {
    await finishLogin({ username, password });
  }, [finishLogin]);

  const signOut = useCallback(async () => {
    try { await api({ token }, "/api/logout", { method: "POST" }); } catch { /* ignore */ }
    clearAll();
  }, [token, clearAll]);

  const value = useMemo(() => ({ token, persona, call, signIn, signInPassword, signOut, epoch }),
    [token, persona, call, signIn, signInPassword, signOut, epoch]);
  return <Ctx.Provider value={value}>{children}</Ctx.Provider>;
}

export function useSession() {
  const c = useContext(Ctx);
  if (!c) throw new Error("SessionProvider missing");
  return c;
}

export function useHash(): [string, (h: string) => void] {
  const [hash, setHash] = useState("");
  useEffect(() => {
    const on = () => setHash(window.location.hash.replace(/^#/, ""));
    on();
    window.addEventListener("hashchange", on);
    return () => window.removeEventListener("hashchange", on);
  }, []);
  const set = useCallback((h: string) => {
    const url = window.location.pathname + window.location.search + (h ? "#" + h : "");
    history.pushState(null, "", url);
    setHash(h);
  }, []);
  return [hash, set];
}
