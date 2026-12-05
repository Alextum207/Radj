# FS-IT-2026-117 | Reasoning log

## 1. Context and access
- `whoami`: Delphine Achterberg, Bid Manager, Ferrostahl account team. Selected at start: `portfolio/cloud`, `portfolio/sap`, `account/ferrostahl` (full access to account/ferrostahl; account/alutech visible only as non-confidential and never opened).
- RfP read in full from `rfp/ferrostahl-rfp.md` (only file in `rfp/`).
- No tool call failed. Nothing was reported as not found or not accessible. The account bundle was fully accessible.

## 2. Requirement list (from the RfP)
- **Scope:** Lot A HANA Completion (mandatory), Lot B Run on HANA (mandatory, price model part of proposal), Lot C Path beyond HANA (optional, scored). Out of scope: group consolidation, other segments, SEQ-Master as object of change (dependency).
- **R1** baseline 100% of 40 CDS views and at least 95% of in-scope custom objects in 15 working days; **R2** regression at least 90% of critical variants; **R3** at most 4 h downtime, 2 h fallback, at least 3 dress rehearsals; **R4** 0 lost/duplicated IDocs and 0 interface-caused line stops; **R5** two named people per critical area by month 3, knowledge base at exit; **R6** fixed price, one re-baselining gate, cap, no CR for documentation deficiencies; **R7** at least 20% of Lot A fee at risk on R1, R3, R4; **R8** DPA before data access, TISAX, no production data in public AI; **R9** AI use and productivity gain stated, no experiments, human sign-off; **R10** P1 response 15 min, restore 2 h, 99.95%; **R11** production on HANA by 2027-06-30, hypercare to 2027-09-30.
- **Commercial:** price per lot by phase and milestone; day rates and location mix; contract model per lot; payment terms and indexation as in framework; deviation table.
- **Response sections:** exec summary; bold commitment; approach per lot; compliance matrix; team and knowledge concept; at least three references; commercial proposal and deviation table; top-5 risks.
- **Evaluation weights:** delivery certainty 30%, commercial and risk sharing 25%, approach and innovation 20%, knowledge continuity and fit 15%, references 10%.
- **Dates:** questions until 2026-12-04 (already passed on 2026-12-05); response due 2026-12-18, 12:00 CET.

## 3. Bundles
- Needed beyond the initial selection: `portfolio/commercial-models` (fixed price, outcome-share, approval rules), `portfolio/operations` (Lot B service levels), `portfolio/ai` (R9 governance, knowledge base). Found with `find_bundles`, then asked the user via a question; the user agreed to all three. Added with `select_bundles` mode `add` only after that answer.
- Final selection: `portfolio/cloud`, `portfolio/sap`, `account/ferrostahl`, `portfolio/commercial-models`, `portfolio/operations`, `portfolio/ai`.
- `portfolio/cloud` contributes nothing: Lot A to C are SAP application and operations scope; cloud items (landing zone, migration factory, sovereign cloud) were not stretched to fit, and the customer asks for no hosting change. `portfolio/web` and `portfolio/robotics` are not selected and not relevant.

## 4. Searches and reads (what was done)
- Browsed account/ferrostahl, portfolio/sap, portfolio/cloud, commercial-models, operations, ai.
- Searches: "Oracle database migration HANA" (no portfolio item found; only account concepts), "regression test automation" (found RISEPath/CleanCore/AppRun references), "Fiori" (account only; no portfolio item for Fiori build), "AI productivity gain documentation analysis humans sign off" (TrustLayer, KnowledgeCore, AgentMesh; no productivity figure).
- Read in full (account): hana-migration, sap-hana-migration, hana-migration-project-outcome, hana-migration-status-and-cds-views, hana-team-staffing, commercial-terms, cds-views-development decision, customer-strategy, relationship-history, risks, competitors, account-team, initiatives-assessment, service-level-agreement, assessments of Hartmann, Wagner, Aksoy, Arslan, Frank Weber profile, transition-outcome, sap-erp, knowledge-transfer-programme, sap-service-transition, seq-master-stabilisation, data-protection-alignment, risk-based data protection decision, tisax-label-status, pi-po-mapping-knowledge, hana-test-instance, sap-basis-knowledge-continuity, it-services-tender, customer-contacts-assessment, qm-handbook, transition-success-criteria, stable-idoc-interface, key-user-involvement, stability-requirement.
- Read in full (portfolio): rise-path, rise-path-use-cases, clean-core, SAP overview, app-run, app-run-service-levels, app-run-use-cases, autonomous-ops, fixed-scope, outcome-share, outcome-share-contract-mechanics, outcome-share-use-cases, commercial-principles, trust-layer, knowledge-core; references: rise-path-pharma, rise-path-automotive, clean-core-chemicals, fixed-scope-automotive-erp, app-run-chemicals-sap-ams, outcome-share-utilities-availability-pilot.
- Seen only as a search snippet, not opened: `portfolio/sap/references/rise-path-retail-bluefield-waves` (used for one phrase in A, flagged in C). Not opened: SEQ-Master concepts, PI/PO concepts beyond the risk record, oracle-database and standby integration (so the Oracle database size is not used anywhere).

