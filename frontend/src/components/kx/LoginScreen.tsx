import { useQuery } from "@tanstack/react-query";
import { AnimatePresence, motion } from "framer-motion";
import { Loader2, LogIn } from "lucide-react";
import { useLayoutEffect, useRef, useState } from "react";
import { BreadBuddy } from "./BreadBuddy";
import { useSession } from "@/lib/session";
import { ApiError } from "@/api/client";
import type { Persona } from "@/api/types";
import { Button } from "@/components/ui/button";
import { Label } from "@/components/ui/label";
import { Input } from "@/components/ui/input";
import { SettingsPopover } from "./SettingsPopover";
import { BrandLogo } from "./Brand";

export function LoginScreen() {
  const { call, signIn, signInPassword, epoch } = useSession();
  const [busy, setBusy] = useState<string | null>(null);
  const [username, setUsername] = useState("");
  const [password, setPassword] = useState("");
  const [error, setError] = useState<string | null>(null);
  const [field, setField] = useState<"user" | "pass" | null>(null);
  const [buddyTop, setBuddyTop] = useState(0);
  const cardRef = useRef<HTMLDivElement>(null);
  const userRef = useRef<HTMLDivElement>(null);
  const passRef = useRef<HTMLDivElement>(null);
  useLayoutEffect(() => {
    const el = field === "pass" ? passRef.current : field === "user" ? userRef.current : null;
    const card = cardRef.current;
    if (!el || !card) return;
    const a = el.getBoundingClientRect();
    const c = card.getBoundingClientRect();
    setBuddyTop(a.top - c.top + a.height / 2 - 60);
  }, [field]);
  const q = useQuery({
    queryKey: ["personas", epoch],
    queryFn: () => call<{ personas: Persona[] }>("/api/personas"),
    retry: false,
  });

  return (
    <div className="relative min-h-screen overflow-hidden bg-[oklch(0.955_0.006_80)]">
      <div
        aria-hidden
        className="pointer-events-none absolute inset-x-0 top-0 h-[560px]"
        style={{
          background:
            "radial-gradient(ellipse 45% 70% at 50% 0%, oklch(0.9 0.08 75 / 0.75), transparent 70%), radial-gradient(ellipse 25% 45% at 50% 0%, oklch(0.97 0.05 85 / 0.9), transparent 70%)",
        }}
      />
    <div className="relative mx-auto flex min-h-screen max-w-5xl flex-col px-6 py-10">
      <div className="mb-14 flex items-center justify-between">
        <div />
        <SettingsPopover />
      </div>
      <motion.div
        initial={{ opacity: 0, y: 8 }}
        animate={{ opacity: 1, y: 0 }}
        transition={{ duration: 0.25 }}
        className="relative mx-auto mt-6 w-full max-w-[440px]"
      >
        <div aria-hidden className="absolute -inset-x-6 -top-6 bottom-[72px] rounded-[28px] border border-white/70 bg-white/35 shadow-sm" />
        <div aria-hidden className="absolute -inset-x-3 -top-3 bottom-[58px] rounded-[24px] border border-white/80 bg-white/50" />
        <div ref={cardRef} className="relative rounded-[20px] border border-white bg-white/85 px-9 pb-9 pt-10 text-center shadow-[0_30px_60px_-25px_oklch(0.45_0.06_70/0.35)] backdrop-blur-xl">
          <AnimatePresence>
            {field && (
              <motion.div
                key="buddy"
                className="pointer-events-none absolute left-full ml-4 hidden md:block"
                initial={{ opacity: 0, scale: 0.4, x: -24, top: buddyTop }}
                animate={{ opacity: 1, scale: 1, x: 0, top: buddyTop }}
                exit={{ opacity: 0, scale: 0.5, x: -16 }}
                transition={{ type: "spring", stiffness: 260, damping: 20 }}
              >
                <BreadBuddy closed={field === "pass"} />
              </motion.div>
            )}
          </AnimatePresence>
          <div className="flex flex-col items-center gap-2">
            <BrandLogo />
            <span className="text-sm font-semibold tracking-tight">3C Knowledge Exchange</span>
          </div>
          <h1 className="mt-6 text-2xl font-medium tracking-tight">Willkommen zurück</h1>
          <p className="mx-auto mt-2 max-w-xs text-sm text-muted-foreground">
            Gib Benutzername und Passwort ein, um zu deinen Bundles zu gelangen.
          </p>
          {q.error && (
            <div className="mt-6 rounded-lg border p-4 text-sm">
              <p className="font-medium">Das Backend ist nicht erreichbar.</p>
              <div className="mt-3">
                <Button size="sm" variant="secondary" onClick={() => void q.refetch()}>
                  Erneut versuchen
                </Button>
              </div>
            </div>
          )}
          <form
            className="mt-7 space-y-3 text-left"
            onSubmit={async (e) => {
              e.preventDefault();
              setError(null);
              const u = username.trim();
              if (!u || !password) {
                setError("Bitte Benutzername und Passwort eingeben.");
                return;
              }
              setBusy("password");
              try {
                await signInPassword(u, password);
              } catch (err) {
                const text = err instanceof ApiError
                  ? (err.message && err.message !== err.code ? `${err.message} (${err.code})` : err.code)
                  : "Anmeldung fehlgeschlagen";
                setError(text);
              } finally {
                setBusy(null);
              }
            }}
          >
            <div ref={userRef} className="space-y-1">
              <Label htmlFor="login-user" className="pl-1 text-xs text-muted-foreground">Benutzername</Label>
              <Input
                className="h-11 rounded-xl border-transparent bg-muted/70 shadow-none transition-colors focus-visible:bg-white"
                id="login-user"
                autoComplete="username"
                value={username}
                onChange={(e) => setUsername(e.target.value)}
                onFocus={() => setField("user")}
                onBlur={() => setField(null)}
                placeholder="benutzername"
              />
            </div>
            <div ref={passRef} className="space-y-1">
              <Label htmlFor="login-pass" className="pl-1 text-xs text-muted-foreground">Passwort</Label>
              <Input
                className="h-11 rounded-xl border-transparent bg-muted/70 shadow-none transition-colors focus-visible:bg-white"
                id="login-pass"
                type="password"
                autoComplete="current-password"
                value={password}
                onChange={(e) => setPassword(e.target.value)}
                onFocus={() => setField("pass")}
                onBlur={() => setField(null)}
              />
            </div>
            {error && <p className="text-sm text-destructive">{error}</p>}
            <Button type="submit" className="mt-3 h-11 w-full rounded-xl" disabled={!!busy}>
              {busy === "password" ? <Loader2 className="size-4 animate-spin" /> : <LogIn className="size-4" />}
              Anmelden
            </Button>
          </form>
          {q.data && (
            <div className="mt-6 space-y-2 text-left">
              <p className="text-xs text-muted-foreground">Oder eine Demo-Persona, wenn der Server das erlaubt</p>
              {q.data.personas.map((p) => (
                <button
                  key={p.id}
                  type="button"
                  disabled={!!busy}
                  onClick={async () => {
                    setBusy(p.id);
                    setError(null);
                    try {
                      await signIn(p.id);
                    } catch (err) {
                      const text = err instanceof ApiError
                        ? (err.message && err.message !== err.code ? `${err.message} (${err.code})` : err.code)
                        : "Anmeldung fehlgeschlagen";
                      setError(text);
                    } finally {
                      setBusy(null);
                    }
                  }}
                  className="flex w-full flex-col rounded-xl bg-muted/70 px-3 py-2 text-left hover:bg-muted disabled:opacity-60"
                >
                  <span className="text-sm font-medium">{p.name}</span>
                  <span className="text-xs text-muted-foreground">{p.role} · {p.team ?? "ohne Team"}</span>
                </button>
              ))}
            </div>
          )}
        </div>
        <p className="mt-6 text-center text-sm text-muted-foreground">
          Anmeldung über den Server. In Produktion Firmen-SSO
        </p>
      </motion.div>
    </div>
    </div>
  );
}
