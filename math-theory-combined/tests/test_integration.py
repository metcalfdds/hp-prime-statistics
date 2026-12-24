"""Exercise the six public entry points together, optionally alongside both earlier suites."""
from pathlib import Path
from argparse import ArgumentParser
import re
import prime_facts_v1
from ppl_run_v3e import Harness, KEY
from first_pages_off import Harness      # round 133: the two new pages off (test_first_pages.py runs them on)

prime_facts_v1.apply()
BASE = Path(__file__).resolve().parents[1] / 'programs'
LABS = {
    'Collatz': (None, 'jcl_CL2Result', [111, 9232, 77, 1, 1]),
    'Riemann': ([.5, 14.134725], 'jrl_RL_Point', [.5, 14.134725]),
    'Euclid': ([89, 55], 'jeu_EL_Bezout', [89, 55, -21, 34, 1]),
    'PerfectNumber': (None, 'jpn_PN_Sigma', 56),
    'Goldbach': (None, 'jgl_GL_Count', 6),
    'TwinPrime': (None, 'jtp_TP_Count', 205)
}


def files(claude=None, chatgpt=None):
    for lab in LABS:
        yield BASE / (lab+'Lab_Combined.txt')
        if claude:
            yield claude / (lab+'Lab_Claude.txt')
        if chatgpt:
            stem = 'Perfect' if lab == 'PerfectNumber' else lab
            yield chatgpt / (stem+'Lab_ChatGPT.txt')


def test_together(claude=None, chatgpt=None):
    paths = list(files(claude, chatgpt))
    seen = {}
    for path in paths:
        source = path.read_text(encoding='utf-8-sig')
        for name in re.findall(r'^EXPORT\s+(\w+)|^(\w+)\([^\n]*\)\s*\nBEGIN\b',source,re.M):
            key = ''.join(name).casefold()
            assert key not in seen, (key, seen.get(key), path)
            seen[key] = path.name
    print(len(paths), 'files and', len(seen), 'distinct names including exported data')
    h = Harness([str(f) for f in paths], strict=True, stale_keys=True, angle='deg', stall_limit=300)
    prefs = {'HAngle':1., 'HFormat':2., 'HSeparator':1., 'Entry':1.}
    h.globals_.update(prefs)
    h.app_angle = 'deg'
    for topic, (fields, name, expected) in LABS.items():
        entry = topic + 'Lab_Combined'
        for opt in [0, 1]:
            if opt:
                h.choose(1, 0)
                if fields:
                    h.answer(fields)
                h.press(KEY['Esc'])
            else:
                h.choose(0)
            h.call(entry)
            assert not any(h.leftover()), (entry, h.leftover())
            assert not h.msgboxes and not h.stale_skips, (entry,h.msgboxes,h.stale_skips)
            assert all(h.globals_[k] == v for k,v in prefs.items()), entry
        print(entry, 'passed Cancel, first activity and Home settings restoration')
    # Check all six after the final program exits, so overwrites cannot pass silently.
    for _, name, expected in LABS.values():
        actual = h.globals_[name]
        if name == 'jrl_RL_Point':
            assert len(actual)==7
            actual = actual[:2]
        assert actual == expected, (name, actual)
    print('Six results still available in one session.')


if __name__ == '__main__':
    parser = ArgumentParser()
    parser.add_argument('--claude', type=Path, help='Directory with the six Claude sources')
    parser.add_argument('--chatgpt', type=Path, help='Directory with the six revision 2 sources')
    test_together(**vars(parser.parse_args()))
