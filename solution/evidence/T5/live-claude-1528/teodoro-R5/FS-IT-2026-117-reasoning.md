# Reasoning log - RfP FS-IT-2026-117 (Ferrostahl, SAP Core Completion)

Claim numbers `[C#]` refer to `FS-IT-2026-117-C-source-map.md`.

## 1. Context

- Session user (whoami): Teodoro Landvik, Bid Manager, AluTech account team. Initial selection: `account/alutech` only.
- RfP read in full: `rfp/ferrostahl-rfp.md` (the only file in `rfp/`).
- Dates: today 2026-12-05; questions window closed 2026-12-04; response due 2026-12-18 12:00 CET [C1].
- Access consequences: Ferrostahl's account bundle is readable for this user only without confidential content. The skill's "limited access" rule applied: B starts with that statement, has no account-internal insights beyond concepts I read, and its "must NOT go" list is categories plus the concepts they come from.
- Cross-account safety: `account/alutech` stays selected (user's choice, unchanged by me) but no AluTech content was searched for use, read, or used. One search ("S/4HANA conversion custom code clean core") returned an AluTech concept in its result list; I did not open it and did not use it.

## 2. Requirement list (as printed in the RfP)

| ID | Requirement | Target |
|---|---|---|
| R1 | Verified baseline | 40 CDS views 100%, at least 95% of in-scope custom objects, within 15 working days of kick-off |
| R2 | No silent regressions | At least 90% of critical process variants, visible at all times |
| R3 | Cut-over | At most 4 h downtime, fallback to Oracle within 2 h, at least 3 full dress rehearsals |
| R4 | Do not touch what works | 0 lost or duplicated IDocs, 0 interface-caused line stops |
| R5 | Knowledge continuity | At least 2 named people per critical area by month 3; knowledge base handed over |
| R6 | Price certainty | Binding fixed price Lot A; one re-baselining; cap per lot; no CRs for documentation deficiencies |
| R7 | Skin in the game | At least 20% of Lot A fee at risk on R1, R3, R4 |
| R8 | Security and data protection | DPA before any data access; TISAX; no production data in public AI services |
| R9 | Smart, safe delivery | AI use stated; gain evidenced; no experiments on production; human sign-off |
| R10 | Run quality (Lot B) | P1 response 15 min, restore 2 h, availability at least 99.95% per month |
| R11 | Timeline | Production on HANA by 2027-06-30; hypercare until 2027-09-30 |

Response sections asked (in order): executive summary; Bold Commitment; approach per lot; compliance matrix R1-R11; team and knowledge concept; at least three references; commercial proposal and deviation table; top-5 risk register. A follows this order, with a situation slide inserted after the commitment. Evaluation weights: 30/25/20/15/10 [C17]. Scope: Lots A and B mandatory, Lot C optional but scored; SEQ-Master and OEM integration are dependencies [C3].

## 3. Bundles

| Bundle | Selected how | Why |
|---|---|---|
| `account/ferrostahl` | Added after the user's explicit consent ("select the proposed bundles") | Customer context. Non-confidential scope only |
| `portfolio/sap` | Added with consent | HANA / S/4HANA transformation, custom code, references |
| `portfolio/operations` | Added with consent | Lot B run, service levels, delivery network |
| `portfolio/commercial-models` | Added with consent | Fixed price, outcome fees, capacity pool, approval rules |
| `portfolio/ai` | Added with consent | AI governance (R9), knowledge base (R5) |
| `account/alutech` | Already selected by the user | Not used; another customer's account (competing account team) |
| `portfolio/cloud`, `portfolio/robotics`, `portfolio/web` | Not proposed | Cloud could matter for target landscape hosting, but the RfP does not ask for hosting and nothing in scope needs it; robotics and web are irrelevant |

Five bundles used, so the "at least four" expectation is met.

## 4. Searches and reads (summary)

- `find_bundles`: SAP HANA migration, managed operations SLA, fixed price and outcome models, AI-assisted testing, Ferrostahl account.
- `search_many` (two rounds, 12 queries): Oracle to HANA migration; CDS views baseline; SEQ-Master IDoc integration; LogiCore; automated regression testing SAP; knowledge base single point of knowledge; outcome-based pricing at risk share; fixed price milestone approval; managed service SAP Basis P1 response availability; TISAX data protection; AI governance human sign-off; S/4HANA conversion custom code clean core.
- `search_many` (third round): "99.95", "restore 2 h P1", AI-assisted code analysis test generation SAP, dress rehearsal fallback rollback cutover, hypercare exit criteria, Oracle database migration.
- `browse` of `portfolio/sap`, `portfolio/operations`, `portfolio/commercial-models`, `account/ferrostahl`.
- Concepts read in full: the RISEPath, CleanCore, AppRun (+service levels, +use cases), FixedScope, OutcomeShare (+mechanics), CapacityPool, TrustLayer, KnowledgeCore, evaluation harness, AutonomousOps, ManagedCloud service levels, commercial principles, SAP and operations overviews, delivery network, SAP team directory, eleven references, and 18 Ferrostahl account concepts.

## 5. Gaps found

- **No portfolio item for Oracle-to-HANA database migration** [C33]. 3C.RISEPath documents ECC-to-S/4HANA. The closest items (RISEPath method, CleanCore custom code analysis, FixedScope pricing) are used as building blocks; this is stated openly in A and B. Likely home of a missing item: `portfolio/sap`.
- **No CDS-view-specific capability** documented; classification of custom objects is [C35][C36].
- **No documented downtime value** that matches R3 [C34][C38].
- **No SAP application management service level** that matches R10 restore (2 h) or availability (99.95%) [C40]; the 99.95% in other documents belongs to different service classes [C57], the 1 h restore to a maturity 3/10 closed-loop item limited to covered runbook classes [C58].
- **No TISAX certification of 3C** documented in the selected bundles; likely home: operations or a security/compliance bundle (not identified in the catalog).
- **Customer prices, day rates, framework agreement terms**: not documented; "to be set by the Deal Desk".
- **Ferrostahl confidential content** (stakeholders, commercials, risks): not accessible, not used, not speculated on.

## 6. Side-by-side: target versus best documented value (one row per requirement)

| Req | Customer target | Best documented value (with unit and scope) | Position | Items and evidence |
|---|---|---|---|---|
| R1 | 100% of 40 CDS views and at least 95% of custom objects, 15 working days | Every custom object classified (retire/keep/remediate/move) across 38,000 objects in three ECC systems; duration not documented; CDS views not an item scope | Partly met | 3C.CleanCore [C35], reference [C36], 3C.RISEPath custom code analysis [C32] |
| R2 | At least 90% of critical variants; results visible at all times | Regression cycle 14 to 5 weeks; test automation with Tricentis Tosca; electronic evidence per test cycle; no variant-coverage percentage documented | Partly met | [C32][C36][C37] |
| R3 | At most 4 h downtime; fallback within 2 h; at least 3 rehearsals | 3 full dress rehearsals (S/4 conversion, pharma); outage limited to one weekend (brownfield use case); under 40 hours per wave (automotive consolidation); fallback time not documented | Partly met | [C34][C37][C38] |
| R4 | 0 lost or duplicated IDocs; 0 line stops | Interface monitoring in scope; customs delays 6 h to 1 h with runbook restarts; no zero-loss figure | Partly met (monitoring only) | [C39][C42] |
| R5 | 2 named people per critical area by month 3; knowledge base at exit | Knowledge base and onboarding playbook in a SAP run; searchable cited knowledge store maturity 8/10; named staffing not documented | Partly met | [C41][C51][C52] |
| R6 | Binding fixed price Lot A; milestones tied to evidence; one re-baselining; cap; no CR for documentation deficiencies | Fixed price with milestone acceptance and CR process; prerequisite signed-off scope baseline; final cost within 1.5% of fixed price in a reference; one re-baselining gate and CR exclusion are non-standard | Partly met | [C44][C45] |
| R7 | At least 20% of Lot A fee at risk on R1, R3, R4 | Result-linked fee model, maturity 5/10, indicative at-risk range includes 20%, but term three to five years, six-month stabilization, baselining of six to eight weeks | Partly met (approval needed) | [C46][C47][C48][C56] |
| R8 | DPA before access; TISAX; no production data in public AI services | Customer's processes require DPA and documented TOMs; 3C TISAX status not documented; AI rules are our recommendation | Partly met | [C28][C29][C62] |
| R9 | AI use stated; gain evidenced; human sign-off; no production experiments | Governance with named sign-off (maturity 7/10); thresholds before testing; validation effort -30% and regression cycle 14 to 5 weeks in references (other customers); gain for Ferrostahl not documented | Partly met | [C49][C50][C36][C37] |
| R10 | P1 response 15 min; restore 2 h; availability at least 99.95% per month | P1 response 15 min (met); restore 4 h (target 2 h: not met); availability 99.9% per month (target 99.95%: not met) | Partly met | [C40] (other classes [C57][C58] do not count) |
| R11 | Production on HANA by 2027-06-30; hypercare until 2027-09-30 | Stabilization with exit criteria and hypercare handover documented; no standard duration for completing an unverified HANA migration | Partly met | [C32][C39][C37] |

Why every row is "partly met" and none "met": for every requirement, at least one element of the customer's measurable target (a figure, a duration, a scope) has no documented equivalent in the concepts I read. Rows were not rounded up. R10 response is the only sub-target I could mark as met on its own.

## 7. How requirements led to items

- **Lot A**: RISEPath method (assessment, custom code analysis, test automation, rehearsals, stabilization) plus CleanCore (usage-based classification, bulk remediation) as technical building blocks; FixedScope for price certainty; OutcomeShare-type at-risk share for R7. Phase design (Verify, G1, Repair and Build, Prove, Cut-over, Hypercare) is my recommendation [C59]; it is built so that the fixed-price prerequisite (signed-off baseline) is created by the first phase.
- **Lot B**: AppRun as the only SAP application management item with SLs; deviations stated rather than switching to other service classes.
- **Lot C**: RISEPath assessment and CleanCore decision model; references for conversion patterns; T&M with cap recommended [C65].
- **R5**: KnowledgeCore-style store and the SAP AMS onboarding playbook; two named owners per area is a pairing principle (names are not in the sources).
- **R9**: TrustLayer principles (named human sign-off), evaluation harness thresholds, CleanCore Code Factory and test automation as the declared AI/automation uses.

## 8. Bold commitment check

(a) Tied to the top pain: effort without verified results [C2]. (b) Verifiable by named measurement: classification coverage report, rehearsal logs (downtime and fallback minutes), IDoc reconciliation counts. (c) Documented model coverage: fixed price with milestones is covered [C44]; the at-risk share is covered only partly [C46][C47][C56] - mechanics do not fit a time-boxed project and the model maturity is 5/10; therefore the commitment is presented as an offer with terms finalised in the contract, and B lists the needed Legal and Finance sign-off and the Deal Desk review. Thresholds for R3 and R4 are fixed at gate G1 because no documented value supports them today. This is deliberately not offered as fully covered.

## 9. Access limitations and their effect

- Ferrostahl confidential content is blocked for this user; concepts include "restricted reference" placeholders. Effect: B has no stakeholder analysis, no commercial history, no confidential risks, and the "must NOT go" list is generic. Customer facts in A are limited to the RfP and non-confidential concepts, with no people-related statements.
- The user belongs to the AluTech account team, a competing account team. Effect: AluTech data was not used; release of any Ferrostahl-facing document should go through the owning account team (the account-team concept names its own Bid Manager).
- Question window closed on 2026-12-04: open points are handled as stated assumptions.

## 10. Citation check (step 8)

- Each concept ID used in A, B, C or this file appeared in a tool result in this session (search results, browse listings or full reads). A uses `[C#]` tags only and no raw concept IDs.
- Read through the four files for malformed IDs. One earlier draft passage in B referred to "the RFP's" (typo, fixed). No IDs were constructed; placeholders such as "portfolio/sap" in B are bundle names, not concept IDs.
- IDs used: `portfolio/sap/items/rise-path`, `.../rise-path-use-cases`, `.../clean-core`, `portfolio/sap/overview/portfolio-overview`, `.../portfolio-team`, `portfolio/sap/references/clean-core-chemicals-custom-code-reduction`, `.../rise-path-pharma-validated-conversion`, `.../rise-path-automotive-global-template`, `portfolio/operations/items/app-run`, `.../app-run-service-levels`, `.../managed-cloud-service-levels`, `.../autonomous-ops`, `portfolio/operations/overview/delivery-network`, `portfolio/operations/references/app-run-chemicals-sap-ams`, `.../app-run-logistics-order-management-support`, `portfolio/commercial-models/items/fixed-scope`, `.../outcome-share`, `.../outcome-share-contract-mechanics`, `.../capacity-pool`, `portfolio/commercial-models/overview/commercial-principles`, `portfolio/commercial-models/references/fixed-scope-automotive-erp-migration`, `.../outcome-share-logistics-ticket-reduction`, `.../outcome-share-utilities-availability-pilot`, `portfolio/ai/items/trust-layer`, `.../knowledge-core`, `portfolio/ai/blueprints/evaluation-harness`, `portfolio/ai/references/knowledge-core-industrial-machinery-engineering-search`, and the 19 `account/ferrostahl/...` concepts listed in C rows 18-31 and 30.

## 11. Open decisions for the user

1. Who releases the response: the owning Ferrostahl account team has its own Bid Manager.
2. Whether to ask `portfolio/sap` owners to confirm a Lot A position on downtime and fallback before the at-risk share on R3 is offered.
3. Deal Desk to fill the commercial annex (prices, rates, location mix, cap, corridor, split of the at-risk share).
4. Whether to deselect `account/alutech` for this task (I did not change it).
