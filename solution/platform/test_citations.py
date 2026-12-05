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
    body = out.split("Citation check:")[0]
    assert secret not in body and missing not in body, body  # gone from the answer itself
    assert "Citation check:" in out and secret in out.split("Citation check:")[1]  # visible note lists them

    clean, none = P.verify_citations(pid, f"fine `{visible}` and `S/4HANA`")
    assert none == [] and "Citation check" not in clean, clean

    vb = P.concepts[visible]["bundle"]
    other_bundle = next(k for k, c in P.concepts.items() if c["bundle"] != vb and P.check(pid, k)[0])
    _, removed = P.verify_citations(pid, f"`{other_bundle}`", selection=[vb])
    assert removed == [other_bundle], "unselected bundle must not be citable"
print("verify_citations ok")
