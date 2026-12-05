# FS-IT-2026-117 | B: Internal bid note (3C only, NOT for the customer)

Prepared for: Delphine Achterberg (Bid Manager, Ferrostahl account team). Date of work: 2026-12-05.
Deadlines: RfP questions closed **2026-12-04 (already passed)**; response due **2026-12-18, 12:00 CET**; decision planned before the first milestone review of the running migration contract (Q1 2027).
Facts carry concept IDs; **Recommendation** is marked as such.

## 1. Read this first: five points that decide the bid

1. **We already hold a running fixed-price HANA contract and it is red.** `account/ferrostahl/projects/sap-hana-migration`: period 2026-10 to 2027-09, revenue EUR 1.3m, 9 FTE, delivery status red, contribution margin -4.0% (EUR -52k), effective rate about EUR 722/day; the bid was based on existing documentation, about half of the planned CDS views are not functional and nobody can say which, rework and re-analysis have consumed the contingency. The relationship between that contract and Lot A (replace, extend, run in parallel) is **not documented in the selected bundles**. It must be clarified by the Client Partner before price is set.
2. **R6 plus our own situation.** R6 forbids change requests for deficiencies in the existing migration documentation. That is exactly the situation that made the current contract loss-making. The RfP does allow one evidence-based re-baselining gate. **Recommendation:** use that gate (M1, after the verified baseline) as the place where economics are fixed, and price the corridor on the known quality of the documentation.
3. **Internal rule on passing losses.** `account/ferrostahl/commercial/commercial-terms`: "the shortfall is not to be passed on to the customer before the first milestone review". The RfP decision falls before that review. Lot A must therefore stand on its own economics; do not hide the existing shortfall in Lot A price. Needs a Deal Desk decision.
4. **Portfolio gap for Lot A.** No selected portfolio item documents an Oracle-to-HANA **database** migration, CDS view repair or Fiori application build. Nearest items: `portfolio/sap/items/rise-path` (maturity 10; ECC-to-S/4HANA conversion, cutover rehearsals, test automation), `portfolio/sap/items/clean-core` (maturity 8; custom code classification). We used their method elements and said so openly in A (slide 10). Ask the offering owners (Emeka Oyelaran for RISEPath, Franziska Lechner for CleanCore) to confirm in writing that the method transfers, before submission.
5. **A contains placeholders** (prices, corridor, location mix, latest start date, names per area). No unsupported number was invented. A must not go out before they are filled and approvals in section 5 are in place.

## 2. What we know beyond the RfP

### History and delivery state (documented)
- 3C won the 2026 re-tender for IT and SAP services. Engagements: SAP Service Transition, SEQ-Master Stabilisation, SAP HANA Migration, PI/PO Integration Support Takeover, Data Protection Alignment, Network Segmentation Assessment, Knowledge Transfer Programme. `account/ferrostahl/relationship/relationship-history`
- The earlier HANA project (under ITSC Süd, with an external consultant) is described by several interviewees as failed; about 40 CDS views, about 20 functional and about 20 not, no tests, no documentation; three of five team members left; work was abandoned on the instruction of Dieter Grossmann. `account/ferrostahl/risks/hana-migration-project-outcome`, `account/ferrostahl/risks/hana-migration-status-and-cds-views`, `account/ferrostahl/decisions/2026-07-15-cds-views-development`
- The HANA test instance has 512 GB RAM and was considered under-dimensioned by Markus Schneider; it has never been systematically tested. `account/ferrostahl/systems/hana-test-instance`, `account/ferrostahl/risks/hana-migration-status-and-cds-views`
- Other 3C projects: SAP Service Transition is green (21.0% margin), SEQ-Master Stabilisation amber (14.0%, period 2026-09 to 2027-06, depends on PLC tests and availability of the freelance maintainer), Knowledge Transfer Programme amber (12.5%), Data Protection Alignment green (27.0%, agreement signed before first data access). `account/ferrostahl/projects/sap-service-transition`, `account/ferrostahl/projects/seq-master-stabilisation`, `account/ferrostahl/projects/knowledge-transfer-programme`, `account/ferrostahl/projects/data-protection-alignment`
- Customer-side budgets: SAP HANA Migration EUR 2.4m, approved only with a fixed price after the earlier attempt wasted budget; procurement wants a cost guarantee; a later S/4HANA conversion is expected to be tendered separately in 2028. How the EUR 2.4m relates to our EUR 1.3m revenue is not documented. `account/ferrostahl/initiatives/initiatives-assessment`
- Customer strategy: consolidate suppliers behind one strategic partner, freeze optional IT spend until the SAP transition is stable, evaluate S/4HANA template and SEQ-Master successor from 2028. `account/ferrostahl/commercial/customer-strategy`

