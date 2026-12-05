// Single source for backend address and price. Runtime overrides live in localStorage (settings popover).
export const BASE_URL: string = (import.meta.env["VITE_API_BASE_URL"] as string | undefined) ?? "";
export const PRICE_PER_1M_TOKENS_USD = 3;

const KEY_BASE = "kx.baseUrl";
const KEY_PRICE = "kx.price";
const KEY_MOCK = "kx.mock";

function ls(): Storage | null {
  try {
    return typeof window === "undefined" ? null : window.localStorage;
  } catch {
    return null;
  }
}

export function getBaseUrl(): string {
  return ls()?.getItem(KEY_BASE) ?? BASE_URL;
}
export function setBaseUrl(v: string | null) {
  if (v === null) ls()?.removeItem(KEY_BASE);
  else ls()?.setItem(KEY_BASE, v);
}
export function getPrice(): number {
  const raw = ls()?.getItem(KEY_PRICE);
  const n = raw ? Number(raw) : NaN;
  return Number.isFinite(n) && n >= 0 ? n : PRICE_PER_1M_TOKENS_USD;
}
export function setPrice(v: number | null) {
  if (v === null) ls()?.removeItem(KEY_PRICE);
  else ls()?.setItem(KEY_PRICE, String(v));
}
export function getMockPref(): boolean {
  if (typeof window === "undefined") return false;
  if (new URLSearchParams(window.location.search).get("mock") === "1") return true;
  return ls()?.getItem(KEY_MOCK) === "1";
}
export function setMockPref(v: boolean) {
  ls()?.setItem(KEY_MOCK, v ? "1" : "0");
}
