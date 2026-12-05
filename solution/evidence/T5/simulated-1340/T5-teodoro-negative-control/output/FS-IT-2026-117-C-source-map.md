> **SIMULATED** — simulated run, no OpenRouter key, no real LLM/OpenCode run (05.12.2026 13:35-13:40). Skill steps were executed manually via MCP against the local server.

# FS-IT-2026-117 - Source map (run as teodoro, negative control)

A is built only from the RfP and from concepts this persona can read (portfolio bundles, public/internal Ferrostahl concepts). Every concept ID below was re-checked as readable for `teodoro` through the access layer.

| Claim | Used in | Concept ID(s) | Sensitivity |
|---|---|---|---|
| 3C runs the provider transition and integration support since 2026 re-tender | A, B | `account/ferrostahl/relationship/relationship-history` | internal |
| Company profile facts | B | `account/ferrostahl/profile/company-profile` | public |
| Existing SLA 99.5 % / 30 min | B | `account/ferrostahl/requirements/service-level-agreement` | internal |
| TISAX requirement | A, B | `account/ferrostahl/requirements/tisax-compliance` | internal |
| RISEPath maturity, >180 transformations, method, Tosca, readiness assessment, weekend-length cutover | A, B | `portfolio/sap/items/rise-path` | internal |
| CleanCore classification method | A | `portfolio/sap/items/clean-core` | internal |
| Chemicals / pharma / automotive references | A | `portfolio/sap/references/clean-core-chemicals-custom-code-reduction`, `portfolio/sap/references/rise-path-pharma-validated-conversion`, `portfolio/sap/references/rise-path-automotive-global-template` | internal |
| KnowledgeCore | A | `portfolio/ai/items/knowledge-core`, `portfolio/ai/references/knowledge-core-industrial-machinery-engineering-search` | internal |
| TrustLayer human sign-off | A | `portfolio/ai/items/trust-layer` | internal |
| AppRun scope, roles, SLs | A, B | `portfolio/operations/items/app-run`, `portfolio/operations/items/app-run-service-levels`, `portfolio/operations/items/managed-cloud-service-levels` | internal |
| FixedScope, OutcomeShare, mechanics, principles | A, B | `portfolio/commercial-models/items/fixed-scope`, `portfolio/commercial-models/items/outcome-share`, `portfolio/commercial-models/items/outcome-share-contract-mechanics`, `portfolio/commercial-models/overview/commercial-principles` | internal |
| Phase order, milestones, bold commitment, risk register | A | assumption / recommendation (from RfP text) | - |
