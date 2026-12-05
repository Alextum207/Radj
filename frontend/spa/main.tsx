// Static single-page entry for the Python backend (served from solution/web/). No router, no SSR.
import { StrictMode } from "react";
import { createRoot } from "react-dom/client";
import { QueryClient, QueryClientProvider } from "@tanstack/react-query";
import { KnowledgeExchangeApp } from "@/components/kx/App";
import { Toaster } from "@/components/ui/sonner";
import "@/styles.css";

const qc = new QueryClient();
const el = document.getElementById("root");
if (el)
  createRoot(el).render(
    <StrictMode>
      <QueryClientProvider client={qc}>
        <KnowledgeExchangeApp />
        <Toaster theme="light" />
      </QueryClientProvider>
    </StrictMode>,
  );
