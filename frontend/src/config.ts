// Backend address. Set VITE_API_BASE_URL in frontend/.env (see .env.example). A saved value in localStorage overrides it.
export const BASE_URL: string = (import.meta.env["VITE_API_BASE_URL"] as string | undefined) ?? "";

const KEY_BASE = "kx.baseUrl";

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
