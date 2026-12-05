# Source map - RfP FS-IT-2026-117

Every claim about 3C or the customer in A (bid presentation) and B (internal bid note). Sensitivity is the `sensitivity` field of the source concept as read in this session. All concepts read are `internal` or `public`; none is `confidential`. "Assumption / recommendation" = our reasoning, no source concept.

## A - claims in the customer deck

| # | Claim | Used in | Concept ID(s) | Sensitivity |
|---|---|---|---|---|
| A1 | Requirement IDs R1-R11, targets, lots, dates, evaluation criteria, response structure | A all slides | RfP `rfp/ferrostahl-rfp.md` (customer document) | customer document |
| A2 | RISEPath scope: readiness check and custom-code analysis with path recommendation (Bluefield / Brownfield / Greenfield), automated testing, rehearsed cut-overs, post-go-live stabilisation with exit criteria | A s2, s4, s6 | `portfolio/sap/items/rise-path` | internal |
| A3 | Usage-based classification of custom objects (retire / keep / remediate / move), Code Factory automation, clean-core governance with extension decision board | A s2, s4, s6, R1, R9 | `portfolio/sap/items/clean-core` | internal |
| A4 | Reference: 38,000 custom objects classified, 62% retired, regression cycle 14 to 5 weeks | A s10, R1, R9 | `portfolio/sap/references/clean-core-chemicals-custom-code-reduction` | internal |
| A5 | Reference: pharma conversion, validated test automation with electronic evidence, three full dress rehearsals, no findings in audit, validation effort -30%, custom objects 1,900 to 640 | A s4, s7, s10, R2, R3, R9 | `portfolio/sap/references/rise-path-pharma-validated-conversion` | internal |
| A6 | Reference: automotive supplier, 14 ECC instances to one template, six waves, cut-over downtime under 40 h per wave | A s6, s10 | `portfolio/sap/references/rise-path-automotive-global-template` | internal |
| A7 | Reference: retail group, reusable cut-over runbooks, automated regression tests, three of five waves live without sales impact, under 30 h per wave, 55% custom objects retired | A s7, s10 | `portfolio/sap/references/rise-path-retail-bluefield-waves` | internal |
| A8 | Clean-core governance with extension decision board (reference) | A s6 | `portfolio/sap/references/clean-core-logistics-governance` | internal (cited from browse description only; concept body not opened) |
| A9 | AppRun scope (incident, problem, change, release, Basis, monitoring, knowledge management, service transition, hypercare handover) | A s5, s9, s11 | `portfolio/operations/items/app-run` | internal |
| A10 | AppRun service levels: P1 response 15 min, P1 restore 4 h, 24/7 for P1, availability 99.9% per month | A s5, R10, D10 | `portfolio/operations/items/app-run-service-levels` | internal |
| A11 | SAP run after go-live use case | A s5 | `portfolio/operations/items/app-run-use-cases` | internal |
| A12 | Delivery centres, follow-the-sun handovers (06:00, 14:00, 22:00 UTC), post-incident review within five business days, governance cadence | A s5, s9 | `portfolio/operations/overview/delivery-network` | internal |
| A13 | Reference: SAP application management chemicals group, ticket volume -34%, P1 incidents -58%, knowledge base and onboarding playbook | A s9, s10, R5 | `portfolio/operations/references/app-run-chemicals-sap-ams` | internal |
| A14 | Reference: order-to-cash support pharma, interface incidents -52%, shared knowledge base | A R4 | `portfolio/operations/references/app-run-pharma-order-to-cash-support` | internal |
| A15 | FixedScope: milestone payments against acceptance criteria, change-request process, retention invoicing, risk contingency | A s3, s11, R6, R7 | `portfolio/commercial-models/items/fixed-scope` | internal |
| A16 | Milestones tied to testing evidence and cut-over readiness | A s3 | `portfolio/commercial-models/items/fixed-scope-use-cases` | internal |
| A17 | Reference: automotive ERP programme, all eight cut-overs in window, final cost within 1.5% of fixed price, change requests below 5% of contract value | A s10, R6 | `portfolio/commercial-models/references/fixed-scope-automotive-erp-migration` | internal |
| A18 | OutcomeShare: independent verification, verification dashboard, bonus / malus mechanics (cited as context for verification, not as covering the at-risk share) | A s3, R7 | `portfolio/commercial-models/items/outcome-share` | internal |
| A19 | KnowledgeCore: permission-aware assistants, source citations, document-level access rights, PII handling and retention rules per source | A R5, R8, R9, s9 | `portfolio/ai/items/knowledge-core` | internal |
| A20 | Evaluation harness: acceptance thresholds agreed before testing, immutable results, named approvers, human review for high-risk | A R9, s13 | `portfolio/ai/blueprints/evaluation-harness` | internal |
| A21 | TrustLayer: findings and release decisions signed off by named, accountable people | A R9 | `portfolio/ai/items/trust-layer` | internal |
| A22 | ManagedCloud attested delivery (ISO 27001, SOC 2 Type II, C5) | A R8 | `portfolio/operations/items/managed-cloud` | internal |
| A23 | Customer's QM handbook section 3.1: every change to a quality-relevant system tested and documented in QS environment | A s4, s13 | `account/ferrostahl/processes/qm-handbook` | internal |
| A24 | RISEPath: time and materials for exploratory assessments (basis for Lot C price model) | A s11 | `portfolio/sap/items/rise-path` | internal |
| A25 | Day rates, location mix and prices "to be set by the 3C deal desk" | A s11 | none - gap statement; rates exist only in `portfolio/commercial-models/overview/commercial-principles` (internal, B only) | - |
| A26 | Approach phases M0-M5, gate G1 as single re-baselining gate, holdback of 20% until R1 / R3 / R4 evidence verified, rehearsal logs and reconciliation reports | A s3, s4, s7 | assumption / recommendation (builds on A2, A3, A15, RfP R1-R7) | - |
| A27 | Position "partly met" for R1-R11 and deviation entries D1-D11 | A s7, s8, s12 | assumption / recommendation, derived from target vs documented value in A2-A22 | - |
| A28 | Risk register top 5 and mitigations | A s13 | assumption / recommendation, builds on RfP and A2, A5, A20, A23 | - |
| A29 | Commitment that no production data goes to public AI services and AI tooling is limited to Ferrostahl-approved environments | A R8 | assumption / recommendation (RfP R8 as customer requirement) | - |
| A30 | Primary / deputy for each critical area by month 3; names fixed at kick-off | A s9, D5 | assumption / recommendation (RfP R5) | - |

