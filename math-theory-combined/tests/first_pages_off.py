"""The harness of tools/ppl_run_v3e.py with each lab's two new pages switched off.

Round 133 (23 Dec 2026) gave every combined lab a page at the start (a first activity) and a first page of
About and examples (how to read the result); the wording of both is ChatGPT's. The sessions scripted in
these tests were written before, so here the routine that draws such a page returns at once and the keys
land where they did. test_first_pages.py runs the six labs with the pages on.
"""
from ppl_run_v3e import Harness as _Harness


class Harness(_Harness):
    def load_text(self, text, filename='<ppl>'):
        _Harness.load_text(self, text, filename)
        for name in [n for n in self.funcs if n.endswith('_FrNote')]:
            _Harness.load_text(self, name + '(titleTxt,lineL,keyTxt)\nBEGIN\n  RETURN 0;\nEND;\n', '<first pages off>')
