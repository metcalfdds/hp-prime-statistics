#!/usr/bin/env python3
"""make_tlg_r23.py -- Round 23 (28 Nov 2026): tools/make_tlg1_v7.py from tools/make_tlg1_v6.py, by exact replacements.

WHY.  The general version of TTestLab is always BUILT from the advanced one (tools/README.md), and v6 of the builder
reads programs/TTestLab_beta1n.txt and writes programs/TTestLabG_beta1k.txt, neither of which is there any more: both
programs carry the label now.  v7 is v6 for the labeled pair: it reads programs/TTestLab_beta_ver01.txt, whose code is
beta 1n's line for line, applies the same renames and the same 50 blocks (tools/tlg1_v6_blocks.txt, unchanged), and
gives the result the general version's own header, which is beta 1k's with the label's title line and the label's entry.
What it builds is programs/TTestLabG_beta_ver01.txt byte for byte (verify/verify_round23_labels_v1.py, part TG), so the
chain from the advanced version to the general one holds under the new names.

Called by make_tools_r23.py:   python3 verify/round23/make_tools_r23.py tlg
"""
import io, os


def main(old, wr, rep, git_rm, N, ROOT, BASE):
    n0 = N[0]
    g = io.open(os.path.join(ROOT, 'programs', 'TTestLabG_beta_ver01.txt'), encoding='utf-8').read().split('\n')
    first = [i for i, l in enumerate(g) if l.startswith('// beta ver01 (28 Nov 2026): Round 23: THE LABEL, AND NOTHING ELSE.')]
    assert len(first) == 1, first
    last = [i for i, l in enumerate(g) if l.startswith('// beta 1k (')][0]
    entry = g[first[0]:last]
    assert 5 <= len(entry) <= 9 and all(l.startswith('//') for l in entry), entry
    s = old('tools/make_tlg1_v6.py')
    s = rep(s, '"""make_tlg1_v6.py -- builds TTestLabG beta 1k, the GENERAL version of TTestLab, from TTestLab beta 1n (the advanced\n'
               'version), by exact replacements: every block must find its lines exactly once, or the build stops.\n',
            '"""make_tlg1_v7.py -- builds TTestLabG_beta_ver01, the GENERAL version of TTestLab, from TTestLab_beta_ver01 (the\n'
            'advanced version), by exact replacements: every block must find its lines exactly once, or the build stops.\n\n'
            'v7 (Round 23, 28 Nov 2026) is v6 for the pair under its new names.  Round 23 gave every program the label\n'
            '_beta_ver01 and changed no line of either program\'s code, so the CODE is built exactly as v6 built it, by the same\n'
            'renames and the same blocks (tools/tlg1_v6_blocks.txt, which is unchanged and keeps its name), and the HEADER is the\n'
            'general version\'s own, beta 1k\'s from git, with the label in its title line and the label\'s entry at the head of its\n'
            'history (ENTRY below, the lines that verify/round23/make_round23.py wrote).  The next change to TTestLab makes both\n'
            'programs _beta_ver02, and the next version of this script is written for those lines.\n', where='tlg head')
    s = rep(s, 'Run from the repository\'s root:   python3 tools/make_tlg1_v6.py [programs/TTestLab_beta1n.txt] [OUTDIR]\n',
            'Run from the repository\'s root:   python3 tools/make_tlg1_v7.py [programs/TTestLab_beta_ver01.txt] [OUTDIR]\n', where='tlg run')
    s = rep(s, "BASE = '44652dd'                       # the commit that holds TTestLabG beta 1j, whose header this version continues\n",
            "BASE = '%s'      # the commit that holds TTestLabG beta 1k, whose header this version continues\n" % BASE, where='tlg base')
    s = rep(s, "os.path.join('programs', 'TTestLab_beta1n.txt')", "os.path.join('programs', 'TTestLab_beta_ver01.txt')", where='tlg adv')
    s = rep(s, "if '// TTESTLAB - beta 1n' not in adv: stop('%s is not TTestLab beta 1n' % ADV)\n"
               "old = subprocess.run(['git', 'show', BASE + ':programs/TTestLabG_beta1j.txt'], check=True, capture_output=True).stdout.decode('utf-8')\n",
            "if '// TTESTLAB - beta ver01' not in adv: stop('%s is not TTestLab_beta_ver01' % ADV)\n"
            "old = subprocess.run(['git', 'show', BASE + ':programs/TTestLabG_beta1k.txt'], check=True, capture_output=True).stdout.decode('utf-8')\n", where='tlg old')
    s = rep(s, "# ---------------------------------------------------------------- 3. the header: beta 1j's, with this version's block\n",
            "# ---------------------------------------------------------------- 3. the header: beta 1k's, with the label\n", where='tlg header note')
    a = s.index("rep('// TTESTLABG - beta 1j   (the general version of TTestLab)'")
    b = s.index("for bad in ('tt_', 'TTESTLAB(', 'TTestLab ', 'beta 1n', 'beta 1m', 'beta 1l'):")
    N[0] += 1
    s = (s[:a] +
         "rep('// TTESTLABG - beta 1k   (the general version of TTestLab)', '// TTESTLABG - beta ver01   (the general version of TTestLab)')\n"
         "ENTRY = [\n" + ''.join('    %r,\n' % l for l in entry) + "]\n"
         "old_hist = re.search(r'^// beta 1k \\([^)]*\\):', hdr, re.M).group(0)\n"
         "rep(old_hist, '\\n'.join(ENTRY) + '\\n' + old_hist)\n\n" + s[b:])
    s = rep(s, "io.open(os.path.join(OUT, 'TTestLabG_beta1k.txt'), 'w', encoding='utf-8', newline='').write(s)\n"
               "print('TTestLab beta1n -> TTestLabG beta1k: %d blocks, %d lines' % (len(blocks), s.count('\\n')))\n",
            "io.open(os.path.join(OUT, 'TTestLabG_beta_ver01.txt'), 'w', encoding='utf-8', newline='').write(s)\n"
            "print('TTestLab_beta_ver01 -> TTestLabG_beta_ver01: %d blocks, %d lines' % (len(blocks), s.count('\\n')))\n", where='tlg out')
    wr('tools/make_tlg1_v7.py', s)
    git_rm('tools/make_tlg1_v6.py')
    print('tools/make_tlg1_v7.py written (%d replacements), v6 removed; tools/tlg1_v6_blocks.txt is unchanged' % (N[0] - n0))