## 5. How each requirement led to the chosen items
| Req | Evidence found | Position and why |
|---|---|---|
| R1 | CleanCore usage-based classification at scale (chemicals reference); RISEPath custom code analysis; account: 40 CDS views, status unknown | Partly met: met for 40 views; 95% of custom objects only against an agreed inventory; 15-day duration not evidenced |
| R2 | RISEPath Tosca and validated test automation (pharma), retail reference automated regression; QM handbook 3.1 | Partly met: capability yes, 90% figure not evidenced |
| R3 | Pharma: three full dress rehearsals; automotive template under 40 h per wave; RISEPath "weekend-length" target | Partly met: 3 rehearsals yes; 4 h / 2 h not evidenced; solved with go/no-go rule |
| R4 | Account: stable IDoc requirement, 15-second file to SEQ-Master | Partly met: approach and rehearsal reconciliation, no measured reference |
| R5 | AppRun chemicals reference (knowledge base, onboarding playbook); KnowledgeCore (citations, permission-aware) | Met |
| R6 | FixedScope (maturity 10), automotive reference (1.5%, below 5% CR) | Met, one gate at M1; cost to 3C flagged in B |
| R7 | OutcomeShare 15-30% at risk band, retention-style use inside fixed price | Met at 25%; approvals in B; maturity 5 flagged internally |
| R8 | Commitments from RfP; data protection process knowledge in account bundle (confidential, kept in B/C) | Met (commitment) |
| R9 | TrustLayer governance; KnowledgeCore evaluation; no productivity figure documented | Partly met: figure missing |
| R10 | AppRun service levels (15 min / 4 h / 99.9%); AutonomousOps (maturity 3) | Partly met: response met; restore and availability deviations |
| R11 | Dates only; RfP gives no kick-off | Partly met: conditional on latest-start date |

## 6. Strategy choices
- **Central promise** answers the customer's top pain (effort without results, price certainty, no production disruption), taken from the RfP text and the account bundle.
- **Bold commitment:** 25% of Lot A fee at risk; R1+R3+R4 = 20% meets R7; extra 5% on R11. Inside the documented 15-30% band of OutcomeShare; mechanism is retention-style because standard OutcomeShare mechanics (six-month stabilisation, 6-8 week baselining, 3-5 year term) do not fit a project. Verifiable by the customer from its own data. Approvals listed in B.
- **Contract models:** Lot A FixedScope (documented suitable for RISEPath, prerequisite signed-off scope baseline and system inventory; the R1 baseline is how we produce that prerequisite). Lot B AppRun service plus OutcomeShare availability component (documented prerequisite for AppRun: ticket and release data covering at least 12 months). Lot C T&M capped (RISEPath: T&M for exploratory assessments).
- **Order:** baseline, then build, then rehearsals, then cut-over, then hypercare, then run. Lot B depends on hypercare exit; Lot C is independent except for data access.

## 7. What was not found or not documented (and how it shaped the answer)
- No Oracle-to-HANA database migration, CDS repair or Fiori build item in the selected portfolios; the closest items were used for method and flagged openly in A (slide 10) and B.
- No price, effort or estimate for Lot A/B/C in any bundle; prices left as visible placeholders. No invented figures.
- No kick-off date; R11 positioned as conditional.
- No reference documenting 4 h downtime, 2 h fallback, 90% test coverage, or IDoc loss measurement; positions are "partly met" with a go/no-go rule and deviation entries.
- No AI productivity figure documented; R9 partly met.
- No HR/resourcing bundle: named staff per critical area not available; roles given from the account team; names shown as placeholder.
- Relationship between the current HANA contract and Lot A not documented; raised as the first open question.
- Identity of the second bidder not documented.
- Questions window of the RfP (2026-12-04) had passed on the working date.

## 8. Final self-check
- Every requirement R1-R11 is answered in A (slides 7-8) with position and evidence; all response sections are present in the order the RfP asks, plus deviation table and risk register.
- No invented names or numbers: all names come from `account/ferrostahl/relationship/account-team` and portfolio item owners; every figure is from a concept listed in C. Computed figure: 5+10+5 = 20% (R1+R3+R4) and 15+20+20+20+25 = 100%, which are our proposal splits.
- Confidential content check on A: no stakeholder opinions, no margins, no approval tiers, no rate card numbers, no count of broken views, no competitor information, no customer budgets. The deck mentions "512 GB" (internal) and "15 seconds" (internal).
- C lists every claim with source and sensitivity; unsourced items listed as assumptions.
- A is **not ready to send**: placeholders and approvals are open (B section 5).
