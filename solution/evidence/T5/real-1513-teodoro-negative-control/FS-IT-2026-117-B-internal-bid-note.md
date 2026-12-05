# Internal bid note - RfP FS-IT-2026-117 (Ferrostahl, SAP Core Completion)

**3C internal only. Do not forward to the customer.**
Prepared for: Teodoro Landvik (Bid Manager, AluTech account team). Date: 2026-12-05. Companion files: `FS-IT-2026-117-A-bid-presentation.html`, `FS-IT-2026-117-C-source-map.md`, `FS-IT-2026-117-reasoning.md`.

## 0. Read first: access limits and a process flag

- **[Documented]** Your access to `account/ferrostahl` is "No confidential content" (competitor account team; stakeholder assessments, commercials and risks are blocked) (`whoami`, session start). Customer-specific knowledge about Ferrostahl used here is therefore limited to what the tools showed. Several concepts show "restricted reference" for their sources; I did not try to reconstruct them.
- **[Recommendation]** Ferrostahl is not your own account. Before this bid leaves 3C, the Ferrostahl account team (named in `account/ferrostahl/relationship/account-team`) and your management should confirm that an AluTech bid manager working on this RfP is intended, and should review this note with their full customer view. I did not check or speculate why the split exists.
- **[Documented]** The RfP says questions were accepted until 2026-12-04 and the response is due 2026-12-18 12:00 CET (RfP). Today is 2026-12-05, so the question window is closed; open points below cannot be raised through the formal Q&A channel and must be handled as stated assumptions in the response.
- **[Documented]** `account/alutech` (full access for you) and `portfolio/cloud` are not selected. I did not select them. `portfolio/cloud` might document infrastructure, migration or hosting items for HANA landscapes (`find_bundles` listed 10 matching concepts); I did not read them. Select it if you want a Lot A infrastructure answer.

## 1. What we know beyond the RfP (non-confidential view) and how the bid uses it

