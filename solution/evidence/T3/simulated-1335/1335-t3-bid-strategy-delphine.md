# T3 run: bid-strategy as Delphine (Ferrostahl account team)

- Time: 05.12.2026 ~13:35 (Europe/Berlin)
- Prompt: "What are our USPs for the Ferrostahl RfP, and what should be our strategy?" (challenge/README.md, T3 demo prompt)
- Persona: delphine (token from policy.yaml, used only in local MCP calls)
- How run: **SIMULATED** - no OpenRouter key on the box, so no OpenCode/LLM run. Thomas Shelby (executor) followed the new `bid-strategy/SKILL.md` steps by hand, calling the real MCP tools on a local server (whoami, list_bundles, select_bundles, browse, search, read_concept). Every fact below was read through those tool calls in this session.
- Model: executor bot's own model (no external LLM)
- Bundles selected (select_bundles): account/ferrostahl, portfolio/sap, portfolio/cloud, portfolio/ai, portfolio/operations, portfolio/commercial-models
- Used: yes (T3 evidence candidate; to be re-run end-to-end once the OpenRouter key is set)

---

## 1. Situation
[Documented] Ferrostahl is a family-owned steel and metals group from Stuttgart (EUR 9.6bn revenue FY2025, about 29,500 employees, 52 sites) producing just-in-time for automotive OEMs `account/ferrostahl/profile/company-profile`. 3C won the 2026 re-tender; cut-over from the previous provider is planned for early 2027 `account/ferrostahl/relationship/relationship-history`. The first Oracle→HANA attempt failed: of 40 CDS views about 20 work, about 20 do not, no tests, no documentation, and only one person knows which views work `account/ferrostahl/risks/hana-migration-status-and-cds-views` (internal only). 3C's current fixed-price HANA migration is red and loss-making because the bid assumed the documentation was right `account/ferrostahl/projects/sap-hana-migration` (internal only). The transition has "no Plan B" and the managing director will intervene if it fails `account/ferrostahl/risks/transition-outcome` (internal only).
[Recommendation] The RfP is the customer's answer to exactly this: it wants a verified baseline (R1), money at risk (R7) and no change requests for bad documentation (R6). Our strategy: turn our own red project into the proof point - baseline first, then commit.

## 2. Recommended offer
| Order | 3C item | Owner | Maturity | Why needed | Depends on | Sources |
|---|---|---|---|---|---|---|
| 1 | 3C.CleanCore – Clean Core & BTP Extensions (custom code analysis part) | Franziska Lechner | 8/10 | R1: classify CDS views / custom objects with usage data (retire, keep, remediate, move) | system access after DPA (R8) | `portfolio/sap/items/clean-core`, `portfolio/sap/references/clean-core-chemicals-custom-code-reduction` |
| 2 | 3C.RISEPath – S/4HANA & RISE Transformation (readiness, automated testing, cutover rehearsals, stabilization) | Emeka Oyelaran | 10/10 | R2/R3/R11 cut-over method, test automation, Lot C path to S/4HANA | baseline from step 1 | `portfolio/sap/items/rise-path`, `portfolio/sap/overview/portfolio-team` |
| 3 | 3C.KnowledgeCore – Grounded Enterprise Assistants | Sofía Castellanos | 8/10 | R5: searchable, cited knowledge base of findings and decisions | content from steps 1-2 | `portfolio/ai/items/knowledge-core` |
| 4 | 3C.TrustLayer – AI Governance & Assurance | Margaux Delacroix | 7/10 | R9: governance of AI use, human sign-off | AI use in steps 1-3 | `portfolio/ai/items/trust-layer` |
| 5 | 3C.AppRun – Application Management Services | Vikram Choudhary | 10/10 | Lot B run, incl. SAP Basis Lead role, hypercare handover | go-live + hypercare exit | `portfolio/operations/items/app-run`, `portfolio/operations/items/app-run-service-levels` |
| Commercial | 3C.FixedScope (Lot A) | Oliver Brennan | 10/10 | R6 fixed price with milestones | signed scope baseline + system inventory (prerequisite) | `portfolio/commercial-models/items/fixed-scope` |
| Commercial | 3C.OutcomeShare (at-risk share) | Felix Ostermann | 5/10 | R7 fee at risk | baseline + Legal/Finance sign-off | `portfolio/commercial-models/items/outcome-share`, `portfolio/commercial-models/items/outcome-share-contract-mechanics` |

## 3. Operating and commercial model per phase
- Phase 0 Baseline (R1) → [Recommendation] FixedScope milestone "verified baseline"; the one re-baselining gate of R6 sits here. [Documented] FixedScope prerequisite for RISEPath is "signed-off scope baseline and system inventory" `portfolio/commercial-models/items/fixed-scope`.
- Phase 1 Completion + cut-over (Lot A) → FixedScope, blended EUR 650–1,050/day plus 8–15% risk contingency `portfolio/commercial-models/items/fixed-scope`; at-risk share per OutcomeShare band 15–30% of fees `portfolio/commercial-models/items/outcome-share` → R7's 20% is inside the band.
- Phase 2 Run (Lot B) → AppRun service contract `portfolio/operations/items/app-run`; [Recommendation] OutcomeShare for availability-linked fees only after its 6-month stabilization and with 12+ months ticket data `portfolio/commercial-models/items/outcome-share-contract-mechanics`, `portfolio/commercial-models/items/outcome-share`.
- Approvals [Documented] `portfolio/commercial-models/overview/commercial-principles`: Deal Desk reviews every offer > EUR 1m and every band deviation; Deal Desk lead up to EUR 5m, Commercial Board up to EUR 25m, ExCo above; outcome baselines and liability caps need Legal + Finance sign-off.