### Stakeholders and politics (confidential)
- **Klaus Hartmann** (Head of Procurement): our most important day-to-day sponsor; expects hard facts and early problem reports; results-driven, thinks in ROI and business cases; "no Plan B". `account/ferrostahl/people/klaus-hartmann-assessment`, `account/ferrostahl/relationship/customer-contacts-assessment`, `account/ferrostahl/risks/transition-outcome`
- **Frank Weber** (managing director): high influence; will intervene personally if the transition fails; communication runs through Hartmann. `account/ferrostahl/risks/transition-outcome`, `account/ferrostahl/relationship/customer-contacts-assessment`
- **Thomas Wagner** (IT leader): supportive, hopes for proactive provider and SLA adherence, rarely has time. `account/ferrostahl/people/thomas-wagner-assessment`
- **Sevda Aksoy** (Transition Manager, engaged by Ferrostahl): neutral, honest about risks, no SAP expertise, no internal network; has never spoken to Cemile Arslan. `account/ferrostahl/people/sevda-aksoy-assessment`
- **Cemile Arslan** (developer at ITSC Süd): the only person who knows which CDS views work; waiting for an offer from 3C; may leave if she gets no meaningful role. `account/ferrostahl/people/cemile-arslan-assessment`, `account/ferrostahl/risks/hana-team-staffing`
- **Ralf Zimmermann** (security officer): critical, fears 3C will postpone security findings; **Jürgen Beck** (DPO): supportive, data processing agreement is a precondition for data access. `account/ferrostahl/relationship/customer-contacts-assessment`
- **Melek Yılmaz** (finance key user): critical, needs advance notice for every change; her acceptance is a condition for the finance cut-over. `account/ferrostahl/relationship/customer-contacts-assessment`
- Knowledge risks: Dieter Grossmann (SAP Basis, near retirement, not sharing knowledge), Hans-Jürgen Vogel (OEM mappings, only person who knows hidden error handling), Wolfgang Krause (SEQ-Master). `account/ferrostahl/risks/sap-basis-knowledge-continuity`, `account/ferrostahl/risks/pi-po-mapping-knowledge`, `account/ferrostahl/people/sevda-aksoy-assessment`
- TISAX: the network segmentation finding must be closed by the re-audit (18 months after the finding); failure could cost the label and OEM supply. `account/ferrostahl/risks/tisax-label-status`

### Competition (confidential)
- Orvanta Transformation Partners: runner-up in the 2026 re-tender, large S/4HANA reference base, aggressive fixed-price offers. Who the "one further invited bidder" is: **not documented**; do not assume it is Orvanta. Others at the account: ITSC Süd (phased out), Integron Consulting (three employees, unique OEM mapping knowledge, low rates), Rechenwerk Stuttgart, Pelagrin Shopfloor Systems. `account/ferrostahl/commercial/competitors`

### Commercial facts (confidential)
- Rate card (EUR/day): offshore operations and development specialist 380; nearshore consultant 620; onshore consultant 1,050; onshore senior consultant 1,380; onshore solution architect 1,620. Blended day rate 860. Three-year framework signed 2026; 4% volume rebate on time-and-materials above EUR 5m per year; indexation capped at 3%. Quoted fixed prices are calculated on a blended rate of about EUR 720/day to match the previous provider's level; Ferrostahl benchmarks against the incumbent's blended about EUR 780/day. Target margin 20%, actual FY2026 14.3%. Negotiation room: up to a further 6% discount on onshore rates if the managed run phase is awarded to 3C. `account/ferrostahl/commercial/commercial-terms`
- List-level rate bands (all indicative ranges stay inside these): blended team EUR 650-1,050/day; onshore consultant 900-1,250; senior/architect 1,250-1,800; nearshore 500-750; offshore 300-450. `portfolio/commercial-models/overview/commercial-principles`

