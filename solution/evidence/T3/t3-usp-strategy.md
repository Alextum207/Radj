# Ferrostahl RfP FS-IT-2026-117: USPs and strategy

Internal, confidential (Ferrostahl account team only). Sources: `rfp/ferrostahl-rfp.md`, the account bundle and the selected portfolios (cloud, sap, operations, commercial-models).

## 1. Situation
Ferrostahl wants "a finished SAP HANA migration and a provable state of the SAP core, not hours". The RfP asks for a fixed price, at least 20% of the Lot A fee at risk, and a bold commitment (RfP §1, R6, R7).

Beyond the RfP, the bundles show three things:
- **Our running HANA project is red.** It has EUR 1.3m revenue and a -4.0% margin. About half of the 40 CDS views don't work and nobody knows which ones. The bid relied on documentation that didn't match reality (`account/ferrostahl/projects/sap-hana-migration`, `account/ferrostahl/risks/hana-migration-status-and-cds-views`).
- **Ferrostahl is wary.** It calls the earlier attempt (ITSC Süd) a failure. Procurement approved HANA only on a fixed price and wants a cost guarantee (`account/ferrostahl/risks/hana-migration-project-outcome`, `account/ferrostahl/initiatives/initiatives-assessment`).
- **The RfP is built around those lessons.** R1 (verified baseline) and R6 (no change requests for deficiencies in existing documentation) target exactly this.

## 2. Recommended offer

| Order | 3C item | Owner | Maturity | Why | Source |
|---|---|---|---|---|---|
| 1 | Lot A baseline and HANA completion, delivered as a fixed-price project | not documented | not documented | **No portfolio item covers Oracle-to-HANA completion.** | gap, see section 8 |
| 2 | 3C.RISEPath (test automation, cutover rehearsals, custom code analysis) | Emeka Oyelaran | 10 | Closest fit for R2, R3 and the Lot C path to S/4HANA | `portfolio/sap/items/rise-path` |
| 3 | 3C.CleanCore (custom code classification: retire/keep/remediate/move) | Franziska Lechner | 8 | R1 for custom objects; Lot C custom-code handling | `portfolio/sap/items/clean-core` |
| 4 | 3C.AppRun (Lot B) | Vikram Choudhary | 10 | Incident, problem, change and release management, plus SAP Basis, monitoring and hypercare handover | `portfolio/operations/items/app-run` |
| - | 3C.FixedScope (Lot A) | Oliver Brennan | 10 | Milestones tied to acceptance evidence | `portfolio/commercial-models/items/fixed-scope` |
| - | 3C.OutcomeShare (fee at risk) | Felix Ostermann | **5** | R7 | `portfolio/commercial-models/items/outcome-share` |

Order 1 is a delivery gap, not an item. 3C.RISEPath is documented only for ECC-to-S/4HANA conversion. Do not present it as a HANA-completion product.

## 3. Operating and commercial model
**Documented:**
- **Lot A, FixedScope:**
  - Price components are milestone prices plus a risk contingency of 8-15%, at a blended EUR 650-1,050/day.
  - Change requests are answered within 5 working days.
  - The warranty period is 3-6 months.
  - The customer must provide complete requirements early (`portfolio/commercial-models/items/fixed-scope`).
- **Fee at risk, OutcomeShare:**
  - The indicative band is 15-30% of fees at risk (`portfolio/commercial-models/items/outcome-share`).
  - It needs a 6-8 week baselining phase and a 6-month stabilisation before outcome fees apply (`portfolio/commercial-models/items/outcome-share-contract-mechanics`).
  - Non-standard terms need Legal and Finance sign-off.
  - The Deal Desk reviews every offer above EUR 1m and every rate-band deviation.
  - Approval tiers are Deal Desk lead up to EUR 5m, Commercial Board up to EUR 25m, and Executive Committee above that (`portfolio/commercial-models/overview/commercial-principles`).
- **Account rates:**
  - Quoted fixed prices use about EUR 720/day to match the previous provider.
  - Procurement benchmarks against the incumbent's blended rate of about EUR 780/day.
  - There is up to 6% further onshore discount if the managed run phase is awarded to 3C.
  - The shortfall on the running HANA project is not to be passed to the customer before the first milestone review (`account/ferrostahl/commercial/commercial-terms`).
- **Customer budget:** the HANA migration budget is EUR 2.4m (`account/ferrostahl/initiatives/initiatives-assessment`).

**Our recommendation:**
- Lot A is a milestone-based fixed price. Each milestone is paid only against reproducible evidence from R1, R2, R3 and R4.
- Re-baselining is allowed once, at a single evidence-based gate after the R1 baseline. That matches R6 and spreads the risk.
- Of the Lot A fee, 20% is at risk on R1, R3 and R4, which meets R7. That is within the documented 15-30% band.
- Lot B is AppRun on a multi-year service contract. To be bold, add an availability-linked fee.
- Lot C is a priced decision basis built on RISEPath's readiness assessment and CleanCore's custom code analysis.
- Get the Deal Desk, Legal and Finance involved early.