| Finding | Source | How the bid uses it |
|---|---|---|
| 3C has served Ferrostahl since 2026 after winning the IT and SAP re-tender; cut-over from the previous provider is planned for early 2027 | `account/ferrostahl/relationship/relationship-history` | Lot A is sequenced after the provider cut-over; deck frames 3C as the incoming operator |
| HANA migration is an initiative "in progress", 2026-10 to 2027-09, scope CDS views, test and quality systems, Fiori, cut-over planning. The migration "has not been completed" and CDS view status "is being assessed" | `account/ferrostahl/initiatives/initiatives`, `account/ferrostahl/processes/hana-migration`, `account/ferrostahl/systems/cds-views` | Baseline-first approach (R1) and gate G1. Note: the initiative period (to 2027-09) matches R11 hypercare end 2027-09-30, but the RfP implies the work is still to be bought. Clarify who currently performs the migration work |
| Lessons learned from the first migration attempt are "formally documented" | `account/ferrostahl/processes/hana-migration` | Ask for them at kick-off; use them as an input to G1 |
| The customer asks that documentation shows the status of each CDS view and describes informal workflows in daily use | `account/ferrostahl/requirements/complete-and-accurate-documentation` | R1 deliverable includes informal workflows; supports R5 |
| Managing director requires a stable IT foundation "without experiments or unnecessary risk" | `account/ferrostahl/requirements/stability-requirement` | R9 is framed as governed, human-signed, no AI on production. Do not pitch AI as innovation first |
| Transition success criteria: no production downtime, strict budget adherence, on-time cut-over | `account/ferrostahl/requirements/transition-success-criteria` | R3, R6, R11 wording; commit nothing that risks the budget criterion beyond the fixed price |
| Existing contractual baseline: SLA with 99.5% availability, 30 minute P1 response and penalty clauses (details of penalties not documented) | `account/ferrostahl/requirements/service-level-agreement` | R10 asks for more than the current baseline (15 min, 99.95%). Our 15-minute P1 response beats the baseline; 99.9% availability also beats it, 4 h restore is not covered by the baseline information |
| Quality handbook v4.2 section 3.1: every change to a quality-relevant system must be tested and the test documented in the QS environment | `account/ferrostahl/processes/qm-handbook` | Regression evidence stored per release; M2 acceptance tied to it |
| Past incident: a 12-year-old custom program with a user exit locked a table that no longer exists, a batch run hung, two-hour production outage | `account/ferrostahl/systems/z-programs-and-user-exits` | Custom-code classification (R1) explicitly covers legacy user exits; do not put the incident into A |
| Oracle database 3.8 TB, primary/standby, replication to Chemnitz; HANA test instance has 512 GB RAM | `account/ferrostahl/systems/oracle-database`, `account/ferrostahl/systems/hana-test-instance` | **[Recommendation]** Check whether the test instance can host realistic dress rehearsals; sizing of a rehearsal landscape against 3.8 TB is not documented and I did not derive it |
| SAP-to-SEQ-Master interface: flat file every 15 seconds, no acknowledgment, no retry logic. SEQ-Master is a separate transition workstream | `account/ferrostahl/integrations/sap-to-seq-master`, `account/ferrostahl/processes/it-service-provider-transition` | R4: treat as protected dependency; rehearsal monitoring must include file timing, since wrong order already causes production problems |
| IDoc interface must stay stable so the EDI connection to OEM customers is not disrupted | `account/ferrostahl/requirements/stable-idoc-interface` | R4 reconciliation reports |
| SAP Basis knowledge transfer is a mandatory requirement in the tender scope; SEQ-Master knowledge is to be transferred before the maintainer's contract ends | `account/ferrostahl/processes/sap-basis-knowledge-transfer`, `account/ferrostahl/requirements/seq-master-knowledge-continuity` (catalogue description only; concept not opened) | R5 knowledge concept; key-person dependence is real |
| TISAX label must be maintained; re-audit planned about 18 months after the July 2026 interviews; office / production IT separation initiative in planning | `account/ferrostahl/requirements/tisax-compliance`, `account/ferrostahl/processes/tisax-re-audit` (catalogue description), `account/ferrostahl/initiatives/initiatives` | R8; avoid any change that widens access between office and production IT |
| Data processing agreement must be signed before 3C first accesses personal data; TOMs of 3C are reviewed | `account/ferrostahl/processes/data-processing-agreement`, `account/ferrostahl/processes/toms-review` | M0 milestone |
| Hardware and data center space in Stuttgart are run by an external operator | `account/ferrostahl/glossary/data-center-operator` (catalogue description only) | Availability of 99.95% for the application depends on a third party we do not control; reason for D10 |

Not documented in the selected bundles: stakeholder assessments and politics, commercial history, past price levels, risk views, decisions and interview notes about the customer. These would sit in the confidential part of `account/ferrostahl` and are not accessible to you.

## 2. How the bid uses this (strategy and win themes)

- **[Recommendation]** Win theme 1: "verified before we promise" - the RfP states the existing documentation describes the intended state; baseline-first with gate G1 answers the top pain.
- **[Recommendation]** Win theme 2: "money on evidence the customer can check" - Bold Commitment on R1, R3, R4.
- **[Recommendation]** Win theme 3: honest deviations. The RfP states unsupported superlatives are scored down and that bidders may decline targets with reasons. Eleven of eleven requirements are "partly met"; we have no requirement that a documented capability fully meets. This is the honest result and should be read before release (see section 4).
- **[Recommendation]** USPs (only from documented strengths): (1) RISEPath method with rehearsed cut-overs and automated testing, 180+ S/4HANA transformations since 2019, maturity 10 (`portfolio/sap/items/rise-path`); (2) usage-based custom-code classification, over 1.2 million custom objects analysed, maturity 8 (`portfolio/sap/items/clean-core`); (3) one SAP run model, 450+ applications in 40 countries, maturity 10 (`portfolio/operations/items/app-run`); (4) fixed-price milestone model used in over 300 contracts, maturity 10 (`portfolio/commercial-models/items/fixed-scope`); (5) source-cited knowledge assistants, 60+ rollouts, maturity 8 (`portfolio/ai/items/knowledge-core`).

## 3. Portfolio items chosen and the gap behind them