## 3. How the bid uses this knowledge (recommendation)
| Insight | Use in the bid (A) | Why |
|---|---|---|
| Documentation is wrong; half the views do not work; nobody knows which | Baseline in 15 working days is the first deliverable and the single re-baselining gate; no number of broken views is quoted to the customer | Answers R1 and R6 and Hartmann's wish for hard facts and early problem reports; avoids confidential content in A |
| Earlier project wasted budget; procurement wants a cost guarantee | Fixed price with cap, 25% of fee at risk, evidence the customer can verify | Matches "bold, specific, verifiable" and the fixed-price approval logic |
| Frank Weber will intervene if the transition fails; success = no production downtime | Go/no-go rule: no cut-over before a rehearsal meets 4 h / 2 h; Oracle stays until acceptance | Protects production first |
| Knowledge sits with a few people (Cemile Arslan, Grossmann, Vogel, Krause) | Recorded sessions in first 15 working days, pairing rule, knowledge base owned by Ferrostahl | R5; no names or opinions in A |
| Cemile Arslan wants a development role at 3C | **Not in A.** Recommendation: staff her (or secure her knowledge) in the A1 baseline, subject to HR and the incumbent's contract; she is the only realistic source for view status | Reduces the biggest R1 risk; hiring a person from the incumbent needs HR/Legal clearance (not documented) |
| Zimmermann fears postponed security findings; Beck wants early involvement | A0 controls evidence before any data access | R8 and trust |
| Knowledge-transfer limits at Grossmann | Dependency D5 (cooperation of current providers), escalation via Thomas Wagner is Ferrostahl's decision | Do not write opinions about individuals into A |

## 4. Risks for 3C
1. **Margin and loss exposure.** Existing project -4.0%; 25% of Lot A fee at risk plus no change requests for documentation deficiencies could increase exposure on a scope whose true size is unknown until M1.
2. **Unevidenced targets we are putting money behind:** R3 (4 h / 2 h): no reference documents it; closest documented values are "under 40 hours per wave" (`portfolio/sap/references/rise-path-automotive-global-template`) and a "weekend-length" target (`portfolio/sap/items/rise-path`). R4: no documented measurement of IDoc loss. R2: no documented 90% coverage. R11: depends on kick-off date.
3. **Commercial model maturity.** `portfolio/commercial-models/items/outcome-share` has maturity 5 ("patterns being industrialized"). The utility pilot ran six months with 8 staff. Fixed-price/milestone (maturity 10) is solid. Using an at-risk construct inside a fixed-price project is non-standard.
4. **OutcomeShare mechanics do not fit R1 as written.** Standard terms: six-month stabilisation before outcome fees apply, six to eight week baselining with 12-24 months of data, term of three to five years, minimum commitment equals base fee for the full term. For Lot A we use a retention-style at-risk share, not the standard OutcomeShare contract. For Lot B the standard mechanics fit but the outcome component starts only after stabilisation. `portfolio/commercial-models/items/outcome-share-contract-mechanics`
5. **Lot B gap to R10:** standard AppRun restore 4 h (R10 asks 2 h) and 99.9% (R10 asks 99.95%). The faster option, `portfolio/operations/items/autonomous-ops`, has maturity 3 (first production pilots), so we offered it only as an option.
6. **Capacity and access:** documented 512 GB HANA test instance; SEQ-Master stabilisation period (to 2027-06) overlaps R11 (cut-over by 2027-06-30); limited access to the most experienced SAP administrator has already cost extra effort in the Knowledge Transfer Programme and SAP Service Transition. A joint change calendar is essential.
7. **Lot C conflict of interest.** We advise on S/4HANA path and would likely bid for the 2028 conversion. A offers a decision basis usable "with any provider"; Sales should confirm that is acceptable.
8. **Staleness:** most account concepts and portfolio items used here have `stale_after` 2027-05-17; none was past on 2026-12-05. Delivery (June to September 2027) falls after that date, so re-verify before contract signature.
9. **Customer interview data is from July 2026** and some views may have changed.

