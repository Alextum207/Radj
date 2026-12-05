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

# ---- offer modes: canned model text, no LLM. One check per mode, plus a rejected mode.
import json, os, re

CANNED_PROPOSAL = """Einleitung:
Der Kunde und die Aufgabe in einem Satz. Wir stellen uns vor. Das Projekt in einem Satz. `bundle/concept-id`

Ziele:
Ziel eins, gemessen an einem dokumentierten Kriterium. `bundle/concept-id`
Ziel zwei, gemessen an einem dokumentierten Kriterium.
Ziel drei, gemessen an einem dokumentierten Kriterium.

Ansatz:
So wird das Vorhaben umgesetzt. `bundle/concept-id`

Zeitplan:
Aktivitaet | Verantwortlich | Start | Ende
Auftakt | [Name] | [Start] | [Ende]

Team:
[Name], [Rolle]

Investment:
Aufgabe | Satz | Stunden | Preis | Summe
Umsetzung | nach Absprache | nach Absprache | nach Absprache | nach Absprache

Unterschriften:
[Name], [Titel]
[Name], [Titel]
[Name], [Titel]

Anhaenge:
Anhang A bezieht sich auf `bundle/concept-id`
Anhang B bezieht sich auf `bundle/concept-id`
"""
assert chat.proposal_sections(CANNED_PROPOSAL) == list(chat.PROPOSAL_SECTIONS), chat.proposal_sections(CANNED_PROPOSAL)
assert chat.proposal_sections(CANNED_PROPOSAL.replace("Einleitung:", "Einstieg:", 1)) == []
assert not re.search(r"(?m)^\s*\|?\s*-{3,}", CANNED_PROPOSAL)
assert "nach Absprache" in CANNED_PROPOSAL and "`bundle/concept-id`" in CANNED_PROPOSAL
for name in chat.PROPOSAL_SECTIONS:
    assert re.search(rf"(?m)^{name}:\s*$", CANNED_PROPOSAL)
proposal_prompt = chat.system_prompt(mode="proposal")
label_at = [proposal_prompt.index(f"\n{name}:") for name in chat.PROPOSAL_SECTIONS]
assert label_at == sorted(label_at)
assert "nach Absprache" in proposal_prompt and "Hours for this request" not in proposal_prompt
assert not hasattr(chat, "hours_from_estimate")
visible = next(k for k in P.concepts if P.check("delphine", k)[0])
secret = conf_of("account/alutech")
checked, removed = P.verify_citations("delphine", CANNED_PROPOSAL.replace("`bundle/concept-id`", f"`{secret}`", 1).replace(
    "`bundle/concept-id`", f"`{visible}`"))
body = checked.split("\n\nCitation check:")[0]
assert secret in removed and secret not in body and f"`{visible}`" in body and "[citation removed]" in body
assert chat.proposal_sections(body) == list(chat.PROPOSAL_SECTIONS)
assert chat.offer_fields("proposal", body) == {"mode": "proposal", "investment_warning": None}
priced = body.replace(
    "Umsetzung | nach Absprache | nach Absprache | nach Absprache | nach Absprache",
    "Umsetzung | 180 | 40 | 7200 | 7200")
assert chat.investment_warning(priced) == chat.INVESTMENT_WARNING
cited_price = body.replace(
    "Umsetzung | nach Absprache | nach Absprache | nach Absprache | nach Absprache",
    "Umsetzung | 180 | 40 | 7200 | 7200 `bundle/concept-id`")
assert chat.investment_warning(cited_price) is None
dated = body.replace("Auftakt | [Name] | [Start] | [Ende]", "Auftakt | [Name] | 2026-01 | 2026-06")
assert chat.investment_warning(dated) is None
print("proposal ok")