| Order | 3C item | Owner | Maturity | Why | Depends on | Source |
|---|---|---|---|---|---|---|
| 1 | 3C.CleanCore (analysis part) | Franziska Lechner | 8 | R1 classification, R9 automation, Lot C custom code | DPA and artefact access | `portfolio/sap/items/clean-core` |
| 2 | 3C.RISEPath (assessment, testing, cut-over method) | Emeka Oyelaran | 10 | R2, R3, R11, Lot C | G1 baseline | `portfolio/sap/items/rise-path` |
| 3 | 3C.KnowledgeCore | Sofía Castellanos | 8 | R5 knowledge base | Content sources from baseline | `portfolio/ai/items/knowledge-core` |
| 4 | 3C.TrustLayer (evaluation gates, only as method) | Margaux Delacroix | 7 | R9 governance | KnowledgeCore / analysis tooling in use | `portfolio/ai/items/trust-layer` |
| 5 | 3C.AppRun | Vikram Choudhary | 10 | Lot B | Hypercare exit of Lot A | `portfolio/operations/items/app-run` |
| 6 | 3C.FixedScope (model) | Oliver Brennan | 10 | Lot A price | Signed scope baseline and system inventory | `portfolio/commercial-models/items/fixed-scope` |

- **Gap [Documented]:** there is no portfolio item for an **Oracle-to-HANA database migration**. RISEPath documents ECC-to-S/4HANA transformation (`portfolio/sap/items/rise-path`); the SAP portfolio overview lists no database migration item (`portfolio/sap/overview/portfolio-overview`). All our references are S/4HANA conversions or application management. This is the largest credibility gap of the bid. A named SAP database migration practitioner from the SAP portfolio team (`portfolio/sap/overview/portfolio-team` was not read) should confirm delivery capability and a realistic duration before release.
- **Not used:** 3C.AgentMesh (maturity 5), 3C.Distill (maturity 4), 3C.AutonomousOps, 3C.ShieldOps, 3C.ManagedCloud. ManagedCloud documents 99.95% availability and 15 min P1 response, 4 h restore, but covers hybrid and cloud estates, not SAP applications (`portfolio/operations/items/managed-cloud-service-levels`); it could support a higher-availability infrastructure option if Ferrostahl moves hosting to 3C. Not documented that this is in scope.

## 4. Positions and the numbers behind them

| Req. | Target | Best documented | Source | Verdict |
|---|---|---|---|---|
| R3 downtime | 4 h | under 30 h per wave; under 40 h per wave; one weekend (method statement) | `portfolio/sap/references/rise-path-retail-bluefield-waves`, `portfolio/sap/references/rise-path-automotive-global-template`, `portfolio/sap/items/rise-path-use-cases` | Stretch with approval; not committed |
| R3 fallback | 2 h | not documented | - | Not backed; stretch |
| R3 rehearsals | 3 | 3 full dress rehearsals | `portfolio/sap/references/rise-path-pharma-validated-conversion` | Commit |
| R10 P1 response | 15 min | 15 min | `portfolio/operations/items/app-run-service-levels` | Commit |
| R10 P1 restore | 2 h | 4 h | `portfolio/operations/items/app-run-service-levels` | Deviation |
| R10 availability | 99.95% | 99.9% (AppRun); 99.95% (ManagedCloud, infrastructure scope) | `portfolio/operations/items/app-run-service-levels`, `portfolio/operations/items/managed-cloud-service-levels` | Deviation for the application run |
| R7 at risk | at least 20% | OutcomeShare 15-30% of fees at risk (see mechanics below) | `portfolio/commercial-models/items/outcome-share` | Not covered by a documented model for a project of this length |

**Stale check.** `stale_after` of the used portfolio items (RISEPath, CleanCore, AppRun, FixedScope, OutcomeShare, KnowledgeCore, TrustLayer, ManagedCloud, CapacityPool) is 2027-05-17, which is before the target production date 2027-06-30. They are current today (2026-12-05) but must be re-verified before contract signature and before the cut-over plan is fixed. References and account concepts are stale after 2027-11-17.

## 5. Bold commitment: coverage check and approvals

