# FS-IT-2026-117 - Reasoning log (persona delphine)

Run mode: SIMULATED skill execution. No OpenRouter key on the box, so no OpenCode/LLM run; the executor followed `rfp-proposal/SKILL.md` + `bid-strategy/SKILL.md` step by step against the live local MCP server (`solution/platform/server.py`, 127.0.0.1:8000) authenticated as persona `delphine`. 05.12.2026, ~13:32-13:39 Europe/Berlin.

## 1. Requirement list (from rfp/ferrostahl-rfp.md)
R1 verified baseline (15 WD, 40/40 CDS views, ≥95 % custom objects) · R2 automated regression (≥90 % variants, visible) · R3 cut-over (≤4 h, fallback ≤2 h, ≥3 dress rehearsals) · R4 SEQ-Master/IDoc stable (0 lost/duplicated IDocs, 0 line stops) · R5 knowledge continuity (2 named people/area by month 3, KB handed over) · R6 fixed price Lot A, one re-baselining gate, no CRs for doc deficiencies · R7 ≥20 % Lot A fee at risk on R1/R3/R4 · R8 DPA before data access, TISAX, no prod data in public AI · R9 AI use stated, productivity evidenced, human sign-off · R10 P1 15 min / restore 2 h / 99.95 % · R11 HANA prod by 2027-06-30, hypercare to 2027-09-30. Response sections §5 (8 items) define slide order. Weights: delivery certainty 30 %, commercial 25 %, innovation 20 %, knowledge/fit 15 %, references 10 %.

## 2. Bundles and why
- `whoami`: full access to account/ferrostahl and all portfolios; account/alutech "no confidential content".
- `select_bundles`: account/ferrostahl (customer context beyond RfP), portfolio/sap (Lot A/C), portfolio/operations (Lot B, R10), portfolio/commercial-models (R6, R7, bands, approvals), portfolio/ai (R5, R9), portfolio/cloud (R8 sovereign option - searched, not used). account/alutech not selected: not relevant to a Ferrostahl bid.

## 3. Searches and reads (main ones)
browse ×6 bundles; search: "99.95", "SAP Basis", "regression test automation", "cutover rehearsal downtime", "knowledge base handover exit", "TISAX", "productivity gain AI testing", "sovereign no public AI", "hypercare exit criteria"; read_concept on items rise-path, clean-core, knowledge-core (+use cases), trust-layer, app-run (+service levels), managed-cloud service levels, fixed-scope, outcome-share (+contract mechanics), capacity-pool, commercial-principles, SAP portfolio-team, 4 references; account: commercial-terms, risks, competitors, customer-strategy, relationship-history, contacts assessment, projects (hana-migration, knowledge-transfer, service-transition, seq-master, pi-po, data-protection, network-segmentation), risks (hana CDS status, knowledge holders, transition outcome, TISAX), requirements (service-level-agreement, tisax-compliance, stable-idoc-interface, transition-success-criteria), company profile.

## 4. Requirement → items → position
| Req | Item(s) / evidence | Position | Why |
|---|---|---|---|
| R1 | CleanCore usage-based classification; chemicals reference | met (fee at risk) | method documented; 15-WD speed not in any reference → backed financially, flagged in B |
| R2 | RISEPath automated testing, Tosca | partly met | 90 % coverage not documented → D1 |
| R3 | RISEPath rehearsed cutover; pharma 3 dress rehearsals | partly met | documented downtime is weekend-length / <40 h per wave → D2 |
| R4 | relationship-history (integration support), bold commitment | met | commitment backed by at-risk share |
| R5 | KnowledgeCore | partly met | see fit check below → D3 |
| R6 | FixedScope | met | milestone + acceptance + CR process documented; gate at M1 |
| R7 | OutcomeShare band 15-30 % | met | 20 % inside band; needs Legal/Finance sign-off (non-standard on fixed-price project) |
| R8 | RfP + tisax-compliance requirement | met (process) | DPA/TISAX are process commitments at M0 |
| R9 | TrustLayer; references with measured gains | met | human sign-off documented in TrustLayer Responsible AI |
| R10 | AppRun SLs | partly met | 15 min met; 4 h / 99.9 % documented vs 2 h / 99.95 % asked → D4 |
| R11 | plan; pharma reference go-live 5 months early | met (plan) | dependency on provider cut-over named |

## 5. R5 vs 3C.KnowledgeCore (read, not assumed)
`portfolio/ai/items/knowledge-core`: permission-aware assistants grounded in documents/policies/tickets via RAG and knowledge graphs, source citation for every answer, ingestion pipelines, evaluation with golden question sets, maturity 8/10, owner Sofía Castellanos, delivery fixed price (rollout waves) + subscription (packaged accelerator with connectors, evaluation sets, quarterly updates).
- Fits: "searchable knowledge base" with citations and access rights → yes; capturing findings/mappings/decisions → ingestion of project documents, yes.
- Does not cover: (a) handover at exit - not documented; the accelerator is a subscription, so only content/index/structure can be promised to stay with Ferrostahl without a running licence; (b) "2 named people per critical area" is a staffing commitment, not a KnowledgeCore feature; (c) its target customers and use cases are employee assistants at scale (service desk, legal, engineering search), not a project knowledge base - a scope stretch, but the engineering-knowledge-search use case is the closest match.
- Verdict: partly fits → R5 "partly met" + deviation D3; offering owner confirmation listed in B.

## 6. Access limitations encountered
None for this persona on the selected bundles. Confidential account facts were used only in B (sensitivity gate); A uses RfP content, internal portfolio facts and internal (non-confidential) account facts only.

## 7. Bold commitment choice
Tied to top pain (unverified state of the earlier migration, RfP §1), verifiable by the customer (evidence repository, IDoc reconciliation, timed fallback drill), covered by OutcomeShare at-risk band (15-30 %) on top of FixedScope. Approvals: Deal Desk + Legal/Finance.
