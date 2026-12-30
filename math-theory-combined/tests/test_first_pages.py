"""Run the two new pages of each combined lab with the project desktop harness.

Round 133 (23 Dec 2026): every lab starts with a page that gives a first activity, and About opens
with a page on how to read the result. The wording is ChatGPT's (verify/round133/wording.json).
The other tests in this directory switch these pages off (first_pages_off.py). This one runs the
labs as a student meets them. The harness records drawing commands; check the look on a Prime.
"""
import json
from pathlib import Path
from ppl_run_v3e import Harness, KEY
import prime_facts_v1

prime_facts_v1.apply()

ROOT = Path(__file__).resolve().parents[2]
WORDS = json.loads((ROOT / "verify" / "round133" / "wording.json").read_text(encoding="utf-8"))["programs"]
KEY6 = (293, 229)          # the sixth touch key: Start, Next or Exit
# round 150 (30 Dec 2026): a comma before the last "and" of a list, in three of the labs
COMMAS = (("55, 55 and 11", "55, 55, and 11"), ("are 1, 2 and 3.", "are 1, 2, and 3."), ("(11,13) and (17,19)", "(11,13), and (17,19)"))


def today(text):
    for old, new in COMMAS:
        text = text.replace(old, new)
    return text


def said(page):
    return " ".join(" ".join(page.lines()).split())


def session(source, *choices):
    h = Harness(str(source), strict=True, stale_keys=True, angle="deg")
    h.choose(*choices)
    return h


def test_first_pages():
    for source in sorted((ROOT / "math-theory-combined" / "programs").glob("*_Combined.txt")):
        name = source.stem
        entry = WORDS[name]
        lab = name.replace("_Combined", "")
        # 1. the page at the start, then Cancel in the menu
        h = session(source, 0)
        h.tap(*KEY6)
        h.call(name)
        first = h.screens[0]
        assert first.has(lab + ": try this first"), (name, first.lines())
        assert today(entry["first"]) in said(first), (name, said(first))
        assert not any(t.clipped for t in first.texts), name
        assert not any(h.leftover()), (name, h.leftover())
        items = h.chooses[0].items
        about = [i for i, label in enumerate(items, 1) if label.startswith("About")]
        assert len(about) == 1 and items[-1] == "Exit", (name, items)
        # 2. a key starts the lab as well
        h = session(source, len(items))
        h.press(KEY["Enter"])
        h.call(name)
        assert h.screens[0].has(lab + ": try this first") and not any(h.leftover()), name
        # 3. About opens with the page on reading the result; Next leads to the page that was first
        h = session(source, about[0], len(items))
        h.tap(*KEY6).tap(*KEY6).tap(*KEY6)          # Start, Next, Exit
        h.call(name)
        pages = [p for p in h.screens if p.has("About: reading the result")]
        assert pages and today(entry["help"]) in said(pages[0]), (name, [said(p)[:80] for p in h.screens])
        assert not any(t.clipped for t in pages[0].texts), name
        rest = h.screens[h.screens.index(pages[-1]) + 1:]
        assert rest and not rest[0].has("About: reading the result") and not any(h.leftover()), (name, h.leftover())
        # 4. Esc on that page goes back to the menu
        h = session(source, about[0], len(items))
        h.tap(*KEY6)
        h.press(KEY["Esc"])
        h.call(name)
        assert sum(p.has("About: reading the result") for p in h.screens) >= 1 and not any(h.leftover()), name
        assert len(h.chooses) == 2, (name, len(h.chooses))
        print(name, "passed: the first activity, About's page on the result, a key, a tap and Esc")
    print("Six labs passed with the two new pages on.")


if __name__ == "__main__":
    test_first_pages()
