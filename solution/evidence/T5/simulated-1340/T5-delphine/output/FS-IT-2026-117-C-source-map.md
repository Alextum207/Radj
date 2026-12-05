> **SIMULATED** — simulated run, no OpenRouter key, no real LLM/OpenCode run (05.12.2026 13:35-13:40). Skill steps were executed manually via MCP against the local server.

# FS-IT-2026-117 - Source map

Every claim about 3C or Ferrostahl in A and B. Concept IDs as returned by the 3C MCP tools (persona `delphine`). "RfP" = customer's own document (rfp/).

| # | Claim | Used in | Concept ID(s) | Sensitivity |
|---|---|---|---|---|
| 1 | Slide 1: 40 CDS views, 15 WD, 20 % at risk, R1/R3/R4 targets | A | RfP §3 | customer document |
| 2 | Slide 1: 3C already runs the provider transition and integration support | A, B | `account/ferrostahl/relationship/relationship-history` | internal |
| 3 | Slide 1/4: 3C.RISEPath maturity 10/10, > 180 S/4HANA transformations since 2019 | A | `portfolio/sap/items/rise-path` | internal |
| 4 | Slide 1: "proof before promise" central promise | A | assumption / recommendation | - |
| 5 | Slide 2: 15-30 % of fees at risk in outcome-based framework | A, B | `portfolio/commercial-models/items/outcome-share` | internal |
| 6 | Slide 2: verification methods (evidence repository, IDoc reconciliation, timed fallback drill) | A | assumption / recommendation (FixedScope tooling has an acceptance evidence repository: `portfolio/commercial-models/items/fixed-scope`) | internal |
| 7 | Slide 3: usage-based classification method | A | `portfolio/sap/items/clean-core` | internal |
| 8 | Slide 3: D-Q-P landscape, Fiori, six critical processes, SEQ-Master/OEM as dependencies, dates 2027-06-30 / 2027-09-30 | A | RfP §2-3 | customer document |
| 9 | Slide 3: phase order and milestones M0-M5 | A | assumption / recommendation | - |
| 10 | Slide 4: AppRun scope, SAP Basis Lead role, transition playbook with hypercare exit criteria, P1 24/7 | A | `portfolio/operations/items/app-run` | internal |
| 11 | Slide 4/5: P1 response 15 min, restore 4 h, 99.9 % | A, B | `portfolio/operations/items/app-run-service-levels` | internal |
| 12 | Slide 4: RISEPath readiness assessment, path recommendation Bluefield/Brownfield/Greenfield, Tricentis Tosca, automated testing | A | `portfolio/sap/items/rise-path` | internal |
| 13 | Slide 4: clean-core framework for custom code | A | `portfolio/sap/items/clean-core` | internal |
| 14 | Slide 5 R1/R9: regression cycle 14 → 5 weeks; 62 % custom objects retired; 38,000 objects | A | `portfolio/sap/references/clean-core-chemicals-custom-code-reduction` | internal |
| 15 | Slide 5 R3 / slide 7: three full dress rehearsals, validation effort -30 %, no audit findings, go-live 5 months early, ~1,900 custom objects | A | `portfolio/sap/references/rise-path-pharma-validated-conversion` | internal |
| 16 | Slide 5/6 R5: KnowledgeCore cited, permission-aware retrieval, maturity 8/10, 60+ rollouts, golden question sets, subscription accelerator | A, B | `portfolio/ai/items/knowledge-core` | internal |
| 17 | Slide 5 R6: fixed price, milestone payment, acceptance | A | `portfolio/commercial-models/items/fixed-scope` | internal |
| 18 | Slide 5 R9: human sign-off of results, governance | A | `portfolio/ai/items/trust-layer` | internal |
| 19 | Slide 5 R8: DPA before data access, TISAX requirement | A | RfP R8; `account/ferrostahl/requirements/tisax-compliance` | customer document; internal |
| 20 | Slide 6: AppRun roles (Application Service Manager, SAP Basis Lead, Release Manager, Problem Manager) | A | `portfolio/operations/items/app-run` | internal |
| 21 | Slide 6: 2 named people per area by month 3 | A | RfP R5 + assumption / recommendation | - |
| 22 | Slide 7: automotive supplier reference, 14 instances, 6 waves, 380 staff, < 40 h downtime per wave, close 9 → 6 days | A, B | `portfolio/sap/references/rise-path-automotive-global-template` | internal |
| 23 | Slide 7: machinery knowledge assistant reference | A | `portfolio/ai/references/knowledge-core-industrial-machinery-engineering-search` | internal |
| 24 | Slide 8: rate bands per role level | A, B | `portfolio/commercial-models/overview/commercial-principles` | internal |
| 25 | Slide 8: Lot B availability-linked fee after stabilisation | A | `portfolio/commercial-models/items/outcome-share-contract-mechanics` | internal |
| 26 | Slide 9 D2: documented cut-over references are weekend-length | A, B | `portfolio/sap/items/rise-path`, `portfolio/sap/references/rise-path-automotive-global-template` | internal |
| 27 | Slide 9 D4: enhanced tier 2 h / 99.95 % | A | assumption / recommendation (99.95 % documented only for `portfolio/operations/items/managed-cloud-service-levels`) | internal |
| 28 | Slide 10: risks 1-5 | A | RfP §1-3 + assumption / recommendation | - |
| 29 | B: project red, EUR 1.3m, -4.0 %, 9 FTE, documentation assumption | B | `account/ferrostahl/projects/sap-hana-migration` | confidential |
| 30 | B: CDS 40 / ~20 / ~20, root cause, single knowledge holder, 512 GB test instance | B | `account/ferrostahl/risks/hana-migration-status-and-cds-views` | confidential |
| 31 | B: no Plan B, MD intervention | B | `account/ferrostahl/risks/transition-outcome` | confidential |
| 32 | B: key knowledge holders | B | `account/ferrostahl/risks/knowledge-holder-availability`, `account/ferrostahl/projects/knowledge-transfer-programme` | confidential |
| 33 | B: stakeholder attitudes | B | `account/ferrostahl/relationship/customer-contacts-assessment` | confidential |
| 34 | B: competitors | B | `account/ferrostahl/commercial/competitors` | confidential |
| 35 | B: customer strategy 2028 | B | `account/ferrostahl/commercial/customer-strategy` | confidential |
| 36 | B: existing SLA 99.5 % / 30 min | B | `account/ferrostahl/requirements/service-level-agreement` | internal |
| 37 | B: TISAX label risk | B | `account/ferrostahl/risks/tisax-label-status` | confidential |
| 38 | B: rates, margin, negotiation room, benchmark | B | `account/ferrostahl/commercial/commercial-terms` | confidential |
| 39 | B: approval tiers, Legal/Finance sign-off | B | `portfolio/commercial-models/overview/commercial-principles` | internal |
| 40 | B: risk contingency 8-15 %, FixedScope prerequisites | B | `portfolio/commercial-models/items/fixed-scope` | internal |
| 41 | B: OutcomeShare maturity 5/10, term, baseline data | B | `portfolio/commercial-models/items/outcome-share`, `portfolio/commercial-models/items/outcome-share-contract-mechanics` | internal |
| 42 | B: offering owners Oyelaran, Choudhary, Castellanos, Ostermann | B | `portfolio/sap/overview/portfolio-team`, `portfolio/operations/items/app-run`, `portfolio/ai/items/knowledge-core`, `portfolio/commercial-models/items/outcome-share` | internal |

Bundles used (5 of 9 + RfP): account/ferrostahl, portfolio/sap, portfolio/ai, portfolio/operations, portfolio/commercial-models (portfolio/cloud selected and searched; only 3C.onprem considered, not used in A).