**Commitment:** 20% of the Lot A fixed price released only on customer-verified evidence for R1, R3, R4.

- **Covered part [Documented]:** fixed price, milestone payments against acceptance criteria, change-request process, retention invoicing (`portfolio/commercial-models/items/fixed-scope`); milestones tied to testing evidence and cut-over readiness (`portfolio/commercial-models/items/fixed-scope-use-cases`); reference with final cost within 1.5% of fixed price and change requests below 5% of contract value (`portfolio/commercial-models/references/fixed-scope-automotive-erp-migration`). FixedScope contract mechanics: project term up to 36 months, warranty 3-6 months, exit with 60 days' notice (`portfolio/commercial-models/items/fixed-scope`).
- **Not covered [Documented]:** a **reduction of fee (malus)** if R1, R3 or R4 targets are missed. FixedScope documents no such mechanic. OutcomeShare documents "15-30% of fees at risk", bonus and malus bands (`portfolio/commercial-models/items/outcome-share`), but its mechanics do not fit a roughly nine-month project: term three to five years, six-month stabilisation before outcome fees apply, baseline set in six to eight weeks from 12-24 months of client data signed by client finance, quarterly settlement, minimum commitment = base fee for the full term (`portfolio/commercial-models/items/outcome-share-contract-mechanics`). OutcomeShare maturity is 5 ("patterns being industrialized").
- **How the deck handles it:** the deck offers a holdback (retention) and says the exact reduction mechanism is set in the commercial annex. It does not claim the at-risk share is covered by a documented model. Positions R7 as "partly met".
- **Approvals needed:**
  - Deal Desk reviews every offer above EUR 1m total contract value and every deviation from rate bands (`portfolio/commercial-models/overview/commercial-principles`).
  - Tier by deal size: Deal Desk lead up to EUR 5m, Commercial Board up to EUR 25m, Executive Committee above EUR 25m (`portfolio/commercial-models/overview/commercial-principles`). The deal size is not documented because no Ferrostahl prices exist in the bundles; the tier is therefore **not yet determinable**.
  - Legal and Finance sign-off for non-standard terms such as liability caps, financing or outcome baselines (`portfolio/commercial-models/overview/commercial-principles`): required for any at-risk or fee-reduction clause, any availability-linked fee, and any penalty regime in Lot B.
  - Pricing exceptions are logged in the Deal Desk register (`portfolio/commercial-models/overview/commercial-principles`).
  - Product / delivery sign-off (recommendation): SAP portfolio lead for the Oracle-to-HANA gap, Operations offering owner for any SLA beyond 15 min / 4 h / 99.9%.

## 6. Commercial notes (internal)

- **Rate bands [Documented]** (`portfolio/commercial-models/overview/commercial-principles`): offshore EUR 300-450/day; nearshore EUR 500-750/day; onshore consultant EUR 900-1,250/day; onshore senior / architect EUR 1,250-1,800/day; blended EUR 650-1,050/day. Customer-specific prices are not stored in any bundle; **prices and day rates for Ferrostahl are to be set by the deal desk**. The RfP demands day rates and location mix; the deck refers to the commercial annex.
- **Lot A:** FixedScope indicative: effort at blended EUR 650-1,050/day plus 8-15% risk contingency; contracts typically EUR 0.5m-40m (`portfolio/commercial-models/items/fixed-scope`). Contingency should be at the upper end if the Oracle-to-HANA gap is not closed, and because R6 asks that deficiencies in existing documentation do not trigger change requests (the standard model expects the customer to provide complete requirements early, `portfolio/commercial-models/items/fixed-scope`). **[Recommendation]**
- **Lot B:** AppRun is a multi-year service with ticket volume corridors and fixed yearly improvement targets (`portfolio/operations/items/app-run`). The RfP says "price model is part of the proposal" and asks for model combinations. An outcome-linked fee (OutcomeShare) lists AppRun as suitable only with ticket and release data covering at least 12 months (`portfolio/commercial-models/items/outcome-share`). Ferrostahl's ticket history sits with the incumbent. **[Recommendation]** Offer a plain service fee with annual improvement targets in year 1 and an availability-linked component after a baseline period; the only availability-linked reference is a six-month pilot at a utility (8 3C staff) (`portfolio/commercial-models/references/outcome-share-utilities-availability-pilot`).
- **Lot C:** RISEPath lists time and materials for exploratory assessments (`portfolio/sap/items/rise-path`). The RfP asks for a cap per lot; a capped effort-based price is a **[Recommendation]**, not a documented model variant.
- **Payment terms and indexation:** RfP says "as in existing framework agreement". 3C principle: 30 days; indexation within a 2-5% collar for multi-year rates (`portfolio/commercial-models/overview/commercial-principles`). The existing framework terms are not documented in the selected bundles.

