# Bid strategy: consumer goods group, 3 ECC systems, S/4HANA before maintenance deadline

## Situation
This is a free-text scenario, not a named customer. A consumer goods group has three ECC systems and a hard maintenance deadline. ECC 6.0 mainstream maintenance ends in 2027 (`portfolio/sap/items/rise-path`). The group wants cost certainty and 24/7 operations after go-live. It is not linked to Ferrostahl, so no account facts are used.

## Recommended offer
| Order | 3C item | Owner | Maturity | Why | Depends on | Sources |
|---|---|---|---|---|---|---|
| 1 | 3C.RISEPath (assessment, then Brownfield/Bluefield waves, RISE onboarding, stabilization) | Emeka Oyelaran | 10 | Moves ECC to S/4HANA on RISE before the 2027 deadline, with rehearsed cutovers and stabilization | Signed-off scope baseline and system inventory | `portfolio/sap/items/rise-path` |
| 2 | 3C.CleanCore (optional, in the assessment and conversion phase) | Franziska Lechner | 8 | Triages and removes custom code, keeping the core upgradeable | Custom code analysis from step 1 | `portfolio/sap/items/clean-core` |
| 3 | 3C.AppRun (SAP run) | Vikram Choudhary | 10 | Takes over after hypercare handover with a standing team and 24/7 P1 cover | Hypercare exit criteria from step 1 | `portfolio/operations/items/app-run`, `portfolio/operations/items/app-run-use-cases` |
| Commercial | 3C.FixedScope for the transformation | Oliver Brennan | 10 | Budget certainty, milestone payments and structured change requests | Signed scope baseline and system inventory | `portfolio/commercial-models/items/fixed-scope` |

No matching item found for:
- **3C.Cloud:** the portfolio documents landing zones and hyperscaler partnerships, but nothing for hosting RISE itself. `portfolio/sap/items/rise-path` covers the RISE environment setup.
- **3C.AI:** nothing relevant to this need.
- **ManagedCloud and ShieldOps:** not recommended. Add them only if the customer asks for infrastructure or security operations beyond SAP application run.

## Operating and commercial model by phase
**Transformation (documented):**
- **Delivery model:** RISEPath lists fixed price for standardized waves with defined acceptance criteria, and time and materials for exploratory assessments and complex data cleansing (`portfolio/sap/items/rise-path`).
- **Contract mechanics:** FixedScope runs up to 36 months with a 3-6 month warranty. Prices are fixed, and contracts over 24 months may index remaining milestones annually. Change requests are answered within five working days. The customer must review deliverables within ten working days (`portfolio/commercial-models/items/fixed-scope`).
- **Price basis:** effort at a blended EUR 650-1,050/day plus 8-15% risk contingency, with contracts typically EUR 0.5m-40m (`portfolio/commercial-models/items/fixed-scope`).
- **Approvals:**
  - The Deal Desk reviews every offer above EUR 1m and every rate-band deviation.
  - Approval tiers are Deal Desk lead up to EUR 5m, Commercial Board up to EUR 25m, and Executive Committee above EUR 25m.
  - Liability caps and financing need Legal and Finance sign-off (`portfolio/commercial-models/overview/commercial-principles`).

**Run phase (documented):**
- **Service:** AppRun is a multi-year service with agreed ticket volume corridors and improvement targets fixed per contract year. It includes year-on-year productivity commitments (`portfolio/operations/items/app-run`).
- **Service levels:** P1 response is 15 minutes and restore is 4 hours, covered 24/7. P2 and P3 are covered in local business hours with follow-the-sun support. Availability is 99.9% per month for managed production applications (`portfolio/operations/items/app-run-service-levels`).
- **Delivery network:** application teams work from Pune and Monterrey, and major incidents escalate to the Krakow hub (`portfolio/operations/items/app-run`).
- **Price of the run phase:** not documented. AppRun states no price in the items read. `portfolio/commercial-models` would likely hold it. The CapacityPool and PayPerUse items were not read, so their fit is unknown.

## USPs
- **Proven consumer-goods reference.** 3C reduced eight acquired ECC systems to two S/4HANA systems with zero unplanned downtime during seasonal peaks and 45% fewer custom objects. The period was 2019-2022 and the team was 220 people (`portfolio/sap/references/rise-path-consumer-goods-ecc-consolidation`).
- **Scale and maturity.** RISEPath is 10/10 maturity with more than 180 S/4HANA transformations since 2019. It targets weekend-length cutover downtime (`portfolio/sap/items/rise-path`).
- **Build-to-run continuity.** RISEPath is listed as an operated item of AppRun, which takes over at hypercare handover (`portfolio/operations/items/app-run`). One service desk covers SAP and web.
- **Cost certainty on both sides.** Fixed milestones cover the build, and fixed per-year improvement targets cover the run (`portfolio/commercial-models/items/fixed-scope`, `portfolio/operations/items/app-run`).
- **Fixed-price ERP precedent.** Milestone-based fixed price was used on a multi-country ERP transformation for an automotive group (`portfolio/commercial-models/references/fixed-scope-automotive-erp-migration`).

## Watch-outs
- **Reference mismatch.** The consumer goods reference had eight ECC systems and finished in 2022. It was a conversion in seven waves, with the final wave on RISE. It supports the story but does not match this customer's three systems exactly.
- **Deadline.** The 2027 date is a documented customer need, so the plan must work back from it. The rehearsed cutover method also has to avoid seasonal peaks, as the reference did.
- **Staleness.** RISEPath, FixedScope, CleanCore and AppRun all have `stale_after` 2027-05-17. Re-verify before the bid goes out.
- **Prerequisite.** Fixed price needs a signed-off scope baseline and system inventory. Until the assessment is done, price the assessment as time and materials, then fix the waves.
- **Custom code risk.** This is unquantified for this customer. The deadline is the critical risk.

## Documented vs recommended
- **Documented:** the item facts, the SLAs, the fixed-price mechanics and the approval tiers above.
- **Our recommendation:** the sequencing (assessment, then fixed-price waves, then AppRun). Making CleanCore optional is also ours. A single bundled offer of build plus run is a proposal, not a documented package.

## Gaps
- **Run-phase price and model:** not documented in the selected bundles. `portfolio/commercial-models` would hold it, and only the FixedScope item and the principles were read.
- **Customer details:** system sizes, custom code volume, exact deadline and the 24/7 scope (SAP only, or infrastructure too) are not given. A named account bundle would help.
- **RISE hosting costs charged by SAP:** not documented.