## 4. USPs (each with sources)
1. **We are already inside Ferrostahl.** 3C won the 2026 re-tender and runs seven engagements there, including the HANA project, PI/PO takeover, SAP transition and the knowledge transfer programme (`account/ferrostahl/relationship/relationship-history`).
2. **We know the real state of the estate.** We have the CDS view status (about 20 of 40 functional), the undocumented knowledge holders and the interface dependencies. Competitors only have the RfP. Orvanta, the 2026 re-tender runner-up, has "aggressive fixed-price offers" (`account/ferrostahl/commercial/competitors`). Our advantage is a price based on facts, not a lower price.
3. **Proven, mature SAP methods.** RISEPath is rated 10/10, with 180+ S/4HANA transformations since 2019 and a rehearsed cutover method. CleanCore has 1.2m+ custom objects analysed (`portfolio/sap/items/rise-path`, `portfolio/sap/items/clean-core`).
4. **Fixed-price delivery history in automotive.** `portfolio/commercial-models/references/fixed-scope-automotive-erp-migration` shows all 8 cutovers within the agreed windows, final cost within 1.5% of fixed price, and change requests below 5% of contract value. Use it as a reference for milestone and acceptance method, not for HANA.
5. **One partner from project to run.** AppRun has a standard transition playbook with hypercare exit criteria. This fits Ferrostahl's wish to consolidate suppliers behind one strategic partner (`portfolio/operations/items/app-run`, `account/ferrostahl/commercial/customer-strategy`).

## 5. Strategy and win themes
**Recommendation:**
- **Central promise: "evidence first, then price."**
  - R1 is the first milestone: all 40 CDS views classified within 15 working days, with automated evidence.
  - Everything after it is fixed against that baseline.
  - Fee at risk sits on the same gates the customer scores (R1, R3, R4).
- **Bold Commitment:** the 20% of Lot A at risk on R1, R3 and R4, verified by Ferrostahl through the evidence dashboard. Confirm with Deal Desk before committing.
- **Past experience:**
  - Own the history. Our HANA project is red and the earlier attempt left no handover.
  - Show the lesson: no price commitment before the verified baseline. Don't oversell.
- **Stakeholders:** Hartmann owns budget and wants no cost overrun. Weber intends to intervene personally if the cut-over fails. Wagner is the IT counterpart.
- **Scoring weights:**
  - Delivery certainty is 30%, so lead with R1-R4 and R11.
  - Commercial attractiveness is 25%, so make the risk sharing visible.
  - Knowledge continuity is 15%, so show the two-named-people rule per area (R5).

## 6. Watch-outs
- **R10 mismatch.**
  - The RfP asks for P1 restore in 2h and availability of at least 99.95%.
  - Standard AppRun gives P1 response in 15 min (matches), P1 restore in 4h, and 99.9% availability (`portfolio/operations/items/app-run-service-levels`).
  - Either state it as a deviation or get an approved enhanced SLA. Do not promise it as standard.
  - The existing Ferrostahl SLA is 99.5% with a 30-minute P1 response (`account/ferrostahl/requirements/service-level-agreement`).
- **R3 downtime of at most 4h.**
  - RISEPath documents "weekend-length downtime" and under 40h per wave on a very different project (`portfolio/sap/references/rise-path-automotive-global-template`).
  - Nothing documented supports 4h. Treat it as a risk and a candidate for a deviation or a technical proof.
- **R6 versus our own exposure.**
  - The RfP forbids change requests for documentation deficiencies, which is exactly what hurt our running project.
  - The R1 baseline and the single re-baselining gate are the protection. Without them the bid repeats the loss.
- **OutcomeShare is only maturity 5.** Its patterns are "being industrialized". The R7 construction is custom, so it needs Legal and Finance sign-off.
- **Stale facts.** Most account concepts have `stale_after` 2027-05-17, which is still in the future. Check the project status again before submission.
- **HANA test instance.** It has only 512 GB RAM and was never systematically tested (`account/ferrostahl/risks/hana-migration-status-and-cds-views`).
- **R4 SEQ-Master.** The key knowledge sits with one freelancer (Wolfgang Krause). Plan the deputy and knowledge transfer early (`account/ferrostahl/requirements/seq-master-knowledge-continuity`).

## 7. Documented versus recommended
- **Documented:** the account facts and the maturity, owners, delivery models and bands cited above.
- **Recommended:** the combination of items, the evidence-first positioning, the 20% commitment and the single gate.

## 8. Gaps
- **No HANA-completion or Oracle-to-HANA item** is documented in `portfolio/sap`. Ask the SAP portfolio owners whether one exists.
- **R9 and R2 (AI governance, test automation):**
  - `portfolio/ai` is not selected and was not read.
  - RISEPath's tooling list mentions Tricentis Tosca and AppRun mentions Playwright, but no AI-governance offering was found.
  - Recommend adding `portfolio/ai` (needs the user's decision).
- **References:**
  - The RfP asks for at least three verifiable references of comparable scope.
  - No reference for Oracle-to-HANA completion was found.
- **Lot B price and day-rate mix:** not documented for AppRun. The Deal Desk would hold it.
- **Number and name of people for R5:** not documented.
- **RfP questions:** the deadline for questions was 2026-12-04, and today is 2026-12-05. It has passed.
