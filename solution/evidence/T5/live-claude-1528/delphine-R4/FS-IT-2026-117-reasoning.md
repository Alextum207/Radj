# Reasoning log - RfP FS-IT-2026-117 (Ferrostahl, SAP Core Completion)

Internal working record of the Bid Manager. Cites concept IDs as returned by the tools in this session. Claim numbers C<n> refer to `FS-IT-2026-117-C-source-map.md`.

## 1. Context and how the work was done

- `whoami`: Delphine Achterberg, Bid Manager, Ferrostahl account team. Initially selected: `portfolio/cloud`, `portfolio/sap`, `account/ferrostahl`. Full access to `account/ferrostahl` (own account team).
- RfP read in full: `rfp/ferrostahl-rfp.md` (the only file in `rfp/`; the directory listing was read first). The file name is not guessed.
- Bundle selection: the user's request said: "If you propose bundles, yes, select the proposed bundles." That is the explicit consent. After `find_bundles` and searches I proposed and added `portfolio/operations`, `portfolio/commercial-models`, `portfolio/ai` with one `select_bundles` call (mode add). Result of the call: selected = `portfolio/cloud`, `portfolio/sap`, `account/ferrostahl`, `portfolio/operations`, `portfolio/commercial-models`, `portfolio/ai`. No other change was made.
- Not selected, deliberately: `account/alutech` (competitor's account team, only non-confidential content, not needed), `portfolio/web` (storefronts and commerce, no link to this RfP), `portfolio/robotics` (not relevant).
- Tool limits met: an attempt to read `docs/context.md` of the team repo was refused by the workspace read rule; the bid does not depend on it, but any decision recorded there is **not reflected** in this bid. I cannot post to the team issue (no shell tool). No tool call to the `threec` tools failed.

## 2. Requirement list (as printed in the RfP)

| ID | Requirement | Measurable target | Source |
|---|---|---|---|
| R1 | Verified baseline | all 40 CDS views, at least 95% of in-scope custom objects, classified works/repair/rebuild/retire with reproducible automated evidence, within 15 working days of kick-off | `rfp/ferrostahl-rfp.md#R1` |
| R2 | No silent regressions | automated regression for order processing, picking, shipping, MRP, invoice verification, payment run; at least 90% of critical process variants; results visible at all times | `rfp/ferrostahl-rfp.md#R2` |
| R3 | Cut-over | downtime at most 4 h; fallback to Oracle within 2 h; at least 3 full dress rehearsals | `rfp/ferrostahl-rfp.md#R3` |
| R4 | Do not touch what works | SEQ-Master interface and OEM IDoc flows stable; 0 lost or duplicated IDocs; 0 interface-caused line stops | `rfp/ferrostahl-rfp.md#R4` |
| R5 | Knowledge continuity | at least 2 named people per critical area by month 3; knowledge base handed over at exit | `rfp/ferrostahl-rfp.md#R5` |
| R6 | Price certainty | binding fixed price Lot A; evidence-tied milestones; one re-baselining gate; cap per lot; corridor up front; no change requests for deficiencies in existing documentation | `rfp/ferrostahl-rfp.md#R6` |
| R7 | Skin in the game | at least 20% of the Lot A fee at risk on R1, R3, R4 | `rfp/ferrostahl-rfp.md#R7` |
| R8 | Security and data protection | agreement before data access; TISAX-conform access; no production data in public AI services; evidence of controls before first access | `rfp/ferrostahl-rfp.md#R8` |
| R9 | Smart delivery | AI/automation stated; no experiments on production; human sign-off; productivity gain stated and evidenced | `rfp/ferrostahl-rfp.md#R9` |
| R10 | Run quality (Lot B) | 24/7; P1 response 15 min; restore 2 h; availability at least 99.95% per month | `rfp/ferrostahl-rfp.md#R10` |
| R11 | Timeline | production on HANA by 2027-06-30; hypercare until 2027-09-30; no collision with provider cut-over (early 2027) | `rfp/ferrostahl-rfp.md#R11` |

Response sections requested (in order): executive summary, Bold Commitment, approach per lot, compliance matrix, team and knowledge concept, at least three verifiable references, commercial proposal and deviation table, risk register of five (`rfp/ferrostahl-rfp.md#5-response`). Evaluation weights: 30 / 25 / 20 / 15 / 10 (`#6-evaluation`). Commercial: price per lot by phase and milestone, day rates and location mix, contract model and why, payment terms and indexation per existing framework agreement, deviation table (`#4-commercial-requirements`). Scope: Lot A and B mandatory, Lot C optional but scored; SEQ-Master and OEM integration are dependencies (`#2-scope`). Deadlines: response 2026-12-18 12:00 CET; question period ended 2026-12-04 (today in this environment: 2026-12-05), decision before the Q1 2027 milestone review (`#header`).

## 3. Bundles used and why

| Bundle | Why | Main concepts used |
|---|---|---|
| `account/ferrostahl` | Customer context beyond the RfP; account team; commercial terms; history | `account/ferrostahl/projects/sap-hana-migration`, `account/ferrostahl/risks/hana-migration-status-and-cds-views`, `account/ferrostahl/commercial/commercial-terms`, `account/ferrostahl/initiatives/initiatives-assessment`, `account/ferrostahl/systems/sap-erp`, `account/ferrostahl/relationship/account-team` and others in C |
| `portfolio/sap` | What 3C sells for migration, custom code, cut-over; SAP references | `portfolio/sap/items/rise-path`, `portfolio/sap/items/clean-core`, references |
| `portfolio/operations` (added with consent) | Lot B run model and service levels, operations references | `portfolio/operations/items/app-run`, `portfolio/operations/items/app-run-service-levels`, `portfolio/operations/items/managed-cloud-service-levels` |
| `portfolio/commercial-models` (added with consent) | Contract models, at-risk mechanics, approval tiers, fixed-price references | `portfolio/commercial-models/items/fixed-scope`, `portfolio/commercial-models/items/outcome-share`, `portfolio/commercial-models/overview/commercial-principles` |
| `portfolio/ai` (added with consent) | R9: governance of AI use in delivery | `portfolio/ai/items/trust-layer`, `portfolio/ai/blueprints/evaluation-harness` |
| `portfolio/cloud` (already selected) | Searched for HANA hosting or migration items; `portfolio/cloud/items/migration-factory` and `portfolio/cloud/items/landing-zone` appeared in a search result, but where HANA will be hosted is not documented, so no cloud item is used in the answer | none cited |

Six bundles were selected at the end; five contribute cited facts.

## 4. Searches made (summary)

- Context: HANA migration Oracle; CDS views; SEQ-Master IDoc; TISAX; LogiCore; "RfP FS-IT-2026-117".
- Portfolio: SAP HANA migration service item; SAP managed operations Basis SLA; outcome-based fixed price at risk share; approval rules deal size tier; AI test automation regression SAP; AI governance human sign-off.
- Evidence: SAP reference HANA migration; steel/automotive references; framework agreement payment indexation; Ferrostahl commercial context budget price; knowledge continuity; cut-over hypercare rehearsal.
- Gaps: 99.95% availability; P1 restore 2 hours; Oracle to HANA database migration downtime; SAP Basis operations mission critical; regression test automation SAP business processes; operations reference SAP application management; SLA deviation approval; knowledge base handover; approval rule offering owner sign-off; non-standard terms Legal and Finance; Fiori key user applications; data protection and public AI.
- Results: no item or reference in the selected bundles is a pure Oracle-to-HANA database migration; no documented downtime figure for such a migration; no SLA variant of SAP application management at 2 h restore or 99.95%; no approval rule for SLA stretch.

## 5. Side-by-side: customer target against best documented value, and position

| Req. | Customer target (unit) | Best documented value (unit, source) | Position | Why |
|---|---|---|---|---|
| R1 | 15 working days; 100% of 40 CDS views; at least 95% of custom objects | Every custom object of a 38,000-object estate classified by usage (`portfolio/sap/references/clean-core-chemicals-custom-code-reduction`); more than 1.2 million objects analysed (`portfolio/sap/items/clean-core`); duration in working days for any estate: not documented | partly met | Method backed, duration and CDS-view analysis not backed |
| R2 | at least 90% of critical process variants (%); six processes | Coverage percentage: not documented; automated regression tests and electronic evidence per test cycle documented (`portfolio/sap/references/rise-path-pharma-validated-conversion`, `portfolio/sap/references/rise-path-retail-bluefield-waves`, `portfolio/sap/items/rise-path`) | partly met | Capability yes, 90% figure no |
| R3 | at most 4 h downtime; fallback 2 h; at least 3 rehearsals (count) | Rehearsals: 3 full dress rehearsals (`portfolio/sap/references/rise-path-pharma-validated-conversion`) = meets; downtime: under 40 h per wave (`portfolio/sap/references/rise-path-automotive-global-template`), under 30 h per wave (`portfolio/sap/references/rise-path-retail-bluefield-waves`), weekend-length outage (`portfolio/sap/items/rise-path-use-cases`) for S/4HANA conversion waves = different scope and unit basis (per wave), not 4 h; fallback time: not documented | partly met | Only rehearsal count backed; downtime not met by any documented value |
| R4 | 0 lost or duplicated IDocs; 0 line stops (count) | Interface incidents down 52% (`portfolio/operations/references/app-run-pharma-order-to-cash-support`) - a reduction in %, not a count of zero | partly met | Different metric |
| R5 | 2 named people per area (count) by month 3; knowledge base at exit | Knowledge base and playbook (`portfolio/operations/references/app-run-chemicals-sap-ams`), shared knowledge base for 60 applications (`portfolio/operations/references/app-run-pharma-order-to-cash-support`); staffing counts: not documented | partly met | Capability yes, named staffing not documented |
| R6 | binding fixed price, one gate, cap | Fixed price on milestones with acceptance criteria; final cost within 1.5% of fixed price and change requests below 5% of contract value in the automotive reference (`portfolio/commercial-models/items/fixed-scope`, `portfolio/commercial-models/references/fixed-scope-automotive-erp-migration`); prerequisite: signed-off scope baseline and system inventory; the standard has a change-request procedure | partly met | Model exists; the single gate and the waiver are non-standard and need the baseline first |
| R7 | at least 20% of the Lot A fee at risk | OutcomeShare indicative 15-30% of fees at risk (`portfolio/commercial-models/items/outcome-share`); mechanics: 3 to 5 year term, six-month stabilisation, 12-24 months of data (`portfolio/commercial-models/items/outcome-share-contract-mechanics`) | partly met | Percentage inside the band, mechanics do not fit a project |
| R8 | agreement before access; evidence of controls before first access | Agreement and demonstrable measures required (`account/ferrostahl/processes/data-processing-agreement`, `account/ferrostahl/processes/toms-review`); content of 3C's controls evidence: not documented | partly met | Obligation known, evidence pack not documented |
| R9 | gain stated and evidenced (% or weeks); governance | Regression cycle 14 to 5 weeks (`portfolio/sap/references/clean-core-chemicals-custom-code-reduction`); validation effort down 30% (`portfolio/sap/references/rise-path-pharma-validated-conversion`) - other customers, other metrics; governance: named sign-off, release gates (`portfolio/ai/items/trust-layer`, `portfolio/ai/blueprints/evaluation-harness`) | partly met | Governance backed; gain for LogiCore not documented |
| R10 | P1 response 15 min; restore 2 h; availability 99.95% per month; 24/7 | AppRun: P1 response 15 min (= meets), restore 4 h (misses), availability 99.9% per month (misses), 24/7 for P1 only (`portfolio/operations/items/app-run-service-levels`); ManagedCloud 99.95% but P1 restore 4 h and cloud operations, a different service class (`portfolio/operations/items/managed-cloud-service-levels`) | partly met | Response and P1 coverage met; restore and availability not met |
| R11 | production by 2027-06-30; hypercare until 2027-09-30 | Post-go-live stabilisation with exit criteria (`portfolio/sap/items/rise-path`); a date commitment for this estate: not documented | partly met | Structure backed, dates depend on baseline |

No requirement is positioned "met" at requirement level because for each one a sub-target is not backed by a documented value. Where sub-targets are met, A names them (R3 rehearsals, R10 response and 24/7 P1).

## 6. How each requirement led to the chosen items

- **Core engine (Lot A):** 3C.RISEPath for method, cut-over rehearsals and test automation; 3C.CleanCore for the usage-based classification of custom objects (it classifies into retire, keep, remediate, move, mapped to the RfP's works / repair / rebuild / retire); 3C.FixedScope for milestone-based fixed price; 3C.TrustLayer and the Evaluation Harness for R9 governance. RISEPath is an ECC-to-S/4HANA item, not a database migration item; A states that scope gap on the reference slide.
- **Lot B:** 3C.AppRun, because the SAP portfolio excludes long-term run (`portfolio/sap/overview/portfolio-overview`) and operations start at go-live (`portfolio/operations/overview/portfolio-overview`). Availability-linked element from 3C.OutcomeShare, with the prerequisite of 12 months of ticket data not yet met, so it starts after a baseline.
- **Lot C:** RISEPath readiness assessment and custom code analysis ending in a path recommendation; CleanCore for custom code handling; time and materials because the item lists T&M for exploratory assessments.
- **Beyond-the-RfP knowledge used to shape the approach** (only the non-confidential form is in A): the existing documentation does not reflect the real state of the CDS views (`account/ferrostahl/risks/hana-migration-status-and-cds-views`) led to baseline-first and a price lock at G1; procurement's need for a cost guarantee (`account/ferrostahl/initiatives/initiatives-assessment`) led to a binding price with a corridor; the running loss-making fixed-price project (`account/ferrostahl/projects/sap-hana-migration`) led to restricting the R6 change-request waiver to the baseline inventory; the supplier freeze on innovation spending (`account/ferrostahl/commercial/customer-strategy`) kept R9 modest.

## 7. Bold commitment: checks

- (a) Top pain: no verified state, effort without results (`rfp/ferrostahl-rfp.md#1-why`; and the confidential history in B). R1 is the first evidence everything else depends on.
- (b) Verifiable by Ferrostahl with named measurements: working days, coverage of 40 views, coverage of the signed inventory, reproducibility by re-run (A slide 3).
- (c) Commercial model: milestone payments with acceptance criteria are covered by 3C.FixedScope; a 20% at-risk share lies inside the indicative 15-30% range of 3C.OutcomeShare. **Not covered:** OutcomeShare's term, stabilisation, baseline and settlement rules do not fit a 15-working-day measurement; maturity is 5/10. Therefore the commitment is not offered as covered by a documented model; A says it is offered "on the proposed contract terms", the amount is a Deal Desk placeholder, and B lists the approvals (Deal Desk; Legal and Finance for outcome baselines). Section 3 of B has the approvals by tier and by non-standard terms.

## 8. Access and limitations met

- `docs/context.md` of the team repo: read refused by the workspace permission rule; not worked around. Consequence: no cross-check with team decisions recorded there.
- Confidentiality: nineteen concepts used are `confidential` (C rows 60-76 list them). None is quoted in A; claims whose only source is confidential are omitted from A (examples: status of the running project, share of broken CDS views, account rates and margins, competitor data, people-related risks).
- Stakeholder assessment concepts (`account/ferrostahl/people/*-assessment`) appear in the browse listing; they were not opened. They are not needed for the bid, and they hold opinions about people that must never reach A.
- No `not found` or `not accessible` answers occurred.
- Staleness: the confidential account concepts and most portfolio items carry `stale_after` 2027-05-17 (before the 2027-06-30 go-live date). Not stale at the date of this session (2026-12-05), but must be re-verified before contract signature.
- Not documented in the selected bundles (named in B section 6): DB-migration downtime and fallback figures, productivity gain, variant coverage, zero-defect IDoc evidence, SLA stretch and its approval rule, 3C controls evidence pack, delivery team names, total contract value, SAP release of LogiCore.

## 9. Open decisions for the user

1. Confirm the position that all eleven requirements are partly met, and the choice of R1 as Bold Commitment.
2. Ask the Deal Desk for prices, the at-risk split, the cap and corridor, and the SLA option.
3. Decide how to treat the closed question period (2026-12-04).
4. Decide the relation of Lot A to the running migration contract.
