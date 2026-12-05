# Internal Bid Note: Ferrostahl RfP FS-IT-2026-117 (SAP Core Completion)

## 1. Customer Context & Background Beyond RfP
- **LogiCore & Previous Migration Failure:** Ferrostahl operates LogiCore on an Oracle database since 2001 (`account/ferrostahl/it/it-landscape`). The previous attempt to migrate to SAP HANA stalled and left incomplete Core Data Services (CDS) views, leading to project cancellation and team friction (`account/ferrostahl/processes/hana-migration`, `account/ferrostahl/risks/hana-migration-status-and-cds-views`).
- **Stakeholder Dynamics:** 
  - Klaus Hartmann (Head of Procurement) is driving the re-tendering and demands strict accountability (`account/ferrostahl/people/klaus-hartmann`).
  - Frank Weber (Managing Director) sponsors the transition and insists on absolute operational stability (`account/ferrostahl/people/frank-weber`).
  - Thomas Wagner (IT Leader) manages day-to-day IT counterpart duties (`account/ferrostahl/people/thomas-wagner`).
  - Sevda Aksoy (Transition Manager) oversees the provider handover (`account/ferrostahl/people/sevda-aksoy`).
  - Cemile Arslan (Developer) led incumbent HANA development; staff turnover and frustration have affected team continuity (`account/ferrostahl/people/cemile-arslan`, `account/ferrostahl/risks/hana-team-staffing`).
- **Running 3C Projects at Ferrostahl:**
  - SAP Service Transition (`account/ferrostahl/projects/sap-service-transition`): Revenue EUR 1.6M, 21% contribution margin, green health.
  - SAP HANA Migration (`account/ferrostahl/projects/sap-hana-migration`): Revenue EUR 1.3M, -4% contribution margin, team size 9, red health due to incomplete legacy artefacts.
  - SEQ-Master Stabilisation (`account/ferrostahl/projects/seq-master-stabilisation`): Revenue EUR 1.3M, 14% contribution margin, amber health.

## 2. How the Bid Uses This Knowledge
- We address the core fear of a "failed migration" head-on by structuring Lot A around an aggressive, automated baseline assessment (R1) that classifies all 40 CDS views and custom objects within 15 working days (`portfolio/sap/items/rise-path`).
- We protect the sensitive SEQ-Master interface and OEM IDoc flows (R4) by leveraging clean-core governance and avoiding direct intrusive changes to running production machinery (`portfolio/sap/items/clean-core`, `account/ferrostahl/integrations/edi-to-sap`).
- We satisfy procurement's demand for skin in the game (R7) using 3C's `portfolio/commercial-models/items/outcome-share` combined with `portfolio/commercial-models/items/fixed-scope`.

## 3. Risks for 3C
- **Delivery Risk:** Incomplete legacy CDS views and undocumented custom code could cause scope creep during the 15-day baseline audit (`account/ferrostahl.risks/hana-migration-status-and-cds-views`). Mitigation: Strict scope boundaries and single re-baselining gate under `portfolio/commercial-models/items/fixed-scope`.
- **Commercial Risk:** Lot A currently carries a negative contribution margin (-4%) in baseline project tracking (`account/ferrostahl/projects/sap-hana-migration`). Putting 20% of the fee at risk (R7) increases financial exposure if remediation requires extensive custom code rebuilding.
- **Reputational Risk:** Ferrostahl supplies automotive OEMs under strict TISAX audits (`account/ferrostahl/profile/company-profile`). Any line stop caused by interface disruption during cut-over would severely impact 3C's standing.

## 4. Required Approvals
- **Deal Size & Margin Approval:** Total contract value exceeds EUR 1.3M for Lot A, requiring executive deal desk sign-off due to the negative contribution margin history (`account/ferrostahl/projects/sap-hana-migration`).
- **Risk-Sharing Approval:** 20% fee-at-risk mechanism (R7) requires commercial director approval under `portfolio/commercial-models/overview/commercial-principles`.
- **Legal & Compliance Sign-off:** Data Processing Agreement (Art. 28 GDPR) and TISAX compliance controls must be formally signed off by the 3C legal and security teams prior to data access (`account/ferrostahl/processes/data-processing-agreement`).

## 5. MUST NOT GO TO THE CUSTOMER (Confidential Internal Data)
- **Internal Financials:** Lot A contribution margin (-4%) and SAP Service Transition margin (21%) (`account/ferrostahl/projects/sap-hana-migration`, `account/ferrostahl/projects/sap-service-transition`).
- **Stakeholder Assessments:** Internal interview notes and stakeholder friction ratings regarding Cemile Arslan, Klaus Hartmann, and Frank Weber (`account/ferrostahl/risks/hana-team-staffing`, `account/ferrostahl/people/cemile-arslan-assessment`).
- **Internal Risk Views:** Confidential account risk registers and internal appraisals of incumbent provider performance.
- **Internal Rate Cards & Cost Structures:** 3C internal resource cost allocations and margin thresholds.
