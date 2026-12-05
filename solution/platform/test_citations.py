"""verify_citations checks, no server and no API key needed. Run: python test_citations.py
Test data is derived from registry/policy/bundles, nothing fixed."""
from core import Platform

P = Platform()
ours, other = ("delphine", "account/alutech"), ("teodoro", "account/ferrostahl")


def conf_of(bundle):
    return next(k for k, c in P.concepts.items() if c["bundle"] == bundle and c["sensitivity"] == "confidential")


for pid, foreign in (ours, other):
    visible = next(k for k in P.concepts if P.check(pid, k)[0])
    secret = conf_of(foreign)
    assert not P.check(pid, secret)[0], "test premise: persona must not see this concept"
    missing = visible.rsplit("/", 1)[0] + "/no-such-concept-xyz"
    text = f"A `{visible}` and B `{missing}` and C `{secret}`, also bare {secret}."
    out, removed = P.verify_citations(pid, text)
    assert f"`{visible}`" in out and "[citation removed]" in out, out
    assert secret in removed and missing in removed and visible not in removed, removed
    assert secret not in out and missing not in out, out  # no removed ID anywhere, note included
    assert out.endswith("Citation check: 2 citations removed (not found or not accessible)"), out  # secret + missing

    clean, none = P.verify_citations(pid, f"fine `{visible}` and `S/4HANA`")
    assert none == [] and "Citation check" not in clean, clean

    vb = P.concepts[visible]["bundle"]
    other_bundle = next(k for k, c in P.concepts.items() if c["bundle"] != vb and P.check(pid, k)[0])
    _, removed = P.verify_citations(pid, f"`{other_bundle}`", selection=[vb])
    assert removed == [other_bundle], "unselected bundle must not be citable"
print("verify_citations ok")

import chat  # plain section labels: no server, no LLM

def _sections(text):
    facts, rec = chat.split_sections(text)
    ups = chat.followups(text)
    assert facts and rec and ups, (facts, rec, ups)
    assert "Facts" not in facts and "Fakten" not in facts and not facts.lstrip().startswith("#")
    assert "Recommendation" not in rec and "Empfehlung" not in rec and not rec.lstrip().startswith("#")
    return facts, rec, ups

en = """Core answer.

Facts:
- One documented fact.

Recommendation:
- Offer that item.

Follow-up questions:
- Who owns it?
"""
de = """Kurze Antwort.

Fakten:
- Ein belegter Satz.

Empfehlung:
- Dieses Item anbieten.

Weiterführende Fragen:
- Wer ist zustaendig?
"""
hashed = """## Facts
- One documented fact.

## Recommendation
- Offer that item.

## Follow-ups
- Who owns it?
"""
ef, er, eu = _sections(en)
df, dr, du = _sections(de)
hf, hr, hu = _sections(hashed)
assert "documented" in ef and "Offer" in er and eu == ["Who owns it?"], (ef, er, eu)
assert "belegter" in df and "Item" in dr and du == ["Wer ist zustaendig?"], (df, dr, du)
assert "documented" in hf and "Offer" in hr and hu == ["Who owns it?"], (hf, hr, hu)
loose = "facts\n- A fact.\nrecommendation\n- Advice here.\nFOLLOW-UP QUESTIONS\n- Next step?\n"
lf, lr, lu = _sections(loose)
assert "A fact" in lf and "Advice" in lr and lu == ["Next step?"], (lf, lr, lu)
de_loose = "FAKTEN\n- Ein Satz.\nempfehlung\n- Ein Rat.\nweiterführende fragen\n- Noch eine?\n"
dlf, dlr, dlu = _sections(de_loose)
assert "Satz" in dlf and "Rat" in dlr and dlu == ["Noch eine?"], (dlf, dlr, dlu)
nach = "## Facts\n- One documented fact.\n## Recommendations\n- Offer that item.\n## Nachfragen\n- Wer noch?\n"
nf, nr, nu = _sections(nach)
assert "documented" in nf and "Offer" in nr and nu == ["Wer noch?"], (nf, nr, nu)
assert chat.split_sections("The facts are in this sentence.\nNo label line.") == (None, None)
# the full answer keeps its labels; only the split fields drop them
assert "Facts:" in en and "Fakten:" in de and "## Facts" in hashed
print("sections ok")
