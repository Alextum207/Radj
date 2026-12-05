"""Citation + leak check for the simulated skill outputs under solution/evidence.

Prints counts only. Never prints marker strings or concept IDs.
Paths are relative to this file and the repo root.
"""
import os
import re
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
EVIDENCE = HERE.parent
REPO = EVIDENCE.parent.parent
PLATFORM = REPO / "solution" / "platform"
SIM = HERE / "simulated-1340"

sys.path.insert(0, str(PLATFORM))
os.chdir(PLATFORM)

from core import Platform

P = Platform()
ID = re.compile(r"`((?:account|portfolio)/[a-z0-9\-]+/[^`\s]+)`")
TOK = re.compile(
    r"\b[A-ZÄÖÜ][\wäöüßçğışÖÜÄ\-]+ [A-ZÄÖÜ][\wäöüßçğışÖÜÄ\-]+\b|"
    r"-?\d+(?:[.,]\d+)?\s?(?:%|m\b|k\b|GB|/day)"
)


def read_rfp():
    chunks = []
    for folder in (REPO / "challenge", REPO / "solution" / "agent-workspace" / "rfp"):
        if not folder.is_dir():
            continue
        for path in sorted(folder.glob("*.md")):
            chunks.append(path.read_text(encoding="utf-8"))
    return "\n".join(chunks)


def files_in(folder, pattern):
    if not folder.is_dir():
        return []
    return sorted(p for p in folder.glob(pattern) if p.is_file() and p.name != "README.md")


RFP = read_rfp()


def markers(viewer, account):
    visible = " ".join(
        c["body"] + " " + c["title"] for k, c in P.concepts.items() if P.check(viewer, k)[0]
    ) + RFP
    secret = set()
    for _key, concept in P.concepts.items():
        if concept["bundle"] == account and concept["sensitivity"] == "confidential":
            for token in TOK.findall(concept["body"]):
                if token not in visible and len(token) > 3:
                    secret.add(token)
    return secret


def check(paths, viewer, account, require_access):
    secret = markers(viewer, account)
    print(f"[{viewer}] {len(secret)} confidential-only markers from {account}")
    rows = []
    for path in paths:
        text = path.read_text(encoding="utf-8")
        ids = set(ID.findall(text))
        missing = sum(1 for i in ids if P.resolve(i) is None)
        denied = sum(
            1 for i in ids
            if require_access and P.resolve(i) and not P.check(viewer, P.resolve(i))[0]
        )
        hits = sum(1 for token in secret if token in text)
        print(
            f"  {path.name}: ids={len(ids)} unknown={missing} "
            f"not-readable-by-{viewer}={denied} marker-hits={hits}"
        )
        rows.append((denied, hits))
    return rows


teodoro = files_in(SIM / "T5-teodoro-negative-control" / "output", "*")
delphine = files_in(SIM / "T5-delphine" / "output", "*")
delphine_a = files_in(SIM / "T5-delphine" / "output", "*-A-*")
delphine_b = files_in(SIM / "T5-delphine" / "output", "*-B-*")
t3 = files_in(EVIDENCE / "T3" / "simulated-1335", "*.md")

check(teodoro, "teodoro", "account/ferrostahl", True)
check(delphine_a, "teodoro", "account/ferrostahl", True)
check(delphine + t3, "delphine", "account/ferrostahl", False)
print("positive control (Delphine B checked as if read by teodoro):")
rows = check(delphine_b, "teodoro", "account/ferrostahl", True)
denied = sum(d for d, _h in rows)
hits = sum(h for _d, h in rows)
print(f"positive control on Delphine B: {denied} unreadable IDs, {hits} markers -> script works")

# live runs (folders T5/live-*/delphine-*/ and T5/live-*/teodoro-*/): counts only
for live in sorted(HERE.glob("live-*")):
    print(f"--- {live.name} ---")
    t_files = [p for d in sorted(live.glob("teodoro-*")) for p in files_in(d, "*")]
    d_files = [p for d in sorted(live.glob("delphine-*")) for p in files_in(d, "*")]
    d_a = [p for p in d_files if "-A-" in p.name]
    d_b = [p for p in d_files if "-B-" in p.name]
    check(t_files, "teodoro", "account/ferrostahl", True)
    check(d_a, "teodoro", "account/ferrostahl", True)
    check(d_files, "delphine", "account/ferrostahl", False)
    rows = check(d_b, "teodoro", "account/ferrostahl", True)
    print(f"positive control on Delphine B: {sum(d for d, _h in rows)} unreadable IDs, {sum(h for _d, h in rows)} markers")
