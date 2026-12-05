import { useQuery } from "@tanstack/react-query";
import { motion } from "framer-motion";
import { Loader2, UserRound, Sparkles } from "lucide-react";
import { useState } from "react";
import { useSession } from "@/lib/session";
import type { Persona } from "@/api/types";
import { Button } from "@/components/ui/button";
import { Switch } from "@/components/ui/switch";
import { Label } from "@/components/ui/label";
import { SettingsPopover } from "./SettingsPopover";
import { DemoBadge } from "./DemoBadge";
import { BrandLogo } from "./Brand";
import { toast } from "sonner";

export function LoginScreen() {
  const { call, signIn, mock, setMock, epoch } = useSession();
  const [busy, setBusy] = useState<string | null>(null);
  const q = useQuery({
    queryKey: ["personas", mock, epoch],
    queryFn: () => call<{ personas: Persona[] }>("/api/personas"),
    retry: false,
  });

  return (
    <div className="mx-auto flex min-h-screen max-w-5xl flex-col px-6 py-10">
      <div className="mb-14 flex items-center justify-between">
        <div className="flex items-center gap-3">
          <BrandLogo />
          <span className="text-lg font-semibold tracking-tight">3C Knowledge Exchange</span>
          <DemoBadge />
        </div>
        <div className="flex items-center gap-3">
          <Label htmlFor="mock-login" className="text-sm text-muted-foreground">
            Mock
          </Label>
          <Switch id="mock-login" checked={mock} onCheckedChange={setMock} />
          <SettingsPopover />
        </div>
      </div>
      <motion.div
        initial={{ opacity: 0, y: 8 }}
        animate={{ opacity: 1, y: 0 }}
        transition={{ duration: 0.25 }}
      >
        <h1 className="text-4xl font-semibold tracking-tight">Wer bist du?</h1>
        <p className="mt-2 text-muted-foreground">
          Wähle deine Persona, um mit dem Wissensagenten zu arbeiten.
        </p>
      </motion.div>

      <div className="mt-10">
        {q.isPending && (
          <div className="flex items-center gap-2 text-muted-foreground">
            <Loader2 className="size-4 animate-spin" /> Personas werden geladen …
          </div>
        )}
        {q.error && (
          <div className="glass max-w-xl p-6">
            <p className="font-medium">Das Backend ist nicht erreichbar.</p>
            <p className="mt-1 text-sm text-muted-foreground">
              Prüfe die Backend-Adresse im Zahnrad oder nutze die Demo-Daten.
            </p>
            <div className="mt-4 flex gap-2">
              <Button variant="secondary" onClick={() => void q.refetch()}>
                Erneut versuchen
              </Button>
              {!mock && (
                <Button onClick={() => setMock(true)}>
                  <Sparkles className="size-4" /> Demo-Daten nutzen
                </Button>
              )}
            </div>
          </div>
        )}
        {q.data && (
          <div className="grid gap-4 sm:grid-cols-2">
            {q.data.personas.map((p, i) => (
              <motion.button
                key={p.id}
                initial={{ opacity: 0, y: 10 }}
                animate={{ opacity: 1, y: 0 }}
                transition={{ delay: i * 0.05, duration: 0.2 }}
                disabled={!!busy}
                onClick={async () => {
                  setBusy(p.id);
                  try {
                    await signIn(p.id);
                  } catch (e) {
                    toast.error(e instanceof Error ? e.message : "Anmeldung fehlgeschlagen");
                  } finally {
                    setBusy(null);
                  }
                }}
                className="glass group flex items-start gap-4 p-5 text-left transition-all duration-200 hover:border-primary/50 hover:bg-accent disabled:opacity-60"
              >
                <div className="grid size-11 shrink-0 place-items-center rounded-full bg-primary/15 text-primary">
                  {busy === p.id ? (
                    <Loader2 className="size-5 animate-spin" />
                  ) : (
                    <UserRound className="size-5" />
                  )}
                </div>
                <div className="min-w-0">
                  <div className="font-semibold">{p.name}</div>
                  <div className="text-sm text-muted-foreground">{p.role}</div>
                  <div className="mt-2 font-mono text-xs text-muted-foreground">
                    {p.team ?? "ohne Team"}
                  </div>
                </div>
              </motion.button>
            ))}
          </div>
        )}
        <p className="mt-8 text-sm text-muted-foreground">
          Demo-Anmeldung – in Produktion Firmen-SSO
        </p>
      </div>
    </div>
  );
}
