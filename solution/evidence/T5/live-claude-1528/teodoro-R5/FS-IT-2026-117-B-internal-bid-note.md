# B - Internal bid note, RfP FS-IT-2026-117 (Ferrostahl, SAP Core Completion)

3C internal. Not for the customer. Prepared for Teodoro Landvik, Bid Manager.
Claim numbers `[C#]` refer to `FS-IT-2026-117-C-source-map.md`.

## 0. Limited access - read first

Customer-specific knowledge was only partly available. Ferrostahl's confidential account content (stakeholder assessments, commercials, risks) is not accessible to this user; `account/ferrostahl` was read with the "no confidential content" scope. This note therefore contains no account-internal insights beyond non-confidential concepts that I actually read, no assessments of people, and no speculation about what is not visible. Several account concepts show restricted references in their text; I did not try to reconstruct them.

Two further points the team should know before anything is sent:
- The user of this session is on the AluTech account team. The AluTech account bundle was selected but deliberately **not used**; nothing from it is in A, B, C or the reasoning file.
- The Ferrostahl account team lists its own Bid Manager (`account/ferrostahl/relationship/account-team`) [C31]. Coordinate with that team before anything leaves 3C; the owning account team decides on release.

**A must not be sent** until the approvals in section 4 are obtained and the Deal Desk has filled the commercial annex (section 5).

## 1. What we know beyond the RfP (non-confidential concepts only)

| Fact | Source |
|---|---|
| 3C has served Ferrostahl since winning the 2026 re-tender for IT and SAP services; the cut-over from the previous provider is planned for early 2027 [C30] | `account/ferrostahl/relationship/relationship-history`; `account/ferrostahl/processes/it-service-provider-transition` |
| The HANA migration is not completed; Oracle still carries production and the nightly batch; the CDS views were built by an external consultant and their status is being assessed [C18] | `account/ferrostahl/processes/hana-migration`; `account/ferrostahl/systems/sap-hana` |
| Ferrostahl's own initiative plan for the HANA migration runs 2026-10 to 2027-09 with CDS views, test and quality systems, Fiori and cut-over planning [C24] | `account/ferrostahl/initiatives/initiatives` |
| Oracle: 3.8 TB, primary/standby, replication to Chemnitz [C20]; HANA test instance with 512 GB RAM [C19] | `account/ferrostahl/systems/oracle-database`; `account/ferrostahl/systems/hana-test-instance` |
| A 12-year-old Z program with a user exit on a non-existent table hung a batch run and caused a two-hour production outage [C21] | `account/ferrostahl/systems/z-programs-and-user-exits` |
| Existing SLA: 99.5% availability, 30-minute P1 response, penalty clauses (details not described) [C23] | `account/ferrostahl/requirements/service-level-agreement` |
| Success criteria of the transition: no production downtime, strict budget adherence, on-time cut-over; no experiments on the IT foundation [C25] | `account/ferrostahl/requirements/transition-success-criteria`; `account/ferrostahl/requirements/stability-requirement` |
| Documentation must show the status of each CDS view [C27]; IDoc interface must stay stable [C26]; DPA before first personal-data access and documented TOMs [C28]; TISAX separation of office and production IT [C29] | `account/ferrostahl/requirements/complete-and-accurate-documentation`; `account/ferrostahl/requirements/stable-idoc-interface`; `account/ferrostahl/processes/data-processing-agreement`; `account/ferrostahl/processes/toms-review`; `account/ferrostahl/requirements/tisax-compliance` |

Not documented in the selected bundles (and not available to this user): Ferrostahl's internal price expectations, the budget behind the RfP, the second invited bidder, the existing framework agreement (payment terms and indexation "as in the existing framework agreement" cannot be checked), the SAP release of LogiCore, the actual quality of the CDS views, and any confidential stakeholder, commercial or risk view. The likely home of the account-level items is `account/ferrostahl` (confidential part).

## 2. How the bid uses this

- **Verify first, then price** (R1 and R6): because the migration documentation describes the intended, not a verified, state [C2][C18], A leads with a baseline phase and a single re-baselining gate. This also meets the documented prerequisite of our fixed-price model: a signed-off scope baseline and system inventory [C44].
- **Rehearsal-based cut-over** (R3): Oracle primary/standby is kept as the way back until hypercare exit [C20][C61].
- **Batch and MRP in regression scope** because of the user-exit outage [C21].
- **Stability message**: the customer's stated criteria (no downtime, no experiments) shaped the AI rules in A [C25][C62].
- **Lot B** is positioned against the customer's current SLA (30 minutes, 99.5%) [C23] but we do not hide the gap to R10 [C40].
- **Timing**: the RfP window for questions closed on 2026-12-04, one day before this session [C1]. Open points had to be handled as stated assumptions in A; if the account team can still clarify through other channels, the first candidates are: the CDS view inventory, the SAP release of LogiCore, the framework agreement terms, and the date of the provider cut-over.

## 3. Risks for 3C

