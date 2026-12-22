"""kit_box.py -- after a program ends, the calculator shows what it returned in a box of five lines and drops the rest without a mark.
too_long(name, texts) gives the texts that need more, by the letter widths of tools/msgbox_fit_v1.py (measured on the Virtual Calculator)."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', '..', 'tools'))
import msgbox_fit_v1 as _m
class _W(dict):
    def __missing__(s, k): return s[str(ord('m'))]                 # a letter that was not measured: as wide as the widest
_m._G = _W(_m._G)
def box(name, text): return _m.returned_lines(name, text)
def too_long(name, texts): return [(len(box(name, t)), t) for t in sorted(set(texts)) if t and len(box(name, t)) > 5]
def keep(lab):
    "every text that the sessions of a Lab return, kept in a set"
    out = set(); run = lab.run
    def go(*a, **k):
        p = run(*a, **k)
        if isinstance(p.ret, str): out.add(p.ret)
        return p
    lab.run = go; return out
