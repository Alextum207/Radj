import { createContext, useCallback, useContext, useEffect, useMemo, useState, type ReactNode } from "react";
import { useQueryClient } from "@tanstack/react-query";
import { api, ApiError, type ApiOpts } from "@/api/client";
import type { Persona } from "@/api/types";
import { getMockPref, setMockPref, getPrice } from "@/config";

interface SessionCtx {
  token: string | null;
  persona: Persona | null;
  mock: boolean;
  price: number;
  setPriceState: (n: number) => void;
  setMock: (v: boolean) => void;
  call: <T>(path: string, opts?: ApiOpts) => Promise<T>;
  signIn: (personaId: string) => Promise<void>;
  signOut: () => Promise<void>;
  epoch: number;
}
const Ctx = createContext<SessionCtx | null>(null);

export function SessionProvider({ children }: { children: ReactNode }) {
  const qc = useQueryClient();
  // Token lives only in memory: never in storage, URL or logs.
  const [token, setToken] = useState<string | null>(null);
  const [persona, setPersona] = useState<Persona | null>(null);
  const [mock, setMockState] = useState(false);
  const [price, setPriceState] = useState(3);
  const [epoch, setEpoch] = useState(0);

  useEffect(() => { setMockState(getMockPref()); setPriceState(getPrice()); }, []);

  const clearAll = useCallback(() => {
    setToken(null);
    setPersona(null);
    qc.clear();
    setEpoch((e) => e + 1);
    if (typeof window !== "undefined" && window.location.hash) history.replaceState(null, "", window.location.pathname + window.location.search);
  }, [qc]);

  const call = useCallback(async <T,>(path: string, opts?: ApiOpts) => {
    try {
      return await api<T>({ token, mock }, path, opts);
    } catch (e) {
      if (e instanceof ApiError && e.status === 401 && !path.startsWith("/api/log")) clearAll();
      else if (e instanceof ApiError && e.status === 401) clearAll();
      throw e;
    }
  }, [token, mock, clearAll]);

  const signIn = useCallback(async (pid: string) => {
    const r = await api<{ token: string; persona: Persona }>({ token: null, mock }, "/api/login", { method: "POST", body: { persona: pid } });
    qc.clear();
    setToken(r.token);
    setPersona(r.persona);
  }, [mock, qc]);

  const signOut = useCallback(async () => {
    try { await api({ token, mock }, "/api/logout", { method: "POST" }); } catch { /* ignore */ }
    clearAll();
  }, [token, mock, clearAll]);

  const setMock = useCallback((v: boolean) => {
    setMockPref(v);
    setMockState(v);
    clearAll();
  }, [clearAll]);

  const value = useMemo(() => ({ token, persona, mock, price, setPriceState, setMock, call, signIn, signOut, epoch }),
    [token, persona, mock, price, setMock, call, signIn, signOut, epoch]);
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
