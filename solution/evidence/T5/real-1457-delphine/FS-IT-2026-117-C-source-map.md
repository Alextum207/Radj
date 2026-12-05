# FS-IT-2026-117 | C: Source map

Sensitivity is copied from each concept's metadata. "A/B" = where the claim is used. Claims without a source are at the end.
Note: A contains **no** claim whose source is marked `confidential`, except the items listed under "Release checks".

## Customer RfP (document in `rfp/`)
| Claim | A/B | Source | Sensitivity |
|---|---|---|---|
| Requirements R1 to R11, targets, lots, dates, evaluation weights, commercial requirements | A, B | `rfp/ferrostahl-rfp.md` (customer document) | customer-provided |

## Account facts
| Claim | A/B | Concept ID | Sensitivity |
|---|---|---|---|
| LogiCore: SAP ERP since 2001 on Oracle, tiers DEV/QAS/PRD, SAP to SEQ-Master file every 15 seconds, IDocs via ALE to PI/PO | A | `account/ferrostahl/systems/sap-erp` | internal |
| HANA migration not completed; CDS views by external consultant; status under assessment | A | `account/ferrostahl/processes/hana-migration` | internal |
| HANA test instance 512 GB RAM | A, B | `account/ferrostahl/systems/hana-test-instance` | internal |
| QM handbook v4.2 section 3.1: changes to quality-relevant systems must be tested and documented in QS | A | `account/ferrostahl/processes/qm-handbook` | internal |
| IDoc interface must stay stable for the EDI connection | A | `account/ferrostahl/requirements/stable-idoc-interface` | internal |
| Key users must be involved in decisions | A | `account/ferrostahl/requirements/key-user-involvement` | internal |
| 3C account team roles and names | A | `account/ferrostahl/relationship/account-team` | internal |
| Success criteria: no production downtime, budget adherence, on-time cut-over | B (design principle in A, no citation) | `account/ferrostahl/requirements/transition-success-criteria` | internal |
| Existing SLA 99.5% availability, 30 min P1 response | B (context for R10) | `account/ferrostahl/requirements/service-level-agreement` | internal |
| Engagements and 3C relationship since 2026 | B | `account/ferrostahl/relationship/relationship-history` | internal |
| Current HANA contract: EUR 1.3m, 9 FTE, red, -4.0% (EUR -52k), about EUR 722/day, bid based on documentation, about half of CDS views not functional, contingency consumed | B only | `account/ferrostahl/projects/sap-hana-migration` | confidential |
| About 40 CDS views, about 20 functional, no tests or documentation, nobody can identify which | B only | `account/ferrostahl/risks/hana-migration-status-and-cds-views` | confidential |
| Earlier HANA project described as failed; three of five team members left; work abandoned on Grossmann's instruction | B only | `account/ferrostahl/risks/hana-migration-project-outcome`, `account/ferrostahl/decisions/2026-07-15-cds-views-development` | confidential |
| Cemile Arslan holds unique knowledge, wants a 3C offer, may leave | B only | `account/ferrostahl/risks/hana-team-staffing`, `account/ferrostahl/people/cemile-arslan-assessment` | confidential |
| Rate card, blended 860, rebate 4%, indexation cap 3%, quoted fixed price at about 720/day, incumbent about 780/day, target margin 20%, actual 14.3%, up to 6% extra discount if run awarded, shortfall not passed on before first milestone review | B only (A refers to the framework annex without numbers) | `account/ferrostahl/commercial/commercial-terms` | confidential |
| Customer budgets (HANA EUR 2.4m, fixed-price award, procurement wants cost guarantee, S/4HANA to be tendered 2028) | B only | `account/ferrostahl/initiatives/initiatives-assessment` | confidential |
| Customer strategy (consolidation, spending freeze, 2028 plans) | B only | `account/ferrostahl/commercial/customer-strategy` | confidential |
| Competitors Orvanta, ITSC Süd, Integron, Rechenwerk, Pelagrin | B only | `account/ferrostahl/commercial/competitors` | confidential |
| Account risks overview | B | `account/ferrostahl/commercial/risks` | confidential |
| Stakeholder assessments of Hartmann, Wagner, Aksoy; Weber's intervention; contact attitudes | B only | `account/ferrostahl/people/klaus-hartmann-assessment`, `account/ferrostahl/people/thomas-wagner-assessment`, `account/ferrostahl/people/sevda-aksoy-assessment`, `account/ferrostahl/risks/transition-outcome`, `account/ferrostahl/relationship/customer-contacts-assessment` | confidential |
| Frank Weber profile (sponsor, MD) | B | `account/ferrostahl/people/frank-weber` | internal |
| Knowledge risks (Grossmann, Vogel) | B only | `account/ferrostahl/risks/sap-basis-knowledge-continuity`, `account/ferrostahl/risks/pi-po-mapping-knowledge` | confidential |
| TISAX label risk | B only | `account/ferrostahl/risks/tisax-label-status` | confidential |
| Why the transition to 3C happened (HANA failure as primary driver) | B | `account/ferrostahl/decisions/2026-07-15-it-services-tender` | confidential |
| SAP Service Transition green 21.0%; SEQ-Master Stabilisation amber 14.0% to 2027-06; Knowledge Transfer Programme amber 12.5%; Data Protection Alignment green 27.0%, DPA signed before first data access | B only | `account/ferrostahl/projects/sap-service-transition`, `account/ferrostahl/projects/seq-master-stabilisation`, `account/ferrostahl/projects/knowledge-transfer-programme`, `account/ferrostahl/projects/data-protection-alignment` | confidential |
| Risk-based approach to data protection (context for R8) | B | `account/ferrostahl/decisions/2026-07-15-risk-based-data-protection-approach` | confidential |
| Stable IT foundation, no experiments (design principle behind R9 answer) | A (no citation) | `account/ferrostahl/requirements/stability-requirement` | internal |