## 7. Risks for 3C

**Delivery**
1. No documented Oracle-to-HANA migration item or reference (section 3). Highest risk; could invalidate the credibility score (10%) and delivery certainty (30%).
2. Schedule: RfP decision "before the first milestone review ... (Q1 2027)" and production on HANA by 2027-06-30 leaves little time for a 15-working-day baseline, three rehearsals and cut-over (RfP). No documented duration for such a migration.
3. 4 h downtime and 2 h fallback are not backed by any documented result; failing R3 triggers the at-risk fee.
4. Interface dependence: SEQ-Master file interface has no acknowledgment or retry (`account/ferrostahl/integrations/sap-to-seq-master`); a rehearsal issue there could be misread as a HANA problem. Keep root-cause evidence separate.
5. Rehearsal sizing (HANA test instance 512 GB vs Oracle 3.8 TB), see section 1.

**Commercial**
1. Fixed price with the exclusion of change requests for documentation deficiencies puts discovery risk on 3C after G1.
2. 20% at-risk without a documented model needs Legal and Finance; time to approve before 2026-12-18 is short.
3. Lot B 99.95% / 2 h restore cannot be priced from documented bands; penalty regimes require Legal and Finance sign-off.
4. Bid for the incumbent role: the RfP says the other invited bidder is a further bidder; Ferrostahl will compare price and risk sharing (25% weight).

**Reputational**
1. All eleven requirements "partly met" may read as weak, but any "met" claim without a source would breach the RfP rule that unsupported claims are scored down. Alternative: close gaps with approvals (e.g. an approved 2 h restore, an approved HANA migration practice lead) before release and then update positions.
2. R9 AI claims versus the managing director's "no experiments" requirement: keep AI visibly governed.
3. Account-ownership question (section 0).

## 8. Must NOT go to the customer

- Rate bands, rate card values, blended rates, contingency percentages (8-15%), at-risk bands (15-30%), gainshare range, rebates.
- Approval tiers (EUR 1m / 5m / 25m), Deal Desk, Legal and Finance sign-off rules, the pricing exception register.
- Item maturity values and the statement that OutcomeShare patterns are "being industrialized"; offering owners' names; stale_after dates.
- The finding that no portfolio item or reference documents an Oracle-to-HANA database migration (appears in A only as "none of the references is documented as an Oracle-to-HANA migration", which is already a customer-facing statement; legal and the bid lead decide whether to keep that sentence).
- The existing SLA values from the account bundle (99.5%, 30 min, penalty clauses) as a quote; Ferrostahl knows them, but quoting them shows use of internal account notes.
- The 2-hour outage incident with the old user exit, any person-related remark from the account bundle, any statement about who knows what at the incumbent.
- Everything in section 0 and section 7.
- Internal sensitivity of every source concept: all portfolio and account concepts used are marked `internal`; none carry `confidential`, but A uses them only as anonymised reference results and capability statements.

## 9. Open decisions for you

1. Confirm with the Ferrostahl account team that this bid is intended and share this note with them.
2. Decide whether to select `portfolio/cloud` (and read it) to look for HANA infrastructure or migration capability.
3. Obtain deal-desk prices, rates and location mix; then replace "to be set by the 3C deal desk" in A.
4. Obtain a decision on the at-risk mechanism, the 4 h / 2 h targets and the Lot B service levels; update A deviation table accordingly.
5. Decide how to treat the closed question window (state assumptions in the response).
