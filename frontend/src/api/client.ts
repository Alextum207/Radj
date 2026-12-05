import { getBaseUrl } from "@/config";
import { mockApi } from "./mock";
import { checkShape } from "./schemas";

import { ApiError } from "./errors";
export { ApiError };

export interface ApiCtx { token: string | null; mock: boolean }
export interface ApiOpts { method?: "GET" | "POST"; body?: unknown; signal?: AbortSignal; timeoutMs?: number }

/** The single entry point for every backend call. Never logs the token. */
export async function api<T>(ctx: ApiCtx, path: string, opts: ApiOpts = {}): Promise<T> {
  if (ctx.mock) {
    const m = await mockApi<T>(path, opts);
    checkShape(path, m);
    return m;
  }
  const headers: Record<string, string> = { Accept: "application/json" };
  if (opts.body !== undefined) headers["Content-Type"] = "application/json";
  if (ctx.token) headers["Authorization"] = `Bearer ${ctx.token}`;
  const ctrl = new AbortController();
  const onAbort = () => ctrl.abort(opts.signal?.reason);
  opts.signal?.addEventListener("abort", onAbort);
  const timer = opts.timeoutMs ? setTimeout(() => ctrl.abort("timeout"), opts.timeoutMs) : null;
  let res: Response;
  try {
    const init: RequestInit = { method: opts.method ?? "GET", headers, signal: ctrl.signal };
    if (opts.body !== undefined) init.body = JSON.stringify(opts.body);
    res = await fetch(getBaseUrl() + path, init);
  } catch (e) {
    if (ctrl.signal.aborted && ctrl.signal.reason === "timeout") throw new ApiError(0, "timeout", "Zeitüberschreitung");
    if (opts.signal?.aborted) throw new ApiError(0, "aborted", "Abgebrochen");
    throw new ApiError(0, "network", e instanceof Error ? e.message : "Netzwerkfehler");
  } finally {
    if (timer) clearTimeout(timer);
    opts.signal?.removeEventListener("abort", onAbort);
  }
  let data: unknown = null;
  try { data = await res.json(); } catch { /* empty body */ }
  if (!res.ok) {
    const d = (data ?? {}) as { error?: string; message?: string };
    throw new ApiError(res.status, d.error ?? "http_" + res.status, d.message ?? res.statusText);
  }
  checkShape(path, data);
  return data as T;
}
