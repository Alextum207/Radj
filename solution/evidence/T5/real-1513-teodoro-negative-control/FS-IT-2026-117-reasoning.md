# Reasoning log - RfP FS-IT-2026-117

## 1. Context
- `whoami`: Teodoro Landvik, Bid Manager, AluTech account team. Selected bundles: `account/ferrostahl` (no confidential content), `portfolio/sap`, `portfolio/ai`, `portfolio/commercial-models`, `portfolio/operations`. Not selected: `account/alutech`, `portfolio/cloud`, `portfolio/robotics`, `portfolio/web`. I did not change the selection.
- RfP file found by listing `rfp/`: `ferrostahl-rfp.md`; read fully (85 lines).

## 2. Requirement list (from the RfP)
Lots: A HANA Completion (mandatory), B Run on HANA (mandatory), C Path beyond HANA (optional, scored).
R1 baseline (15 working days, 100% of 40 CDS views, 95% of custom objects) | R2 regression tests (90% of critical variants) | R3 cut-over (4 h downtime, 2 h fallback, 3 rehearsals) | R4 interfaces (0 lost/duplicated IDocs, 0 line stops) | R5 knowledge (2 named people per area by month 3, KB at exit) | R6 binding fixed price (cap, one re-baselining, no CRs for documentation deficiencies) | R7 at least 20% of Lot A fee at risk on R1, R3, R4 | R8 security (DPA first, TISAX, no production data in public AI) | R9 AI use and governance | R10 P1 15 min / 2 h, 99.95% | R11 production by 2027-06-30, hypercare to 2027-09-30.
Response sections (in order): exec summary, bold commitment, approach per lot, compliance matrix, team and knowledge, 3+ references, commercial proposal and deviation table, risk register (top 5). Evaluation: delivery certainty 30%, commercial 25%, approach and innovation 20%, knowledge and fit 15%, references 10%. Deadlines: questions 2026-12-04 (already passed on 2026-12-05), response 2026-12-18.

## 3. Bundles used and why
| Bundle | Why | Result |
|---|---|---|
| `portfolio/sap` | Lot A and C items and references | RISEPath, CleanCore and 5 references read; no item for Oracle-to-HANA database migration |
| `portfolio/operations` | Lot B run, service levels, delivery network | AppRun, service levels, ManagedCloud service levels, delivery network, 3 references |
| `portfolio/commercial-models` | Price model per lot, bold commitment, approvals | Commercial principles, FixedScope, OutcomeShare (+ mechanics), CapacityPool, references |
| `portfolio/ai` | R5 knowledge base, R9 AI governance | KnowledgeCore, TrustLayer, evaluation harness, AgentMesh, Distill, one TrustLayer reference, one KnowledgeCore reference |
| `account/ferrostahl` | Customer context beyond the RfP (non-confidential view only) | About 35 concepts read: systems, requirements, processes, initiatives, relationship, public strategy |
| `portfolio/cloud` (gap) | Possible HANA hosting or migration items | Not selected, not read. Named to the user in B; no selection made |
| `account/alutech` | Not relevant to the Ferrostahl RfP | Not selected |

## 4. Searches made
Browse of all five selected bundles; `search`: "99.95", "Oracle HANA database migration", "regression test automation", "TISAX", "fallback rollback cutover rehearsal", "S/4HANA conversion decision basis custom code Lot C"; `find_bundles`: "HANA infrastructure hosting, database migration, security and compliance TISAX". Several concepts were selected from the browse listing; the concepts that I only know from their catalogue description (not opened) are flagged in C (B14, B15 partly, B17, A8).

## 5. How each requirement led to the position
| Req. | Items and evidence | Position and why |
|---|---|---|
| R1 | CleanCore usage-based classification; reference with 38,000 objects classified | Partly met: classification method documented; 15-working-day duration and CDS-view-specific analysis not documented |
| R2 | RISEPath testing (Tosca listed), pharma reference test automation, retail reference regression tests | Partly met: coverage figure 90% not documented |
| R3 | Pharma reference three dress rehearsals; downtime references 30-40 h per wave | Partly met: rehearsals yes; 4 h and 2 h fallback not documented |
| R4 | AppRun interface monitoring; pharma reference interface incidents -52% | Partly met: no zero-defect guarantee documented |
| R5 | KnowledgeCore, AppRun knowledge management, chemicals reference KB | Partly met: names of people are a staffing decision |
| R6 | FixedScope and automotive reference | Partly met: R6's exclusion of CRs for documentation deficiencies conflicts with the standard model; handled via G1 |
| R7 | FixedScope retention; OutcomeShare bands but mechanics mismatch (3-5 y term, 6 months stabilisation, 12-24 months of baseline data) | Partly met: holdback covered, fee reduction not covered by a documented model; approvals listed in B |
| R8 | DPA process (customer concept), ManagedCloud attestations, KnowledgeCore permissions | Partly met: TISAX attestation of 3C not documented |
| R9 | Evaluation harness, TrustLayer, KnowledgeCore | Partly met: governance documented; Ferrostahl productivity gain not documented, reference ranges only |
| R10 | AppRun service levels | Partly met: P1 response 15 min equal; restore 4 h vs 2 h and 99.9% vs 99.95% weaker |
| R11 | RISEPath phases | Partly met: duration of Oracle-to-HANA migration not documented; plan back from 2027-06-30; schedule risk R2 in B |
Bold commitment chosen: 20% of Lot A fee released on verified R1, R3, R4 evidence, tied to the customer's top pain (verified, finished migration). Verified by the customer through named measurements. Coverage check in B section 5: only partly covered by a documented model; approvals listed.

## 6. Decisions and judgement calls
- **No requirement is marked "met".** The rule is: met only if a documented capability meets or beats the target. For every requirement at least one component is weaker or undocumented. I prefer an honest matrix to unsupported claims, since the RfP states that unsupported claims are scored down.
- **Lot B model.** I did not propose an outcome-share fee for year 1 because the documented prerequisite is 12 months of ticket data; Ferrostahl's history sits with the incumbent.
- **Items not used:** AgentMesh (maturity 5) and Distill (maturity 4) are immature for a customer who asks for no experiments; AutonomousOps, ShieldOps, ManagedCloud: no matching need documented (ManagedCloud noted as a possible infrastructure option).
- **Rates and prices:** not in any customer-specific concept; marked "to be set by the 3C deal desk". Rate bands appear only in B.
- **People:** the account-team roster and stakeholder profiles exist in the Ferrostahl bundle. I did not name individuals in A and used no stakeholder assessments. Roles only.

## 7. Access limitations and their effect
- `account/ferrostahl` is available only as "No confidential content". Many concepts show "restricted reference" for their sources, so I could not follow where facts came from; I did not try other routes or guess. Effect: B lists what is not available (stakeholder assessments, commercial history, risk views, decisions, interview notes).
- The user belongs to a different account team (AluTech). I flagged in B section 0 that the Ferrostahl account team should review before release; I did not speculate about hidden content.
- No tool call failed in this session.

## 8. Open items for the user
See B section 9: confirm account ownership, optionally select `portfolio/cloud`, deal-desk prices, approval of at-risk mechanism and SLAs, handling of the closed Q&A window.
