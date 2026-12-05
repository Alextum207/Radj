import { useEffect, useState } from "react";
import { TooltipProvider } from "@/components/ui/tooltip";
import { SessionProvider, useSession } from "@/lib/session";
import { LoginScreen } from "./LoginScreen";
import { Workspace } from "./Workspace";

function Inner() {
  const { persona, epoch } = useSession();
  const [ready, setReady] = useState(false);
  useEffect(() => setReady(true), []);
  if (!ready) return null;
  return persona ? <Workspace key={`${epoch}-${persona.id}`} /> : <LoginScreen />;
}

export function KnowledgeExchangeApp() {
  return (
    <SessionProvider>
      <TooltipProvider delayDuration={200}><Inner /></TooltipProvider>
    </SessionProvider>
  );
}
