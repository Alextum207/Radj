# B - Internal bid note: RfP FS-IT-2026-117 (Ferrostahl, SAP Core Completion)

**INTERNAL - 3C only. Contains confidential account content. Never forward to the customer.**
Prepared by the Bid Manager, Ferrostahl account team. Source map: `FS-IT-2026-117-C-source-map.md` (rows are quoted as C<n>). Response due 2026-12-18, 12:00 CET; the question period closed 2026-12-04 (`rfp/ferrostahl-rfp.md#header`).

Access: the account bundle `account/ferrostahl` is fully available to this user (Own account team), so this note uses the full customer picture. Selected bundles used: `account/ferrostahl`, `portfolio/sap`, `portfolio/cloud` (selected at start), plus `portfolio/operations`, `portfolio/commercial-models`, `portfolio/ai` (added at the user's explicit request in this session). `account/alutech` was not used and is not needed.

## 0. Bottom line

**Documented facts**
- The RfP asks for a binding fixed price, 20% of the Lot A fee at risk, and targets (R3: 4 h downtime, 2 h fallback; R4: zero IDoc loss; R10: P1 restore 2 h, 99.95%) for which our knowledge bundles hold no matching result (`rfp/ferrostahl-rfp.md#R3`, `#R4`, `#R7`, `#R10`; C5, C6, C9, C12).
- 3C already runs a fixed-price HANA migration at this customer that is red and loss-making, because the bid was based on documentation that does not reflect the real state of the CDS views (`account/ferrostahl/projects/sap-hana-migration`, `account/ferrostahl/risks/hana-migration-status-and-cds-views`; C60, C61).

**Our recommendation**
- Bid, but do not repeat the pricing mechanism of the running contract. Verify first (M1 baseline in 15 working days), lock the fixed price at an evidence gate (G1), put the at-risk fee on the part we can evidence (R1) and tie R3 to rehearsal figures. This is what A says (C77, C78).
- All eleven requirements are positioned **partly met** in A. Not one "met" can be claimed at requirement level from documented results; some sub-targets are met (P1 response 15 min; three dress rehearsals; 24/7 P1) and are named.
- Central promise (two sentences): within 15 working days of kick-off Ferrostahl holds a verified, re-runnable classification of all 40 CDS views and at least 95% of in-scope custom objects, with 3C's fee at risk on it. On that evidence we lock a milestone-based fixed price and bring LogiCore to HANA by 2027-06-30 without touching SEQ-Master or the OEM IDoc flows.

## 1. What we know beyond the RfP

### 1.1 History and running projects
- **The running HANA project is the central fact.** 3C completes the migration "on a fixed-price basis" (period 2026-10 to 2027-09, revenue EUR 1.3m, 9 FTE, delivery status red, contribution margin -4.0% / EUR -52k, effective rate about EUR 722/day). About half of the planned CDS views are not functional "and nobody can say which ones"; rework and re-analysis already consumed the contingency; the fixed price assumed much higher reuse (`account/ferrostahl/projects/sap-hana-migration`; C60).
- Status of the 40 CDS views: about 20 functional, about 20 not; no tests, no documentation; main cause: views reference tables that exist on Oracle with different names on HANA; status of each view is not formally recorded; "3C prepared its offer on the basis of the existing documentation, which does not reflect the actual state" (`account/ferrostahl/risks/hana-migration-status-and-cds-views`; C61). The decision to abandon the broken views left it undocumented which work (`account/ferrostahl/decisions/2026-07-15-cds-views-development`; C72).
- Earlier attempt: described as failed by several interviewees, a business case that was no longer tenable, three of five team members quit, no proper handover (`account/ferrostahl/risks/hana-migration-project-outcome`; C62). It was the primary driver for re-tendering IT services, which is why 3C is the provider (`account/ferrostahl/decisions/2026-07-15-it-services-tender`; C75).
- Other 3C engagements at the account: SAP service transition green (margin 21.0%), knowledge transfer programme amber (margin 12.5%, limited access to the most experienced SAP administrator) (`account/ferrostahl/projects/sap-service-transition`, `account/ferrostahl/projects/knowledge-transfer-programme`; C74).
- Relationship: 3C won the re-tender in 2026 (`account/ferrostahl/relationship/relationship-history`; C54).

### 1.2 Stakeholders and politics
- RfP issuers: Klaus Hartmann (Head of Procurement), Thomas Wagner (IT Leader), Sevda Aksoy (Transition Manager) (`rfp/ferrostahl-rfp.md#header`; C1).
- Budget and decision logic: SAP HANA migration budget EUR 2.4m; "approved only with a fixed price after the earlier attempt wasted budget, procurement wants a cost guarantee"; the S/4HANA conversion is expected to be tendered separately in 2028; transition budget EUR 4.2m with "no cost overrun accepted"; the managing director "intends to intervene personally if the cut-over fails" (`account/ferrostahl/initiatives/initiatives-assessment`; C65). There is "no Plan B" for the transition (`account/ferrostahl/risks/transition-outcome`; C70).
- Customer strategy: consolidate suppliers behind one partner, freeze optional IT spending until the SAP transition is stable, extend the partner model after a successful 2027 cut-over, evaluate a group-wide S/4HANA template and a SEQ-Master successor from 2028; "innovation budgets follow only once TISAX is secured and operations run without incidents" (`account/ferrostahl/commercial/customer-strategy`; C66).
- Competition: the RfP goes to 3C and one further invited bidder (not named). The competitor concept lists Orvanta Transformation Partners as runner-up of the 2026 re-tender with "aggressive fixed-price offers" and a large S/4HANA reference base (`account/ferrostahl/commercial/competitors`; C67). That Orvanta is the second bidder is **not documented**; do not assume it.
- Incumbent SLA: 99.5% availability, 30-minute P1 response (`account/ferrostahl/requirements/service-level-agreement`; C58); IT leader says it is not enforced in practice and hopes the new provider is stricter (`account/ferrostahl/risks/sla-enforcement`; C71). R10 (15 minutes, 2 h, 99.95%) is a visible step up from today.
- Key-person dependencies on the incumbent side (SAP Basis, HANA knowledge) with no documented mitigation (`account/ferrostahl/risks/knowledge-holder-availability`, `account/ferrostahl/risks/sap-basis-knowledge-continuity`, `account/ferrostahl/risks/hana-team-staffing`; C63, C69). The knowledge transfer is a mandatory tender requirement (`account/ferrostahl/processes/sap-basis-knowledge-transfer`; C57).
- Change control: changes are made directly on production without testing or release approval and this is tolerated (`account/ferrostahl/risks/production-change-control`; C73). Relevant for R2, R3 and for how rehearsals are accepted.

### 1.3 How the bid uses it (A shows only the non-confidential form)
| Insight (source) | Use in the bid | What A says |
|---|---|---|
| Existing documentation does not reflect the real CDS state (C60, C61); the RfP admits the same in neutral words (C17) | Baseline first, price lock after (M1, G1); scope boundary = baseline inventory | "documentation describes the intended, not a verified state"; fixed price after a signed-off baseline |
| Procurement wants a cost guarantee and fixed price (C65); RfP R6 (C8) | Binding price at G1 with a corridor; change-request waiver only for the baseline inventory | Deviation R6 (a) and (b) |
| Running contract lost money on reuse assumptions (C60) | Do not carry reuse assumptions into Lot A; price on classified objects | Not mentioned |
| No Plan B, MD intervenes (C70, C65) | Strong, specific, verifiable commitment; rehearsals; no experiments | Bold Commitment; R9 governance; "no experiments" (C51) |
| Supplier consolidation and innovation budgets deferred (C66) | Keep AI/innovation modest and governed (R9); Lot C as 2028 positioning | R9 "gain stated after baseline"; Lot C built on Lot A data |
| Weighted criteria: delivery certainty 30% (C16) | Lead with evidence and rehearsal | Slide order and Bold Commitment |
| Incumbent SLA not enforced (C71) | SLA credibility: promise only what AppRun documents; offer a priced option | R10 "not met" for restore and availability |

## 2. Risks for 3C

### 2.1 Commercial
1. **The R6 clause "no change requests for deficiencies in existing migration documentation" is exactly the loss mechanism of the running contract** (C8, C60, C61). Accepting it without a baseline boundary would repeat the loss. Mitigation in A: acceptance only for everything in the M1 baseline inventory; objects outside it are handled at G1. Needs Deal Desk plus Legal and Finance sign-off (non-standard term; C34).
2. **R7 at-risk share (at least 20% of the Lot A fee) on R1, R3 and R4**: R3 and R4 are not evidenced by any documented 3C result (C5, C6; reasoning file rows R3 and R4). A ties the R3 share to figures fixed at G1 and accepts 0/0 on R4. Recommendation: weight the at-risk share toward R1 and the G1-anchored R3; the split is **to be set by the Deal Desk**.
3. **Model mechanics do not fully cover R7.** 3C.FixedScope covers milestones and acceptance (maturity 10/10) but its standard has change requests and needs a signed-off baseline first (C25, C26). 3C.OutcomeShare indicates 15-30% of fees at risk (C29) - the RfP's 20% sits inside that range - but its mechanics are three to five year terms, a six-month stabilisation before outcome fees, a baseline phase of six to eight weeks from 12-24 months of data signed by client finance, and quarterly settlement (C30); its maturity is 5/10 (C29). So the Lot A at-risk construct is **not covered by a documented model as it stands**; it is a tailored hybrid. Covered: milestone payments and a documented at-risk range. Not covered: project-length at-risk settlement against a 15-working-day measurement. Needed: Deal Desk review plus Legal and Finance sign-off for outcome baselines (C34).
4. **Lot B availability-linked fee**: OutcomeShare for 3C.AppRun has the prerequisite of ticket and release data covering at least 12 months (C31); a HANA-based LogiCore has no such history, and incumbent data availability is not documented. A therefore starts the element only after a baseline is agreed (C79).
5. **Pricing level.** Quoted fixed prices at the account were calculated on a blended rate of about EUR 720/day "to match the previous provider's price level"; the incumbent's blended rate is benchmarked at about EUR 780/day; our account blended rate is EUR 860/day; target contribution margin 20%, actual FY2026 to date 14.3% (`account/ferrostahl/commercial/commercial-terms`; C64). The FixedScope indicative range is blended EUR 650-1,050/day plus 8-15% risk contingency (C27). Do **not** price Lot A on the 720/day logic; the Deal Desk sets price and contingency after the baseline logic is agreed.
6. **Rate card and day rates.** The RfP wants day rates and location mix stated (C14). The account rate card is confidential (C64) and is therefore not printed in A; A carries Deal Desk placeholders. Account rate card for the Deal Desk: offshore specialist EUR 380/day; nearshore consultant EUR 620/day; onshore consultant EUR 1,050/day; onshore senior consultant EUR 1,380/day; onshore solution architect EUR 1,620/day; framework: 4% volume rebate on T&M above EUR 5m per year; indexation capped at 3% (C64). Negotiation room "up to a further 6% discount on onshore rates if the managed run phase is awarded" (C64). The Deal Desk decides whether to use it; do not signal it.
7. **Interaction with the running contract.** The running HANA project (EUR 1.3m revenue, 2026-10 to 2027-09; C60) overlaps in time and scope with Lot A (production by 2027-06-30, hypercare to 2027-09-30; C13). How Lot A relates to it (replace, credit, parallel) is **not documented**. "The shortfall is not to be passed on to the customer before the first milestone review" (C64), and the planned decision falls before that review (C1). Risk of double billing perception or of a hidden re-pricing of the running contract through Lot A. Needs a clear decision by the Client Partner and the Deal Desk before submission. A flags the question neutrally (slide "Clarifications").
8. **Deal size is not documented.** The customer's budget for the HANA migration is EUR 2.4m (C65). Total contract value including Lot B (multi-year) and Lot C is not documented; the approval tier follows total contract value (C34). The tier is **to be set by the Deal Desk**.

### 2.2 Delivery
- **R1 in 15 working days** for all 40 views plus at least 95% of the custom objects: method documented (C20, C21), duration for this estate not documented. A may be right to promise it because classification does not need the views to work; but data access (M0) and expert access are dependencies (C26); the knowledge of which views work sits with one developer at the incumbent (C63, C74).
- **R3 downtime 4 h / fallback 2 h:** no documented DB-migration figure; our reference cutovers are S/4HANA conversion waves with under 30 h and under 40 h per wave and a weekend-length outage (C23, C24, C19). A defers the figures to G1.
- **R4 zero IDoc loss and zero line stops:** only a 52% reduction of interface incidents documented in a comparable service (C39). SEQ-Master is described as undocumented and untested (C76), and knowledge about it is a documented key-person dependency (C69); we must not touch it.
- **Test instance:** the HANA test instance has 512 GB of RAM (C56), and an interviewee considers it under-dimensioned (C61). Sizing of the target landscape and who pays is **not documented** and is a likely scope and price driver.
- **Timeline collision:** provider cut-over early 2027 (C17) and production by 2027-06-30 (C13); the data in our account concepts goes stale after 2027-05-17 (metadata `stale_after` of several confidential concepts, e.g. C60, C64), i.e. before go-live. Re-verify before contract signature.
- **Lot B:** AppRun is documented at P1 restore 4 h and 99.9% (C36). The stretch to 2 h and 99.95% has no documented approval rule or price in the selected bundles; the 99.95% in `portfolio/operations/items/managed-cloud-service-levels` is a different service class (C37).
- **Key-person dependency on our side:** delivery team names are not documented. R5 asks for two named people per critical area by month 3 (C7).

### 2.3 Reputational
- Second failure on HANA at a customer where the managing director has said he will intervene (C65, C70) and where 3C is already the incumbent of the running red project (C60). A over-promise would be worse than a partial position.
- 3C is "current provider" and bidder at the same time (RfP header; C1): the customer sees 3C's current results. Any statement in A that contradicts the customer's own experience of the running project would be damaging; A is therefore factual and avoids claims of comparable HANA completions.
- The RfP phrase "unsupported superlatives ... will be scored down" (`rfp/ferrostahl-rfp.md#6-evaluation`; C16): A avoids them.

## 3. Approvals needed (documented rules only)

| Trigger | Rule (source) | Applies here |
|---|---|---|
| Offer above EUR 1m total contract value | Deal Desk reviews every offer above EUR 1m (C34, `portfolio/commercial-models/overview/commercial-principles`) | Yes, expected (the customer's HANA budget alone is documented as EUR 2.4m; C65) |
| Every deviation from the rate bands | Deal Desk review (C34) | To be checked once rates are set by the Deal Desk |
| Approval tier by total contract value | Deal Desk lead up to EUR 5m; Commercial Board up to EUR 25m; Executive Committee above EUR 25m (C34) | TCV not documented: **to be set by the Deal Desk** |
| Non-standard terms (liability caps, financing, outcome baselines) | Legal and Finance sign-off (C34) | R7 at-risk share with a baseline; R6 single re-baselining gate and the change-request waiver; Lot B availability-linked fee; any liability cap or penalty beyond the framework |
| Pricing exceptions | Logged in the Deal Desk register, reviewed quarterly (C34) | If any |
| SLA stretch (P1 restore 2 h, availability 99.95%) | **Not documented in the selected bundles** which role approves; owners to consult: Offering Owner of 3C.AppRun, Vikram Choudhary (C35); Operations portfolio owner Grzegorz Nowicki (bundle catalogue). The bundle that would hold such a rule: `portfolio/operations` | Yes, for any priced option in Lot B |
| Tailoring OutcomeShare to a project-length at-risk fee | Consult Offering Owner of 3C.OutcomeShare, Felix Ostermann (C29); of 3C.FixedScope, Oliver Brennan (C25) | Yes (consultation, not a documented approval) |

## 4. Open points before submission
1. Questions to the customer closed on 2026-12-04 (C1). Decide whether to send the clarifications of the last slide anyway or to state them as assumptions (as A does).
2. Deal Desk to insert all prices, the at-risk split, the cap and the corridor in A (slide "Commercial proposal"). Remove the draft banner on slide 1 afterwards.
3. Confirm that the 15-working-day commitment can be staffed from kick-off day with data access already granted (M0 before kick-off).
4. Clarify the relation of Lot A to the running migration contract (2.1 no. 7).
5. Obtain the named delivery team (R5) and the controls evidence pack (R8) from the delivery side.
6. Confirm the SAP release of LogiCore (not documented in the selected bundles; the RISEPath value proposition refers to ECC maintenance ending in 2027, C18). Likely holder: `account/ferrostahl` once the baseline exists.

## 5. Must NOT go to the customer
These categories, with the concepts they come from, stay out of A and out of any customer conversation. No values are repeated here beyond what B needs.

1. **Status, health and financials of 3C's running HANA project and other engagements**: revenue, margin, red/amber/green status, effective rate (`account/ferrostahl/projects/sap-hana-migration`, `account/ferrostahl/projects/sap-service-transition`, `account/ferrostahl/projects/knowledge-transfer-programme`; C60, C74).
2. **The internal view of the CDS views and the HANA history**: share of non-functional views, causes, test instance sizing opinion, how the earlier project is judged (`account/ferrostahl/risks/hana-migration-status-and-cds-views`, `account/ferrostahl/risks/hana-migration-project-outcome`, `account/ferrostahl/decisions/2026-07-15-cds-views-development`, `account/ferrostahl/risks/systems-and-processes-documentation`; C61, C62, C72, C76). In A the customer's own RfP wording is used instead.
3. **Account prices, rates, margins, negotiation room, benchmarks against the incumbent** (`account/ferrostahl/commercial/commercial-terms`; C64), and the Deal Desk register content.
4. **3C's own pricing bands and approval thresholds and tiers**, indicative at-risk ranges and contingencies of the commercial models (`portfolio/commercial-models/overview/commercial-principles`, `portfolio/commercial-models/items/fixed-scope`, `portfolio/commercial-models/items/outcome-share`, `portfolio/commercial-models/items/outcome-share-contract-mechanics`; C27, C29, C30, C34).
5. **Customer-internal budgets, sourcing intent and strategy as known to 3C**: budgets, 2028 tender expectation, innovation freeze (`account/ferrostahl/initiatives/initiatives-assessment`, `account/ferrostahl/commercial/customer-strategy`; C65, C66).
6. **Competitor information** (`account/ferrostahl/commercial/competitors`; C67).
7. **People assessments and opinions about people**: all `*-assessment` stakeholder concepts of the account bundle, statements about named individuals' cooperation or reliability, and key-person dependency details (`account/ferrostahl/risks/knowledge-holder-availability`, `account/ferrostahl/risks/sap-basis-knowledge-continuity`, `account/ferrostahl/risks/hana-team-staffing`; C63, C69). These were not opened for this note beyond the risk records above.
8. **3C's internal risk views about the customer**: no Plan B, personal intervention of the managing director, SLA not enforced, tolerated unapproved production changes (`account/ferrostahl/risks/transition-outcome`, `account/ferrostahl/risks/sla-enforcement`, `account/ferrostahl/risks/production-change-control`, `account/ferrostahl/commercial/risks`; C68, C70, C71, C73).
9. **Why the provider was changed** (`account/ferrostahl/decisions/2026-07-15-it-services-tender`; C75).

## 6. What is not documented (and where it would likely be)
| Gap | Likely bundle |
|---|---|
| A documented 3C result for an Oracle-to-HANA database migration (downtime, fallback) | `portfolio/sap` (no such item or reference found; RISEPath is ECC-to-S/4HANA) |
| Expected productivity gain from AI and automation for this scope; 90% variant coverage; zero-defect IDoc result | `portfolio/sap`, `portfolio/ai` |
| SLA stretch to P1 restore 2 h / 99.95% for SAP application management; approval rule | `portfolio/operations` |
| 3C TOMs, TISAX-conform access and controls evidence pack | not found in the selected bundles; likely a security or compliance bundle not in the catalogue |
| Delivery team names, capacity, location mix | `account/ferrostahl` (account team lists only the leadership roles) or a delivery bundle not in the catalogue |
| Total contract value of Lots A to C | Deal Desk (outside the bundles) |
| SAP release and version of LogiCore | `account/ferrostahl` |
