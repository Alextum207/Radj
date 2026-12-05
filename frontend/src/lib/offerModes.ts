/** Modes `POST /api/chat` accepts today: `answer` (short chat) and `proposal` (bid template in `answer`).
 * `proposal_deck` and `proposal_explain` are not sent: this server returns 400 for any other mode.
 */
export const OFFER_MODES = [
  { id: "answer", label: "Chat" },
  { id: "proposal", label: "Angebot" },
] as const;

export type OfferMode = (typeof OFFER_MODES)[number]["id"];

export function chatBody(question: string, mode: OfferMode, skills?: string[]): Record<string, unknown> {
  const body: Record<string, unknown> = { question, mode };
  if (skills) body["skills"] = skills;
  return body;
}