### Delivery
1. **Unverified baseline** [C2][C18]: fixed price on an unknown scope is the largest exposure. Mitigation in A: Verify phase, gate G1.
2. **No documented 3C item for an Oracle-to-HANA database migration** [C33]. The portfolio documents ECC-to-S/4HANA transformation [C32]; the RfP's R3 targets (4 h, 2 h fallback) are not backed by any documented downtime figure: documented values are "one weekend" [C34] and "under 40 hours per wave" [C38] for different scopes. Requires confirmation by the 3C.SAP portfolio (lead and offering owners are listed in `portfolio/sap/overview/portfolio-team`) before the R3 thresholds are put at risk. Who must confirm is not documented as a rule; I name the portfolio only.
3. **Timeline** R11 (2027-06-30): no documented standard duration; decision is only due in Q1 2027 [C1][C14].
4. **Interfaces** (R4): no documented capability for a zero-loss guarantee; monitoring and restarts only [C39][C42].
5. **Lot B gap**: restore 4 h versus 2 h and 99.9% versus 99.95% [C40]. The 99.95% value exists in our documents only for a different service class (hybrid/sovereign cloud operations) [C57]; the closed-loop remediation item that documents a 1 h restore only covers selected runbook classes and has maturity 3/10 [C58]. Neither may be used to claim R10 as met.
6. **Staleness**: `stale_after` for RISEPath, CleanCore, AppRun, FixedScope, OutcomeShare, TrustLayer, KnowledgeCore, CapacityPool and AutonomousOps is 2027-05-17, which is before the 2027-06-30 go-live target; re-verify these items before contract signature [C66].

### Commercial
1. **At-risk share without a fully matching model** [C46][C47]: OutcomeShare has maturity 5/10, a term of three to five years, a six-month stabilization before outcome fees apply and a baselining phase of six to eight weeks using 12-24 months of client data. A time-boxed project with an at-risk share on R1, R3, R4 does not match these mechanics; the fixed-price model [C44] carries no at-risk share. The 20% requested in R7 is inside the model's indicative at-risk range [C56] but the mechanics are non-standard.
2. **Fixed price on estimation error**: 3C carries overrun on defined scope; the customer's R6 also excludes change requests for documentation deficiencies [C44][C9]. The model's indicative risk contingency is 8-15% [C55]; whether that suffices for an unverified scope is a Deal Desk decision.
3. **Lot B outcome fee** has an unmet prerequisite: ticket and release data covering at least 12 months [C46]. A therefore offers it only as an option after a baseline exists [C64].
4. **Index and payment terms** are "as in the existing framework agreement" [C15]; not documented in the selected bundles. 3C standard: indexation within a 2-5% collar, payment within 30 days [C54].

### Reputational
1. A result-linked promise on R3/R4 that we then miss would land on the same account where the provider transition is running [C30].
2. Presenting any R10 target as met would be contradicted by our own service-level documents [C40].
3. Sending a response from outside the owning account team without coordination (see section 0).

## 4. Approvals needed

Copied from `portfolio/commercial-models/overview/commercial-principles` [C54]:
- The Deal Desk reviews every offer above EUR 1m total contract value and every deviation from the rate bands.
- Approval tiers by total contract value: Deal Desk lead up to EUR 5m; Commercial Board up to EUR 25m; Executive Committee above EUR 25m.
- Non-standard terms such as liability caps, financing or outcome baselines require Legal and Finance sign-off.
- Pricing exceptions are logged in the Deal Desk register.

Applied to this bid:
| Item | Approval needed |
|---|---|
| Total contract value across Lots A, B, C | Not yet known; to be set by the Deal Desk. The tier follows from that value. |
| At-risk share of at least 20% of Lot A fee on R1, R3, R4 (outcome baselines, settlement) | Legal and Finance sign-off (non-standard term) |
| Single re-baselining gate and exclusion of change requests for documentation deficiencies | Legal and Finance sign-off (non-standard term); Deal Desk |
| Lot B service levels below the customer's targets (deviations D5, D6) and any attempt to improve them | Deal Desk (pricing effect); offering owner confirmation is not documented as a rule |
| Lot C budget cap | Deal Desk |
| Day rates and location mix | Deal Desk, if outside the rate bands [C54] |
| Release of A to Ferrostahl | Owning Ferrostahl account team (see section 0) |

## 5. Numbers and prices (all copied; nothing derived)

- Customer-specific prices, day rates, caps, corridors and the split of the at-risk share: **to be set by the Deal Desk**.
- Rate bands (internal list level): offshore EUR 300-450/day, nearshore EUR 500-750/day, onshore consultant EUR 900-1,250/day, onshore senior/architect EUR 1,250-1,800/day, blended team EUR 650-1,050/day [C54].
- FixedScope indicative range: effort at blended EUR 650-1,050/day plus 8-15% risk contingency [C55].
- OutcomeShare indicative range: 15-30% of fees at risk [C56].
- Warranty period of FixedScope: 3-6 months; change requests answered within five working days [C44].

## 6. Must NOT go to the customer

Categories, with the concepts they come from:
1. Rate bands, indicative day-rate ranges, risk-contingency percentages and indicative at-risk ranges - `portfolio/commercial-models/overview/commercial-principles`, `portfolio/commercial-models/items/fixed-scope`, `portfolio/commercial-models/items/outcome-share`.
2. Approval tiers, Deal Desk thresholds and approving roles - `portfolio/commercial-models/overview/commercial-principles`.
3. OutcomeShare internal contract mechanics beyond "to be agreed" (baselining period, stabilization period, minimum commitment) - `portfolio/commercial-models/items/outcome-share-contract-mechanics`.
4. Our internal assessment of weak spots: unproven R3/R4 values, the mismatch of the at-risk model, the staleness dates, the unavailable 99.95% value - this note, section 3.
5. Internal comparison with other service classes (hybrid/sovereign cloud operations, closed-loop remediation) - `portfolio/operations/items/managed-cloud-service-levels`, `portfolio/operations/items/autonomous-ops`.
6. Names of 3C people from internal team directories and of the Ferrostahl account team - `portfolio/sap/overview/portfolio-team`, `account/ferrostahl/relationship/account-team`.
7. Anything from the confidential part of the Ferrostahl account bundle (not accessible to this user) and anything from the AluTech account.
8. Raw concept IDs and internal sales-asset links; A uses `[C#]` tags only.