## 3C portfolio and commercial facts
| Claim | A/B | Concept ID | Sensitivity |
|---|---|---|---|
| RISEPath: readiness assessment with Readiness Check and custom code analysis ending in path recommendation (Bluefield/Brownfield/Greenfield); rehearsed cutover; automated testing; Tosca; maturity 10; owner Emeka Oyelaran; fixed price and T&M (T&M for exploratory assessments); "weekend-length downtime" target | A, B | `portfolio/sap/items/rise-path` | internal |
| CleanCore: usage-based classification retire/keep/remediate/move; maturity 8; owner Franziska Lechner | A, B | `portfolio/sap/items/clean-core` | internal |
| SAP portfolio boundary: long-term run not in 3C.SAP | B | `portfolio/sap/overview/portfolio-overview` | internal |
| AppRun: incident/problem/change/release, SAP Basis, monitoring, service transition with hypercare handover, delivery from Pune and Monterrey, Kraków major incident hub, governance cadence, maturity 10, owner Vikram Choudhary | A, B | `portfolio/operations/items/app-run` | internal |
| AppRun service levels: P1 15 min / 4 h, 24/7 for P1, availability 99.9% | A, B | `portfolio/operations/items/app-run-service-levels` | internal |
| AutonomousOps: P1 restore 1 h for covered runbook classes, maturity 3, pilot stage, owner Ayesha Siddiqui | A (option, no maturity value), B | `portfolio/operations/items/autonomous-ops` | internal |
| AppRun use case: SAP run after go-live with hypercare handover | A | `portfolio/operations/items/app-run-use-cases` | internal |
| FixedScope: milestones, acceptance, ten-working-day review, warranty 3-6 months, change requests answered in five working days, risk contingency 8-15%, term, risk allocation, maturity 10, owner Oliver Brennan | A (model only), B (ranges) | `portfolio/commercial-models/items/fixed-scope` | internal |
| OutcomeShare: base fee plus at-risk share, bonus-malus bands, quarterly settlement, independent verification, 15-30% at risk, maturity 5, owner Felix Ostermann | A (model only), B (ranges, maturity) | `portfolio/commercial-models/items/outcome-share` | internal |
| OutcomeShare mechanics: 3-5 year term, six-month stabilisation, 6-8 week baselining on 12-24 months data, base fee for full term, quarterly settlement | A (stabilisation, verification), B | `portfolio/commercial-models/items/outcome-share-contract-mechanics` | internal |
| OutcomeShare availability use case | B | `portfolio/commercial-models/items/outcome-share-use-cases` | internal |
| Commercial principles: EUR, indexation collar 2-5%, 30-day payment, rate bands, Deal Desk above EUR 1m, tiers 5m / 25m, Legal and Finance sign-off for non-standard terms | B only | `portfolio/commercial-models/overview/commercial-principles` | internal |
| TrustLayer: named accountable sign-off, evaluation harness, release gates, evidence packs; maturity 7; owner Margaux Delacroix | A (approach), B | `portfolio/ai/items/trust-layer` | internal |
| KnowledgeCore: permission-aware retrieval with source citations, golden-question evaluation, maturity 8, owner Sofía Castellanos | A, B | `portfolio/ai/items/knowledge-core` | internal |

