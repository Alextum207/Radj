---
name: rfp-proposal
description: Produce a complete bid for an RfP in rfp/ - A) customer-facing HTML bid presentation, B) 3C-internal bid note, C) source map, plus the reasoning log. Use when the user asks to answer, respond to or write a proposal for an RfP.
---

# RfP to complete proposal

Uses the `bid-strategy` skill (its ground rules apply here too) for the core reasoning. Writes four files to `output/`, prefixed with the RfP ID: `<id>-A-bid-presentation.html`, `<id>-B-internal-bid-note.md`, `<id>-C-source-map.md`, `<id>-reasoning.md`.

## Steps
1. **Context and requirements.** `whoami`. Read the `rfp/` directory to find the file (do not guess file names) and read it fully. Build the requirement list: every requirement ID with its measurable target, every response section the customer asks for (in its order), evaluation criteria and weights, commercial requirements, scope and out-of-scope, dependencies, deadlines.
2. **Bundles.** For each lot and requirement, use `find_bundles` and `search` to propose the bundles the scope needs: the customer's account bundle (only if this user may use it), portfolio bundles, operations, and whatever documents commercial and contract models. Do not assume a bundle name, and do not call `select_bundles` yourself. Propose the bundles and add them only after the user consents. Until then, work with the bundles already selected and record the gap. A coherent answer normally draws on at least four bundles; if fewer are relevant, selected or accessible, say why in the reasoning. Record each bundle and why.
3. **Bid-strategy steps** for the whole RfP scope, then per requirement:
   - evidence: the item, service-level spec, reference or account fact that backs it (concept IDs);
   - position: **met** only if a documented capability meets or beats the target; **partly met** if part is backed or a stretch needs approval; **not met** if nothing backs it. Partly / not met always gets a deviation entry with reason and price or risk effect - never a bare promise;
   - use the customer's situation beyond the RfP (history, earlier attempts, running projects, existing baselines, stakeholder concerns) to shape the approach - in A only in non-confidential form.
4. **Bold commitment.** Pick the one commitment 3C backs financially: (a) tied to the customer's top pain, (b) verifiable by the customer with a named measurement, (c) covered by a documented commercial model and inside its bands, with the model's mechanics checked against the engagement. If no model fully covers it, say what part is covered and which approval would be needed - do not offer it as covered. List the internal approvals (by deal size tier and by non-standard terms).
5. **Commercial proposal** per lot: model, why it fits, price structure (phases, milestones, at-risk share) within the documented bands, approval tier. Customer-specific prices or rates that the bundles do not document are left as "to be set by the deal desk", never invented. Internal account prices and margins go only to B.
6. **Sensitivity gate.** For every fact use the `sensitivity` of its source concept. A contains no confidential content: no people assessments or opinions about people, no internal margins, internal rates or approval thresholds, no internal risk views about the customer, nothing marked confidential. Rephrase what the customer itself said or published only if the source is not confidential; otherwise it goes to B only.
7. **Write the outputs.**
   - **A** `output/<id>-A-bid-presentation.html`: self-contained HTML deck (one `<section>` per slide, inline CSS, arrow-key or scroll navigation). Slides in the order the RfP asks, typically: executive summary with central promise; bold commitment and how to verify it; approach per lot (phases, milestones, acceptance criteria, dependencies); compliance matrix for every requirement (position + evidence); team and knowledge concept; at least three references; commercial proposal per lot with model and why; deviation table; top-5 risk register with mitigations. Specific to this customer, no generic text, every capability claim traceable.
   - **B** `output/<id>-B-internal-bid-note.md`: what we know beyond the RfP (history, stakeholders, politics, past problems, running projects), how the bid uses it, risks for 3C (delivery, commercial, reputational), approvals needed (bands, tiers, risk sharing, legal/finance sign-off), and an explicit list **"must NOT go to the customer"**.
   - **C** `output/<id>-C-source-map.md`: table - claim | used in (A/B) | concept ID(s) | sensitivity. Every claim about 3C or the customer is listed; claims without a source are labelled "assumption / recommendation".
   - **Reasoning** `output/<id>-reasoning.md`: requirement list, bundles used and why, searches made, how each requirement led to the chosen items and position, access limitations met (not found / not accessible) and how they shaped the answer.
8. **Final check.** Every requirement has a position and evidence or a deviation; no invented names, numbers or IDs; nothing confidential in A; C covers every claim in A and B; at least three references are real reference concepts. Tell the user where the files are and give the central promise in two sentences.

## Limited access
If `whoami` shows the customer's account bundle is not (fully) available to this user, still produce all four files from what is accessible, state in B and the reasoning that customer-specific knowledge was not available, and do not speculate about it or about why it is hidden.
