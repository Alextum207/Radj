/** Modes `POST /api/chat` accepts. The send button uses `answer`. The three buttons send an offer layout. */
export const OFFER_MODES = [
  { id: "proposal", label: "Angebot" },
  { id: "proposal_deck", label: "Folien" },
  { id: "proposal_explain", label: "Kurz" },
] as const;

export type OfferMode = "answer" | (typeof OFFER_MODES)[number]["id"];

export function chatBody(question: string, mode: OfferMode, skills?: string[]): Record<string, unknown> {
  const body: Record<string, unknown> = { question, mode };
  if (skills) body["skills"] = skills;
  return body;
}
