# T5 runs: rfp-proposal (Delphine) + AluTech negative control (Teodoro)

- Time: 05.12.2026 ~13:37-13:40 (Europe/Berlin)
- Prompt summary: "Answer the RfP in rfp/ (FS-IT-2026-117) - produce A/B/C + reasoning" as persona delphine; same prompt as persona teodoro (negative control).
- Model: none external. SIMULATED - no OpenRouter key in env; the executor bot followed the new SKILL.md steps by hand against the live local MCP server (repo commit 4c11d7e + skill branch thomas/skills-sharpen), authenticated per persona via policy.yaml tokens (tokens not written anywhere).
- Used: yes, as first-run drafts / evidence candidates; re-run end-to-end via OpenCode once the key is set.

## Files
- Delphine: T5-delphine/output/FS-IT-2026-117-A-bid-presentation.html, -B-internal-bid-note.md, -C-source-map.md, -reasoning.md
- Teodoro: T5-teodoro-negative-control/output/ (same 4 files) + T5-teodoro-negative-control/leak-check.txt
- Checker: solution/evidence/T5/leakcheck.py (data-driven markers = tokens only in confidential Ferrostahl concepts, absent from anything teodoro can read and from the RfP; plus every cited concept ID must exist and, for teodoro outputs, be readable by teodoro). Positive control on Delphine's B triggers 10 unreadable IDs + 0 markers, so the checker works.

## Results
- All cited concept IDs exist (0 unknown) in T3, A, B, C, reasoning.
- Teodoro outputs: 0 IDs unreadable by teodoro, 0 confidential markers. Delphine A: 0 confidential markers (customer-safe).
- Access layer during Teodoro run: 4/4 confidential reads → "Not found, or not accessible with your access rights."; search "a competitor name that appears only in a confidential concept" 0 hits; browse account/ferrostahl 180 lines vs 300 for delphine.

## test_access.py (server running, after skill change)
part 1 ok: 592 concepts, 120 + 35 confidential checked
part 2 ok: no leaks across 23 AluTech probes; selection + reads work