## References used in A
| Claim | A/B | Concept ID | Sensitivity |
|---|---|---|---|
| Pharma validated conversion: validated test automation with electronic evidence, three full dress rehearsals, no post-go-live audit findings, go-live five months before deadline, 1,900 to 640 custom objects, 140 staff, 2023-2025 | A | `portfolio/sap/references/rise-path-pharma-validated-conversion` | internal |
| Automotive global template: 14 ECC to 1, 34 legal entities, six waves, downtime under 40 h per wave, 380 staff, 2022-2025 | A, B | `portfolio/sap/references/rise-path-automotive-global-template` | internal |
| Chemicals custom code: 38,000 objects classified, 62% retired, regression cycle 14 to 5 weeks, 55 staff, 2021-2023 | A | `portfolio/sap/references/clean-core-chemicals-custom-code-reduction` | internal |
| Automotive fixed-price ERP: eight cutovers within windows, cost within 1.5% of fixed price, change requests below 5%, 380 staff | A | `portfolio/commercial-models/references/fixed-scope-automotive-erp-migration` | internal |
| SAP AMS chemicals: 30 plants, tickets -34%, P1 incidents -58%, knowledge base and onboarding playbook, 180 staff, 2019-ongoing | A | `portfolio/operations/references/app-run-chemicals-sap-ams` | internal |
| Retail Bluefield waves: automated regression tests and reusable cutover runbooks | A | `portfolio/sap/references/rise-path-retail-bluefield-waves` | internal (found via search snippet; concept not opened in full) |
| Utility availability pilot: six-month pilot, capped bonus-malus bands, independent verification | A | `portfolio/commercial-models/references/outcome-share-utilities-availability-pilot` | internal |

## Release checks (items in A that need a human decision before sending)
| Item | Why |
|---|---|
| Reference to the framework rate card (slide 11) | Source is `confidential`; A shows no numbers. Insert only after approval. |
| Statement that SEQ-Master interface is "a file written every 15 seconds" | Source `account/ferrostahl/systems/sap-erp` is internal; the customer knows it, but confirm. |
| Team names (slide 9) | Source `account/ferrostahl/relationship/account-team` is internal. |

## Assumption / recommendation (no source)
- 25% at-risk share and its split 5/10/5/5; milestone split 15/20/20/20; single re-baselining gate at M1; corridor concept.
- Go/no-go rule: no cut-over before a rehearsal meets 4 h / 2 h; Oracle stays available until cut-over accepted.
- Pairing rule for knowledge areas; knowledge base hosted in a Ferrostahl-controlled environment; recorded sessions in first 15 working days.
- Description of where AI is used in analysis, testing, documentation and its human controls.
- D1 to D6 dependencies; joint change calendar; latest-start date concept.
- Optional automated-remediation pilot for Lot B.
- Lot C phase structure C1 to C4 and capped T&M; "usable with any provider" positioning.
- Risk register wording, ratings and owners by role.
- Settlement of at-risk share within 30 days (commercial principles state 30-day invoice payment; the settlement window is ours).
- Statement that quality-relevant test rule maps to our regression suite design.
