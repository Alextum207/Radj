# FS-IT-2026-117 - Internal bid note (3C INTERNAL - do not send)

Prepared as: Delphine Achterberg, Bid Manager Ferrostahl account team (persona `delphine`). Run: simulated skill execution via MCP tools (no LLM), 05.12.2026.

## 1. What we know beyond the RfP
- Our own HANA project is red, EUR 1.3m revenue, -4.0 % margin (negative euro result), 9 FTE; the bid assumed the existing documentation was right, but about half of the CDS views do not work and nobody can say which `account/ferrostahl/projects/sap-hana-migration` (confidential).
- CDS views: 40 delivered, about 20 functional, about 20 not, no tests, no documentation; root cause: views reference Oracle table names that differ on HANA; only Cemile Arslan knows which views work; HANA test instance has 512 GB RAM, considered under-dimensioned, never systematically tested `account/ferrostahl/risks/hana-migration-status-and-cds-views` (confidential).
- Transition has "no Plan B" (Klaus Hartmann); Frank Weber will intervene personally if it fails `account/ferrostahl/risks/transition-outcome` (confidential).
- Knowledge holders: success depends on Dieter Grossmann (SAP Basis) and Wolfgang Krause; Thomas Wagner calls knowledge transfer the single greatest transition risk `account/ferrostahl/risks/knowledge-holder-availability` (confidential). Access to the most experienced SAP administrator is limited; knowledge transfer programme amber `account/ferrostahl/projects/knowledge-transfer-programme` (confidential).
- Stakeholders `account/ferrostahl/relationship/customer-contacts-assessment` (confidential): Klaus Hartmann = most important day-to-day sponsor, expects hard facts and early problem reports; Frank Weber = final approval, high influence; Sevda Aksoy = process-driven, honest about risks, relies on us for technical depth; Markus Schneider = critical, doubts 3C on SEQ-Master; Ralf Zimmermann = fears security findings will be postponed; Jürgen Beck = DPA signature is precondition for data access.
- Competitors `account/ferrostahl/commercial/competitors` (confidential): the runner-up bidder (large S/4HANA reference base, aggressive fixed prices, runner-up in 2026 re-tender) is the likely second bidder.
- Customer strategy `account/ferrostahl/commercial/customer-strategy` (confidential): single strategic partner; after successful 2027 cut-over: further plants, group-wide S/4HANA template and SEQ-Master successor from 2028 → Lot C is the door to that.
- Existing SLA baseline: 99.5 %, P1 response 30 min, penalty clauses `account/ferrostahl/requirements/service-level-agreement` (internal) → RfP R10 raises the bar substantially.
- TISAX: open network-segmentation finding could cost the label; second trigger = 3C postponing security findings `account/ferrostahl/risks/tisax-label-status` (confidential).

## 2. How the bid uses it
- "Proof before promise" (M1 baseline, single re-baselining gate) neutralises the documentation risk that made our current project red; we never price the unknown CDS state.
- Bold commitment on R1/R3/R4 = exactly the topics Hartmann, Aksoy and Schneider worry about; verification by their own teams.
- R5: name two people per area → addresses the Grossmann/Krause dependency without naming them in A.
- R8 at M0 → speaks to Beck and Zimmermann.
- Lot C carefully but fully answered → positions us for the 2028 template decision.

## 3. Risks for 3C
- Delivery: 15-WD baseline with fee at risk while knowledge-holder access is limited.
- Commercial: account margin 14.3 % vs 20 % target; quoted fixed prices were calculated at ~EUR 720/day blended to match the previous provider; procurement benchmarks against incumbent daily benchmark `account/ferrostahl/commercial/commercial-terms` (confidential). Fixed-price HANA migration negative margin "not to be passed on to the customer before the first milestone review" (same source).
- R3 4 h downtime not documented anywhere in our portfolio (RISEPath: weekend-length; reference < 40 h per wave) `portfolio/sap/items/rise-path`, `portfolio/sap/references/rise-path-automotive-global-template` → kept as deviation D2.
- R10: AppRun standard 4 h restore / 99.9 % `portfolio/operations/items/app-run-service-levels` → deviation D4.
- OutcomeShare maturity 5/10; mechanics assume 3-5-year term, 6-month stabilisation, 12-24 months baseline data `portfolio/commercial-models/items/outcome-share`, `portfolio/commercial-models/items/outcome-share-contract-mechanics` → for Lot A the 20 % at-risk share is a non-standard term.

## 4. Approvals needed `portfolio/commercial-models/overview/commercial-principles`
- Deal Desk review (TCV > EUR 1m expected; tier by final TCV: Deal Desk lead ≤ EUR 5m, Commercial Board ≤ EUR 25m, ExCo > EUR 25m). TCV not yet calculated - to be set by deal desk.
- Legal + Finance sign-off: at-risk share/outcome baseline (R7), liability caps.
- Any rate below band or the up-to-6 % onshore discount `account/ferrostahl/commercial/commercial-terms` (confidential) → Deal Desk register.
- Risk contingency for Lot A within FixedScope band 8-15 % `portfolio/commercial-models/items/fixed-scope`; proposed re-baselining corridor = within that contingency band [Recommendation].
- Offering owners to confirm: Emeka Oyelaran (RISEPath, downtime), Vikram Choudhary (AppRun enhanced tier), Sofía Castellanos (KnowledgeCore handover), Felix Ostermann (OutcomeShare structure).

## 5. Must NOT go to the customer
- Our project health (red), margin (-4.0 %, negative euro result), effective rate, account margin 14.3 % / target 20 %, rate card and blended rates, negotiation room, incumbent benchmark.
- Stakeholder assessments and any opinion about named people (Weber, Hartmann, Wagner, Aksoy, Schneider, Zimmermann, Beck, etc.).
- The CDS view count split (~20/~20), the knowledge-holder names and their availability, the HANA test instance assessment.
- Competitor names and their positions; customer strategy for 2028.
- Internal approval tiers and thresholds.
- TISAX label risk assessment.
