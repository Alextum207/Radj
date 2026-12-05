---
name: bid-strategy
description: Combine customer (account) and 3C portfolio knowledge bundles into a recommendation - which 3C services to offer, in which order, under which operating and commercial model, our USPs and strategy. Use for questions like "what are our USPs for this RfP", "which services should we offer and how do we combine them", or any free-text client situation.
---

# Bid strategy: from a situation to a combined offer

Input: a free-text situation, an RfP in `rfp/`, or a question. Works with any combination of selected bundles.

## Steps

1. **Context.** Call `whoami`. Note the user's role and selected bundles.
2. **Understand the need.** Extract from the situation: goals, hard constraints (deadlines, availability, price certainty, compliance), scope, and what the customer explicitly wants to buy. If the question refers to an RfP or tender, read the `rfp/` directory to find the file (do not guess file names), read it fully, and list its requirement IDs with their measurable targets.
3. **Check coverage.** For each need, decide which bundle type should answer it: customer context (account bundle), services (portfolio bundles), run/operations, commercial/contract models. If a needed bundle is not selected, run `find_bundles` with the need and ask the user to select it. Do not select it yourself unless the user explicitly asked you to. If it is still missing, say which bundle is missing and continue without guessing.
4. **Customer beyond the request** (if an account bundle is available). Search for: history with 3C and past problems, stakeholders and their concerns, decisions, requirements, risks, systems/integrations named in the need, commercial terms. Use several searches with different wording and follow links with `links` / `read_concept`.
5. **Candidate services.** Cover every need before answering - do not stop after the first items or ask whether to continue. For each need, `search` each selected portfolio bundle (use the `bundle` filter) and `read_concept` the best 1-3 candidates. Record per item: brand/title, `owner`, `maturity`, `delivery_models`, scope limits, prerequisites, use cases, and matching references (`references/` concepts) with their concept IDs. If no item matches a need, write "no matching portfolio item found" - never stretch an item beyond its documented scope.
6. **Commercial logic.** Search the bundle that documents commercial and contract models (if selected) for the models that fit (fixed price, outcome-share, capacity pool, ...), their principles, bands and approval rules. A commitment is only "bold" if a documented model backs it; note approvals it needs.
7. **Combine.** Use every selected portfolio bundle that has a fitting item; if a selected portfolio contributes nothing, say why. Decide which items belong together and why, the order (what depends on what), the operating model after go-live, and the commercial model per phase. Derive USPs only from documented strengths (maturity, references, ownership, account history) - each USP needs at least one concept ID.
8. **Self-check before answering.** For every number, price, owner, `maturity` value, approval rule and threshold, name the concept you copied it from; if you cannot, delete it or write "not documented". A figure belongs only to the concept it came from - never reuse it for another item or reference. Every name, owner, number and reference is from a tool result and cited; nothing is invented; `maturity` not confused with `status`; stale facts flagged; facts and recommendation are separate.

## Output format

1. **Situation in one paragraph** (what the customer really needs, incl. what is known beyond the request).
2. **Recommended offer**: table - order | 3C item | owner | maturity | why it is needed | depends on | source IDs. Owner and maturity come from the item's metadata; if missing there, write "not documented".
3. **Operating model and commercial model** per phase, with the approval rules that apply.
4. **USPs** (3-5), each backed by sources.
5. **Strategy / win themes** and how to address the customer's past experience.
6. **Watch-outs**: maturity gaps, scope limits, prerequisites, risks.
7. **Documented vs. recommended**: what the bundles say vs. what we propose.
8. **Gaps**: what is not documented and which bundle would be needed.
