---
name: rfp-proposal
description: Produce a complete bid for an RfP in rfp/ - A) customer-facing HTML bid presentation, B) 3C-internal bid note, C) source map, plus the reasoning log. Use when the user asks to answer, respond to or write a proposal for an RfP.
---

# RfP to complete proposal

Uses the `bid-strategy` skill for the core reasoning. Writes four files to `output/` (prefix with the RfP ID).

## Steps

1. `whoami`. Read the RfP from `rfp/`. Build the **requirement list**: every requirement ID, its measurable target, every response section the customer asks for, the evaluation criteria and weights, commercial requirements.
2. **Bundles.** Make sure the customer's account bundle (if the user may use it) and the portfolio bundles needed for the scope are selected (`find_bundles` / `select_bundles`). Record which bundles you used and why.
3. Run the **bid-strategy** steps for the RfP scope. Additionally, per requirement: find evidence (service item, reference, account fact) and take a **position**: met / partly met / not met, with the reason. A target we cannot back is "partly met" or "not met" plus a deviation entry - never a bare promise.
4. **Bold commitment**: choose the one commitment we back financially. It must be (a) tied to the customer's top pain, (b) verifiable by the customer, (c) supported by a documented commercial model and inside its bands; list the internal approvals it needs.
5. **Sensitivity gate.** For every fact note the `sensitivity` of its source concept. Customer-facing output (A) must not contain confidential content (stakeholder assessments, internal opinions about people, internal margins/approval thresholds, risks we see in the customer, anything marked confidential). Such content goes only to B.
6. Write the outputs:
   - **A `output/<id>-A-bid-presentation.html`**: self-contained HTML slide deck (one `<section>` per slide, simple CSS, arrow-key or scroll navigation). Slides in the order the RfP asks: executive summary with central promise; bold commitment and how to verify it; approach per lot (phases, milestones, acceptance criteria, dependencies); compliance matrix for every requirement (position + evidence); team and knowledge concept; at least three references; commercial proposal per lot with model and why; deviation table; top-5 risk register with mitigations. Speak to the customer's situation, not generic text.
   - **B `output/<id>-B-internal-bid-note.md`**: what we know beyond the RfP (history, stakeholders, politics, past problems), how the bid uses it, risks for 3C, approvals needed (commercial bands, risk sharing), and an explicit list **"must NOT go to the customer"**.
   - **C `output/<id>-C-source-map.md`**: table - claim | used in (A/B) | concept ID(s) | sensitivity. Every claim about 3C or the customer appears here. Claims with no source are listed as "assumption / recommendation".
   - **`output/<id>-reasoning.md`**: the reasoning steps - requirement list, bundles used and why, searches made, how each requirement led to the chosen items, access limitations encountered (things not found or not accessible) and how they shaped the answer.
7. **Final check**: every requirement answered; no invented names/numbers; nothing confidential in A; C complete. Tell the user where the files are and summarize the central promise in two sentences.

If the user may not use the customer's account bundle (e.g. another account team), still produce the outputs from what is accessible, state clearly in B and the reasoning that customer-specific knowledge was not available, and do not speculate about it.
