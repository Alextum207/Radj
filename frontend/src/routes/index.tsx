import { createFileRoute } from "@tanstack/react-router";
import { KnowledgeExchangeApp } from "@/components/kx/App";

export const Route = createFileRoute("/")({
  head: () => ({
    meta: [
      { title: "3C Knowledge Exchange" },
      { name: "description", content: "Wissens-Bundles wählen, Ausschreibung erklären, belegte Antwort und Angebots-One-Pager erhalten." },
      { property: "og:title", content: "3C Knowledge Exchange" },
      { property: "og:description", content: "Belegte Angebote aus Wissens-Bundles – für Bid-Manager von 3C." },
      { property: "og:type", content: "website" },
      { name: "twitter:card", content: "summary_large_image" },
    ],
  }),
  component: Index,
});

function Index() {
  return <KnowledgeExchangeApp />;
}