## 5. Approvals needed (documented rules)
- **Deal Desk review** for every offer above EUR 1m total contract value and any deviation from rate bands (Lot A alone may be inside this; total TCV across lots to be checked). Approval tiers: Deal Desk lead up to EUR 5m; Commercial Board up to EUR 25m; Executive Committee above EUR 25m. `portfolio/commercial-models/overview/commercial-principles`
- **Legal and Finance sign-off** for non-standard terms: liability caps, financing, **outcome baselines** (applies to the at-risk share on Lot A and the availability-linked fee on Lot B). `portfolio/commercial-models/overview/commercial-principles`
- **Independent estimation review before signature** (documented 3C.FixedScope differentiator) and use of the estimation workbench; risk contingency for FixedScope is indicated at 8-15% on effort, change-request answers within five working days. `portfolio/commercial-models/items/fixed-scope`
- Risk allocation reminder (documented FixedScope model): customer provides complete requirements early and reviews deliverables within ten working days; 3C carries overrun on defined scope. Our A modifies this by accepting documentation risk after M1.
- Indicative at-risk range for outcome-linked fees: 15-30% of fees; gainshare 10-30% of verified benefit. Our 25% sits inside the band; the 20% R7 minimum is the fallback if Legal/Finance refuse 25%. `portfolio/commercial-models/items/outcome-share`
- Offering-owner confirmation of fit for Lot A methods (Emeka Oyelaran, Franziska Lechner) and for Lot B/C (Vikram Choudhary, Margaux Delacroix for AI governance).
- Resource/HR clearance for named staff and for any approach to Cemile Arslan: **not documented** (no HR bundle selected).
- Who approves the negotiation room "up to a further 6% discount on onshore rates if managed run is awarded": **not documented**.

## 6. Open questions (RfP question window has closed)
1. Relation of the current fixed-price HANA contract to Lot A (replace / extend / parallel)? Client Partner.
2. Kick-off date and contract start (for D1 and R11)?
3. Number and location of in-scope custom objects (denominator for R1)?
4. Exact release level of LogiCore for Lot C (not documented in the bundles read)?
5. Who is the second bidder?
6. May 3C reference clients be contacted? Not documented.
Ask procurement through the Client Partner despite the closed window, or state them as assumptions in A (they are already in D1 to D6).

## 7. Must NOT go to the customer
- Everything in section 2 under Stakeholders and politics, including all opinions about named people, and the observation that Cemile Arslan is waiting for a 3C offer.
- Project financials: revenue, margin, health colours, effective day rates, the -4.0% margin, "contingency consumed" for the current HANA project; margins and targets of other projects.
- Internal commercial terms: blended rate of about EUR 720/day, incumbent benchmark about EUR 780/day, target margin 20%, actual 14.3%, negotiation room (6%), rebate details beyond what is in the framework agreement, Deal Desk tiers and approval thresholds, rate bands, risk contingency range (8-15%), outcome at-risk band (15-30%).
- The count "about 20 of 40 CDS views work" and any statement that "nobody can say which"; A only says the baseline will classify all 40.
- Customer budgets (EUR 2.4m and others), customer strategy, the planned 2028 tender and sourcing intent.
- Competitor intelligence (Orvanta, Integron, Pelagrin, ITSC Süd assessments).
- TISAX label risk and Zimmermann's concern, Grossmann's refusal, Vogel and Krause dependencies, Weber's "will intervene personally".
- The rate card itself: it is marked confidential in its source. A refers to the rate card in the framework agreement as an annex; **release of the numbers into A requires approval** from the Account Executive or Deal Desk.
- Maturity values below 8 and pilot status of OutcomeShare/AutonomousOps are internal; A only says "pilot" for the utility reference and "pilot-stage" for automated remediation.

## 8. Documented vs recommended
- **Documented:** everything with a concept ID above; position of each portfolio item (maturity, owner, service levels), rate bands, approval tiers, commercial terms.
- **Recommendation (ours, not documented):** 25% at-risk split (5/10/5/5), milestone split (15/20/20/20), single gate at M1, go/no-go rule on rehearsals, joint change calendar, pairing rule, knowledge base in a Ferrostahl-controlled environment, optional automated-remediation pilot, Lot C as capped time and materials, HR approach for Cemile Arslan.
