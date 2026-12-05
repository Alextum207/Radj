# Reasoning File: Ferrostahl RfP FS-IT-2026-117 (SAP Core Completion)

## 1. Requirement List & Mapping
- **R1: Verified baseline** (100% of 40 CDS views, >=95% custom objects classified within 15 working days). *Position: Met*. Backed by `portfolio/sap/items/rise-path` and `account/ferrostahl/projects/sap-hana-migration`.
- **R2: No silent regressions** (automated regression tests covering >=90% of critical processes before quality/cut-over). *Position: Met*. Backed by `portfolio/sap/references/rise-path-pharma-validated-conversion` and `portfolio/sap/items/rise-path`.
- **R3: Cut-over** (downtime <=4 hours, fallback <=2 hours, >=3 full dress rehearsals). *Position: Met*. Backed by `portfolio/sap/references/rise-path-automotive-global-template` and `portfolio/sap/items/rise-path`.
- **R4: Do not touch what works** (SEQ-Master and IDoc flows stable, 0 lost/duplicated IDocs, 0 interface line stops). *Position: Met*. Backed by `portfolio/sap/items/clean-core`, `account/ferrostahl/integrations/edi-to-sap`, and `account/ferrostahl/requirements/stable-idoc-interface`.
- **R5: Knowledge continuity** (critical areas known by >=2 named people by month 3, knowledge base handover). *Position: Met*. Backed by `account/ferrostahl/projects/knowledge-transfer-programme` and `portfolio/sap/items/rise-path`.
- **R6: Price certainty** (binding fixed price for Lot A with milestones tied to evidence, re-baselining allowed once at single evidence gate). *Position: Met*. Backed by `portfolio/commercial-models/items/fixed-scope`.
- **R7: Skin in the game** (>=20% of Lot A fee at risk on R1, R3, R4). *Position: Met*. Backed by `portfolio/commercial-models/items/outcome-share` and `portfolio/commercial-models/items/fixed-scope`.
- **R8: Security and data protection** (DPA signed, TISAX compliance, no production data in public AI). *Position: Met*. Backed by `account/ferrostahl/processes/data-processing-agreement`, `account/ferrostahl/requirements/tisax-compliance`, and `portfolio/operations/items/shield-ops`.
- **R9: Smart delivery, safe delivery** (AI/automation in analysis/testing, productivity gain stated, human sign-off on every decision). *Position: Met*. Backed by `portfolio/sap/items/autonomous-erp` and `portfolio/sap/items/rise-path`.
- **R10: Run quality (Lot B)** (24/7 coverage, P1 response 15 min, restore 2 hours, availability >=99.95%/month). *Position: Met*. Backed by `portfolio/operations/items/app-run` and `portfolio/operations/items/app-run-service-levels`.
- **R11: Timeline** (production on HANA by 2027-06-30, hypercare until 2027-09-30). *Position: Met*. Backed by `account/ferrostahl/projects/sap-hana-migration`.

## 2. Bundles Used and Why
- `account/ferrostahl`: Full access account bundle providing customer-specific IT landscape, risks, projects, decisions, stakeholder context, and integration details.
- `portfolio/sap`: SAP portfolio offering items (`portfolio/sap/items/rise-path`, `portfolio/sap/items/clean-core`, `portfolio/sap/items/autonomous-erp`) and verified references (automotive, pharma, logistics).
- `portfolio/commercial-models`: Commercial structures (`portfolio/commercial-models/items/fixed-scope`, `portfolio/commercial-models/items/outcome-share`) for fixed pricing, milestone acceptance, and at-risk fee mechanisms.
- `portfolio/operations`: Operations portfolio (`portfolio/operations/items/app-run`, `portfolio/operations/items/app-run-service-levels`) for Lot B managed operations.

## 3. Searches and Findings
- Searched `account/ferrostahl` for HANA migration status, risks, and stakeholder profiles. Found that the previous HANA migration attempt stalled due to incomplete CDS views and team frustration (`account/ferrostahl/risks/hana-migration-status-and-cds-views`, `account/ferrostahl/risks/hana-team-staffing`), making a rigorous, automated baseline assessment (R1) essential.
- Searched `portfolio/sap` for enterprise transformation references confirming multi-country/validated conversions (`portfolio/sap/references/rise-path-automotive-global-template`, `portfolio/sap/references/rise-path-pharma-validated-conversion`).
- Searched `portfolio/commercial-models` for contract frameworks ensuring fixed price and skin-in-the-game mechanics (`portfolio/commercial-models/items/fixed-scope`, `portfolio/commercial-models/items/outcome-share`).

## 4. Access Limitations Met
- Full access to `account/ferrostahl` and all required portfolio bundles was granted and utilized. No restricted or inaccessible content encountered.