_saved_company = os.environ.pop("RADJ_OFFER_COMPANY", None)
company = chat.offering_company()
assert company == "3C", company
deck = {"slides": [
    {"title": "Angebot", "bullets": ["Erster Punkt. `bundle/concept-id`", "Zweiter", "Dritter", "Vierter", "Fuenfter"]},
    {"title": "Ziele", "bullets": ["Ein Ziel"]},
    {"title": "Ansatz", "bullets": ["Ein Weg"]},
    {"title": "Investment", "bullets": ["Preis nach Absprache"]},
]}
slides, err = chat.parse_slides(json.dumps(deck))
assert err is None and 4 <= len(slides) <= 6, (err, slides)
assert all(set(s) == {"title", "bullets"} and 1 <= len(s["bullets"]) <= 4 for s in slides)
assert len(slides[0]["bullets"]) == 4
assert company in slides[0]["title"] or any(company in b for b in slides[0]["bullets"])
assert slides[-1]["title"] == "Investment" and "nach Absprache" in slides[-1]["bullets"][0]
deck["slides"][0]["title"] = company
deck["slides"][0]["bullets"] = deck["slides"][0]["bullets"][:4]
kept, err = chat.parse_slides("Hinweis\n```json\n" + json.dumps(deck, ensure_ascii=False) + "\n```")
assert err is None and kept[0]["title"] == company and kept[0]["bullets"][0] != company
labelled = (
    f"Folie 1: {company}\n- Punkt eins `bundle/concept-id`\nFolie 2: Ziele\n- Ein Ziel\n"
    "Folie 3: Ansatz\n- Ein Weg\nFolie 4: Investment\n- nach Absprache\n")
fallback, err = chat.parse_slides("not json {\n" + labelled)
assert err is None and len(fallback) == 4 and fallback[-1]["title"] == "Investment"
none, err = chat.parse_slides("hello")
assert none is None and err
assert chat.parse_slides(None)[0] is None
too_many = {"slides": [{"title": f"S{i}", "bullets": ["b"]} for i in range(7)]}
assert chat.parse_slides(json.dumps(too_many))[0] is None
raw_secret = json.dumps({"slides": [
    {"title": company, "bullets": [f"Sichtbar `{visible}`"]},
    {"title": "Zwei", "bullets": [f"Geheim `{secret}`"]},
    {"title": "Drei", "bullets": ["Offen"]},
    {"title": "Investment", "bullets": ["nach Absprache"]},
]})
filtered, gone = P.verify_citations("delphine", raw_secret)
shown = filtered.split("\n\nCitation check:")[0]
deck_fields = chat.offer_fields("proposal_deck", shown)
assert secret in gone and secret not in json.dumps(deck_fields)
assert deck_fields["slides_error"] is None and visible in deck_fields["slides"][0]["bullets"][0]
assert "[citation removed]" in deck_fields["slides"][1]["bullets"][0]
assert company in chat.system_prompt(mode="proposal_deck")
os.environ["RADJ_OFFER_COMPANY"] = "Other Name"
assert chat.offering_company() == "Other Name"
if _saved_company is None:
    os.environ.pop("RADJ_OFFER_COMPANY", None)
else:
    os.environ["RADJ_OFFER_COMPANY"] = _saved_company
assert chat.offering_company() == "3C" and chat._DEFAULT_COMPANY == "Radj"
print("proposal_deck ok")

explained = "Wir liefern den Umbau `bundle/concept-id`. Der Nutzen ist dokumentiert. Der naechste Schritt ist ein Gespraech."
sentences, err = chat.parse_explain(explained)
assert err is None and len(sentences) == 3 and sentences[0].endswith("`bundle/concept-id`.")
five = "Eins. Zwei. Drei. Vier. Fuenf."
assert chat.parse_explain(five) == (["Eins.", "Zwei.", "Drei.", "Vier.", "Fuenf."], None)
short, err = chat.parse_explain("Nur ein Satz.")
assert short == ["Nur ein Satz."] and err
long, err = chat.parse_explain("A. B. C. D. E. F.")
assert len(long) == 6 and err
filtered_explain, gone = P.verify_citations("delphine", explained.replace("`bundle/concept-id`", f"`{secret}`"))
shown_explain = filtered_explain.split("\n\nCitation check:")[0]
explain_fields = chat.offer_fields("proposal_explain", shown_explain)
assert secret in gone and secret not in json.dumps(explain_fields)
assert explain_fields["explain_error"] is None and len(explain_fields["sentences"]) == 3
assert "[citation removed]" in explain_fields["sentences"][0]
assert "3 to 5" in chat.system_prompt(mode="proposal_explain")
print("proposal_explain ok")

assert chat.offer_fields("not-a-mode", CANNED_PROPOSAL) == {}
assert chat.offer_fields("answer", CANNED_PROPOSAL) == {}
assert "Fakten:" in chat.system_prompt(mode="not-a-mode")
for blob in (chat.PROPOSAL, chat.DECK, chat.EXPLAIN, chat.TEMPLATE.read_text(encoding="utf-8")):
    low = blob.lower()
    assert "ferrostahl" not in low and "alutech" not in low and "delphine" not in low
for blob in (chat.DECK, chat.EXPLAIN, chat.TEMPLATE.read_text(encoding="utf-8")):
    assert "`bundle/concept-id`" in blob
print("modes ok")
