"""Reconstruct the 18 teaching illustrations on a desktop, using the original PPL.

Point --claude and --chatgpt at the two source directories pinned in README.md.
The combined programs are loaded from the folder beside this one.
"""
from argparse import ArgumentParser
from pathlib import Path

from page_render_v1 import Renderer, paint
from ppl_run_v3e import KEY
import prime_facts_v1

prime_facts_v1.apply()
LABS = ['Collatz', 'Riemann', 'Euclid', 'PerfectNumber', 'Goldbach', 'TwinPrime']


def render(lab, flavor, folder, output):
    stem = 'Perfect' if flavor == 'ChatGPT' and lab == 'PerfectNumber' else lab
    name = stem + 'Lab_' + flavor
    h = Renderer(str(folder/(name+'.txt')), idle_key=KEY['Esc'], stall_limit=700)
    if flavor == 'ChatGPT':
        if lab == 'Collatz':
            h.choose(1, 1, 0).answer([27])
        elif lab == 'TwinPrime':
            h.answer([10000])
        else:
            values = {'Euclid':[89,55], 'PerfectNumber':[28], 'Goldbach':[100],
                      'Riemann':[.5,14.134725]}
            h.choose(1, 0).answer(values[lab])
    elif flavor == 'Claude':
        if lab == 'PerfectNumber':
            # The desktop interpreter lacks REVERSE. Only the earlier source uses it.
            h._table['REVERSE'] = lambda args, site: list(reversed(args[0]))
        if lab == 'Euclid':
            h.choose(1, 0).answer([89,55])
        elif lab == 'Riemann':
            h.choose(2, 0).answer([50])
        elif lab == 'TwinPrime':
            h.choose(2, 0)
        else:
            h.choose(1, 0)
    else:
        if lab == 'Riemann':
            h.choose(1, 0).answer([.5,14.134725])
        elif lab == 'Euclid':
            h.choose(1, 0).answer([89,55]).tap(125,230)
        elif lab == 'Collatz':
            h.choose(3, 4, 1, 6, 7).answer([1,300])
        elif lab == 'Goldbach':
            h.choose(3, 5).answer([4,1002])
        elif lab == 'TwinPrime':
            h.choose(3, 0)
        else:
            h.choose(1, 0)
    h.press(KEY['Esc'])
    h.call(name)
    assert h.screens and not h.msgboxes, (name, h.msgboxes)
    dest = output / (lab+'_'+flavor+'.png')
    paint(h.screens[-1], str(dest))
    print(dest)


if __name__ == '__main__':
    parser = ArgumentParser(description=__doc__)
    parser.add_argument('--claude', required=True, type=Path)
    parser.add_argument('--chatgpt', required=True, type=Path)
    parser.add_argument('--output', type=Path, default=Path('reconstructed'))
    args = parser.parse_args()
    args.output.mkdir(exist_ok=True, parents=True)
    for version, path in [('ChatGPT',args.chatgpt), ('Claude',args.claude),
                          ('Combined',Path(__file__).resolve().parents[1]/'programs')]:
        for topic in LABS:
            render(topic, version, path, args.output)
