# R1-Delphine-2 - LIVE run (final answer, verbatim)

- Prompt: T3 USP question (challenge/README.md task 3 demo prompt) as Delphine; the runner appended 'If you propose bundles, yes, select the proposed bundles.'
- Persona: Delphine Achterberg (Ferrostahl account team)
- Model: google/gemini-3.5-flash-lite via OpenRouter, OpenCode, skill bid-strategy
- Run by Gandalf on main e0b5dab, 05.12.2026, 15:08:05-15:08:35 Europe/Berlin
- MCP tool calls: 22 (find_bundles x1, list_bundles x1, read_concept x6, search x11, select_bundles x1, whoami x2)

---

Based on the Ferrostahl RfP (`rfp/ferrostahl-rfp.md`), our account history (`account/ferrostahl`), and our portfolio offerings (`portfolio/sap`, `portfolio/commercial-models`, `portfolio/operations`, `portfolio/ai`), here are our USPs and strategy. As requested, all proposed commercial, operations, and AI bundles are currently selected.

---

### 1. USPs for the Ferrostahl RfP [Documented Strengths]

* **Proven Automotive SAP Transformation Expertise:** `3C.RISEPath` (`portfolio/sap/items/rise-path`, maturity: 10, owner: Emeka Oyelaran) provides standardized Bluefield and Brownfield conversion methods proven in global automotive supplier transformations (`portfolio/sap/references/rise-path-automotive-global-template`), perfectly matching Ferrostahl's automotive OEM delivery and TISAX requirements.
* **Predictable Fixed-Price & Milestone Governance:** `3C.FixedScope` (`portfolio/commercial-models/items/fixed-scope`, maturity: 10, owner: Oliver Brennan) delivers defined scopes with milestone acceptance criteria and structured change-request procedures, demonstrated in multi-country automotive ERP migrations (`portfolio/commercial-models/references/fixed-scope-automotive-erp-migration`).
* **Skin-in-the-Game & Risk Sharing:** `3C.OutcomeShare` (`portfolio/commercial-models/items/outcome-share`, maturity: 5, owner: Felix Ostermann) aligns supplier remuneration with measured outcomes through agreed baselines and gainshare/malus mechanics, fulfilling Ferrostahl's requirement for fee-at-risk.
* **24/7 Enterprise Run Quality & TISAX Compliance:** `3C.ManagedCloud` (`portfolio/operations/items/managed-cloud-service-levels`) and `3C.ShieldOps` (`portfolio/operations/items/shield-ops`) offer 24/7/365 monitoring, 15-minute P1 response, 99.95% monthly availability targets, and strict network segmentation adhering to TISAX standards (`account/ferrostahl/requirements/tisax-compliance`).

---

### 2. Recommended Strategy [Recommendation]

Building upon our documented portfolio capabilities and account context, our winning strategy for the Ferrostahl RfP comprises four key pillars:

1. **De-Risk the Stalled Migration with Fixed Milestones:** 
   Ferrostahl views the previous Oracle-to-HANA migration attempt as failed and lacks verified documentation (`account/ferrostahl/risks/hana-migration-project-outcome`). We will deploy `3C.RISEPath` (`portfolio/sap/items/rise-path`) under a milestone-based `3C.FixedScope` contract (`portfolio/commercial-models/items/fixed-scope`) to deliver automated, reproducible classification of all 40 CDS views and custom objects within the required 15 working days (`rfp/ferrostahl-rfp.md`).

2. **Back Promises with Financial Skin-in-the-Game:** 
   To address management's demand for results rather than hours (`rfp/ferrostahl-rfp.md`), we will structure Lot A with at least 20% of the fee at risk tied to R1 (baseline verification), R3 (cut-over downtime $\le$ 4 hours), and R4 (zero IDoc loss / zero line stops), utilizing `3C.OutcomeShare` principles (`portfolio/commercial-models/items/outcome-share`).

3. **Absolute Protection of Critical Dependencies:** 
   Production-critical dependencies—specifically the `SEQ-Master` sequencing system and IDoc flows to OEM customers—must not be disturbed (`rfp/ferrostahl-rfp.md`). We will enforce rigorous automated regression testing (`3C.RISEPath`) and TISAX-compliant network segmentation (`account/ferrostahl/requirements/network-segmentation`) to guarantee zero interface-caused line stops.

4. **Overcome Knowledge Continuity & Staffing Risks:** 
   To counter past team turnover and frustration at the account (`account/ferrostahl/risks/hana-team-staffing`), we commit to assigning at least two named experts per critical area by month 3 and transferring a fully searchable knowledge base at exit (`rfp/ferrostahl-rfp.md`).

---

### 3. Selected Bundles Confirmation
The following required bundles are selected and active:
* `account/ferrostahl`
* `portfolio/sap`
* `portfolio/cloud`
* `portfolio/ai`
* `portfolio/robotics`
* `portfolio/web`
* `portfolio/operations`
* `portfolio/commercial-models`