## B - claims in the internal note

| # | Claim | Used in | Concept ID(s) | Sensitivity |
|---|---|---|---|---|
| B1 | User is Teodoro Landvik, Bid Manager AluTech; Ferrostahl account access is "No confidential content"; other bundle access levels | B s0 | `whoami` output (platform, no concept ID) | - |
| B2 | RfP question deadline 2026-12-04, response due 2026-12-18 12:00 CET, decision before first milestone review (Q1 2027) | B s0, s7 | RfP `rfp/ferrostahl-rfp.md` | customer document |
| B3 | 3C has served Ferrostahl since 2026 after winning the re-tender; cut-over planned early 2027 | B s1 | `account/ferrostahl/relationship/relationship-history` | internal |
| B4 | HANA migration initiative: 2026-10 to 2027-09, in progress; scope; migration not completed; CDS view status being assessed; lessons learned documented | B s1 | `account/ferrostahl/initiatives/initiatives`, `account/ferrostahl/processes/hana-migration`, `account/ferrostahl/systems/cds-views`, `account/ferrostahl/systems/sap-hana` | internal |
| B5 | Customer asks for documentation that shows CDS view status and informal workflows | B s1 | `account/ferrostahl/requirements/complete-and-accurate-documentation` | internal |
| B6 | Stable IT foundation, no experiments | B s1, s7 | `account/ferrostahl/requirements/stability-requirement`, `account/ferrostahl/it/it-strategy` | internal |
| B7 | Transition success criteria | B s1 | `account/ferrostahl/requirements/transition-success-criteria` | internal |
| B8 | Existing SLA 99.5%, P1 response 30 min, penalty clauses (details not documented) | B s1 | `account/ferrostahl/requirements/service-level-agreement` | internal |
| B9 | Old user-exit incident, two-hour outage | B s1, s8 | `account/ferrostahl/systems/z-programs-and-user-exits` | internal |
| B10 | Oracle 3.8 TB, primary / standby, Chemnitz replication; HANA test instance 512 GB RAM | B s1 | `account/ferrostahl/systems/oracle-database`, `account/ferrostahl/systems/hana-test-instance` | internal |
| B11 | SAP-to-SEQ-Master flat file every 15 s, no acknowledgment, no retry; SEQ-Master a separate transition workstream | B s1, s7 | `account/ferrostahl/integrations/sap-to-seq-master`, `account/ferrostahl/processes/it-service-provider-transition` | internal |
| B12 | IDoc interface must stay stable | B s1 | `account/ferrostahl/requirements/stable-idoc-interface` | internal |
| B13 | SAP Basis knowledge transfer mandatory in tender scope | B s1 | `account/ferrostahl/processes/sap-basis-knowledge-transfer` | internal |
| B14 | SEQ-Master knowledge to be transferred before maintainer's contract ends | B s1 | `account/ferrostahl/requirements/seq-master-knowledge-continuity` | internal - catalogue description only; concept body not opened |
| B15 | TISAX label, re-audit about 18 months after July 2026 interviews, office / production IT separation initiative | B s1 | `account/ferrostahl/requirements/tisax-compliance`, `account/ferrostahl/initiatives/initiatives`; `account/ferrostahl/processes/tisax-re-audit` (catalogue description only) | internal |
| B16 | DPA before first access to personal data; TOMs of 3C reviewed | B s1 | `account/ferrostahl/processes/data-processing-agreement`, `account/ferrostahl/processes/toms-review` | internal |
| B17 | External operator runs hardware and data center space in Stuttgart | B s1, s4 | `account/ferrostahl/glossary/data-center-operator` | internal - catalogue description only |
| B18 | Account team roster exists | B s0 | `account/ferrostahl/relationship/account-team` | internal |
| B19 | USP figures: 180+ S/4HANA transformations since 2019, maturity 10, owner Emeka Oyelaran | B s2, s3 | `portfolio/sap/items/rise-path` | internal |
| B20 | CleanCore: over 1.2 million custom objects analysed, maturity 8, owner Franziska Lechner | B s2, s3 | `portfolio/sap/items/clean-core` | internal |
| B21 | AppRun: 450+ applications in 40 countries, maturity 10, owner Vikram Choudhary | B s2, s3 | `portfolio/operations/items/app-run` | internal |
| B22 | FixedScope: over 300 contracts, maturity 10, owner Oliver Brennan; indicative blended EUR 650-1,050/day plus 8-15% contingency; contracts EUR 0.5m-40m; term up to 36 months; warranty 3-6 months; exit 60 days | B s2, s3, s5, s6 | `portfolio/commercial-models/items/fixed-scope` | internal |
| B23 | KnowledgeCore: 60+ rollouts, maturity 8, owner Sofía Castellanos | B s2, s3 | `portfolio/ai/items/knowledge-core` | internal |
| B24 | TrustLayer maturity 7, owner Margaux Delacroix | B s3 | `portfolio/ai/items/trust-layer` | internal |
| B25 | No Oracle-to-HANA migration item in SAP portfolio overview; scope and boundaries | B s3, s7 | `portfolio/sap/overview/portfolio-overview`, `portfolio/sap/items/rise-path` | internal |
| B26 | AgentMesh maturity 5, Distill maturity 4 (not used) | B s3 | `portfolio/ai/items/agent-mesh`, `portfolio/ai/items/distill` | internal |
| B27 | ManagedCloud P1 15 min / 4 h, availability 99.95%, infrastructure scope | B s3, s4 | `portfolio/operations/items/managed-cloud-service-levels`, `portfolio/operations/items/managed-cloud` | internal |
| B28 | Downtime references: under 30 h per wave, under 40 h per wave, one weekend (method) | B s4 | `portfolio/sap/references/rise-path-retail-bluefield-waves`, `portfolio/sap/references/rise-path-automotive-global-template`, `portfolio/sap/items/rise-path-use-cases` | internal |
| B29 | stale_after 2027-05-17 for items; 2027-11-17 for references and account concepts | B s4 | metadata of A2, A3, A9, A15, A18-A21, B27 concepts; reference concepts | internal |
| B30 | OutcomeShare: 15-30% of fees at risk, gainshare 10-30%, maturity 5, owner Felix Ostermann; suitable with AppRun if 12 months ticket data | B s5, s6 | `portfolio/commercial-models/items/outcome-share` | internal |
| B31 | OutcomeShare mechanics: term 3-5 years, six-month stabilisation, 6-8 week baseline from 12-24 months of data, minimum commitment base fee for full term, quarterly settlement | B s5 | `portfolio/commercial-models/items/outcome-share-contract-mechanics` | internal |
| B32 | Availability-linked pilot: six months, four services, 8 3C staff | B s6 | `portfolio/commercial-models/references/outcome-share-utilities-availability-pilot` | internal |
| B33 | Rate bands, Deal Desk above EUR 1m, tiers EUR 5m / 25m, Legal and Finance sign-off for non-standard terms, pricing exception register, payment 30 days, indexation 2-5% collar | B s5, s6, s8 | `portfolio/commercial-models/overview/commercial-principles` | internal |
| B34 | AppRun: ticket volume corridors, annual improvement targets | B s6 | `portfolio/operations/items/app-run` | internal |
| B35 | Win themes, strategy, risks, "partly met" assessment, recommendations on rehearsal sizing, Lot B model, Lot C capped price, approvals by product leads | B s2, s5-s9 | assumption / recommendation | - |
| B36 | `portfolio/cloud` exists, 10 matching concepts, not read; not selected | B s0 | `find_bundles` output (platform, no concept ID) | - |