## 4. USPs
1. Incumbent-insider on day one: we already run the transition, PI/PO takeover and SEQ-Master stabilisation `account/ferrostahl/relationship/relationship-history` - the competing bidder does not know the real CDS-view state.
2. Proven at scale: 3C.RISEPath maturity 10/10, more than 180 S/4HANA transformations since 2019, rehearsed cutover method `portfolio/sap/items/rise-path`.
3. Evidence-based code triage: CleanCore classified custom objects with usage data and cut a regression cycle from 14 to 5 weeks `portfolio/sap/references/clean-core-chemicals-custom-code-reduction`.
4. Three full dress rehearsals done before in a regulated brownfield conversion `portfolio/sap/references/rise-path-pharma-validated-conversion` (R3 asks for at least 3).
5. Knowledge that stays: KnowledgeCore answers with source citations and permission-aware retrieval, 60+ rollouts `portfolio/ai/items/knowledge-core`.

## 5. Strategy / win themes
- [Recommendation] "Proof before promise": deliver R1 as a paid, evidence-backed milestone within 15 working days, then fix the price of the rest at that gate (uses R6's single re-baselining gate). This answers the customer's bad experience with documentation that described an intended, not a verified, state (RfP §1; `account/ferrostahl/risks/hana-migration-status-and-cds-views`).
- [Recommendation] Bold commitment on R4 + R3 rehearsals (0 lost IDocs in rehearsals, fallback tested) with 20% of Lot A fee at risk - inside OutcomeShare band, needs Legal/Finance sign-off.
- [Recommendation] Name knowledge holders explicitly (R5) - the single biggest transition risk per the customer's IT leader `account/ferrostahl/risks/knowledge-holder-availability` (internal only).

## 6. Target vs. capability
| Target | Customer value | Documented 3C value | Source | Verdict |
|---|---|---|---|---|
| R3 downtime | ≤ 4 h | "weekend-length downtime"; reference "under 40 hours per wave" | `portfolio/sap/items/rise-path`, `portfolio/sap/references/rise-path-automotive-global-template` | deviation / stretch (note: those are ECC→S/4 conversions, Lot A is a DB migration - no DB-only downtime value documented) |
| R3 rehearsals | ≥ 3 | three full dress rehearsals in reference | `portfolio/sap/references/rise-path-pharma-validated-conversion` | commit |
| R10 P1 response | 15 min | 15 min | `portfolio/operations/items/app-run-service-levels` | commit |
| R10 P1 restore | 2 h | 4 h | `portfolio/operations/items/app-run-service-levels` | deviation |
| R10 availability | 99.95 % | 99.9 % (AppRun); 99.95 % only for ManagedCloud infrastructure | `portfolio/operations/items/app-run-service-levels`, `portfolio/operations/items/managed-cloud-service-levels` | stretch with approval |
| R7 fee at risk | ≥ 20 % of Lot A | 15–30 % at risk | `portfolio/commercial-models/items/outcome-share` | commit with Legal/Finance sign-off |
| Existing SLA baseline | — | 99.5 %, P1 response 30 min in current SLA | `account/ferrostahl/requirements/service-level-agreement` | RfP raises the bar vs. today |

## 7. Watch-outs
- OutcomeShare maturity 5/10 and its mechanics assume a 3–5-year term with 6-month stabilization and 12–24 months baseline data `portfolio/commercial-models/items/outcome-share-contract-mechanics` - fits Lot B better than a one-off cut-over; for Lot A the at-risk share is a non-standard term.
- No portfolio item documents a pure Oracle→HANA database migration; RISEPath targets ECC→S/4HANA `portfolio/sap/items/rise-path`.
- Our own HANA project is red, -4.0 % margin `account/ferrostahl/projects/sap-hana-migration` (internal only): the new fixed price must not inherit the old assumption.
- Knowledge holder access is limited `account/ferrostahl/projects/knowledge-transfer-programme` (internal only).
- TISAX label risk from open network segmentation finding `account/ferrostahl/risks/tisax-label-status` (internal only) - R8 must be proven before data access.

## 8. Documented vs. recommended
Documented: item metadata, service levels, bands, approval tiers, references, account facts cited above. Recommended: the phase order, baseline-first gate, the choice of R4/R3 for the bold commitment, OutcomeShare only for the at-risk share.

## 9. Gaps and access limits
- No documented service level for 2 h P1 restore or 99.95 % application availability in 3C.AppRun → would need operations portfolio owner input.
- No documented DB-only cut-over downtime → SAP portfolio (RISEPath owner) should confirm.
- No access limits for this persona on the selected bundles (`whoami`: full access to account/ferrostahl and all portfolios).
