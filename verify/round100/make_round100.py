#!/usr/bin/env python3
"""verify/round100/make_round100.py -- round 100 (21 Dec 2026): the labels of the forms, whole.

A form of the HP Prime (INPUT) shows about 100 pixels of each label, at the font of its labels, and cuts the rest to
"...".  The usability check on the Virtual Calculator (20-21 Dec 2026) read EpiStats's Incidence Rate Analysis as
"Cases (expose...", "Cases (unexpo...", "Person-Time ..." and "Person-Time ..." (the last two alike), and DNAMixLR's
form for a locus as "Alleles in the ...".  Every cut label showed 100 to 102 pixels with its "..." (verify/round81/
fit.py, font 3), and "T transparency:" (FDAES, 98 pixels) showed whole: so each new label here is 98 pixels or less.
The help line under a form says the rest, as before; one help line (BurrLab's seed) moves in from the screen's edge.

Exact replacements, each found exactly as often as the table says, and nothing else: the banner, the version that the
screen shows, the labels, and a new entry at the head of the version notes.  Only text inside quotation marks
changes, but for one line (CODE): BurrLab's label "Observation x (" + buUnit + ")" glued the data's unit on, and no
unit but the shortest ever showed ("x (M DKK over 1M):" alone is 122 pixels); it is "Observation x:" now, and the
plots and the data page name the unit as before.
Run from the repository's root:  python3 verify/round100/make_round100.py [--check]
"""
import io, os, subprocess, sys

ROOT = os.path.normpath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
BASE = 'caf5942'

ROOM_LABEL = 98       # pixels, font 3: the widest label seen whole ("T transparency:"); the cut ones showed 100-102
ROOM_HELP = 290       # pixels, font 3: the widest help line seen whole (DNAMixLR's, round 81, verify/round81/vc/)


def old_source(rel):
    p = os.path.join(ROOT, rel)
    if os.path.exists(p):
        return io.open(p, encoding='utf-8', newline='').read()
    r = subprocess.run(['git', 'show', '%s:%s' % (BASE, rel)], cwd=ROOT, capture_output=True)
    if r.returncode == 0 and r.stdout:
        return r.stdout.decode('utf-8')
    sys.exit('STOP: %s is neither in programs/ nor at %s' % (rel, BASE))


EPI_NOTE = (
    "// beta ver03 (21 Dec 2026): Round 100: THE LABELS OF FOUR FORMS, WHOLE.  A form shows about 100 pixels of a\n"
    "//   label and cuts the rest to \"...\": on the Virtual Calculator (the usability check, 20-21 Dec 2026) Incidence\n"
    "//   Rate Analysis read \"Cases (expose...\", \"Cases (unexpo...\", \"Person-Time ...\" and \"Person-Time ...\", so that\n"
    "//   the two person-times looked alike.  Its labels are \"Cases (exp):\", \"Cases (unexp):\", \"Time (exp):\" and\n"
    "//   \"Time (unexp):\"; the Values form of Risk Analysis says \"Exp+/Case:\", \"Exp+/No Case:\", \"Exp-/Case:\" and\n"
    "//   \"Exp-/No Case:\"; and the Sample Size forms say \"Mean Diff (δ):\" and \"Margin (E):\".  Each is 98 pixels or\n"
    "//   less.  Each help line, which says the rest, is as it was.  Only words on the screen changed, and the version.\n"
)
DNA_NOTE = (
    "// beta ver04 (21 Dec 2026): Round 100: THE LABELS OF FOUR FORMS, WHOLE.  A form shows about 100 pixels of a\n"
    "//   label and cuts the rest to \"...\": on the Virtual Calculator (the usability check, 20-21 Dec 2026) the form\n"
    "//   for a locus read \"Alleles in the ...\".  It asks \"Alleles seen:\"; the form of typed persons asks \"Third\n"
    "//   person?\" (it said \"Third person typed?\"); and the forms of who contributed, under Hp and under Hd, ask\n"
    "//   \"Victim?\", \"Suspect?\", \"Third person?\" and \"Unknowns:\" (they said \"Victim contributes?\" and so on).  Each\n"
    "//   is 98 pixels or less.  Each form's title and help line, which say the rest, are as they were.  Only words on\n"
    "//   the screen changed.\n"
)
BURR_NOTE = (
    "// beta ver03 (21 Dec 2026): Round 100: THE LABELS OF TWO FORMS, WHOLE.  A form shows about 100 pixels of a\n"
    "//   label and cuts the rest to \"...\" (the usability check on the Virtual Calculator, 20-21 Dec 2026).  The seed\n"
    "//   form's label, \"Seed (0 = fresh random numbers)\", is \"Seed:\", and its help line, 318 pixels and at the\n"
    "//   screen's edge, reads \"0 = fresh numbers; 1 to 9,999 repeats a run\".  The label of How rare is this?,\n"
    "//   \"Observation x (\" + the data's unit + \")\", is \"Observation x:\": the unit was cut off for every data set\n"
    "//   (\"x (M DKK over 1M):\" alone is 122 pixels), and the plots (\"x: weeks\") and the data page name it.  Only\n"
    "//   these two forms and the version on the opening page changed.\n"
)

# name: (old file, new file, [(old, new, count)], [(new text, font, room)], [code lines allowed to change])
PROGRAMS = {
    'EpiStats': ('programs/EpiStats_beta_ver02.txt', 'programs/EpiStats_beta_ver03.txt', [
        ('// EPISTATS - beta ver02\n', '// EPISTATS - beta ver03\n', 1),
        ('CHOOSE(choice, "EpiStats beta ver02 ═════",', 'CHOOSE(choice, "EpiStats beta ver03 ═════",', 1),
        ('{"EpiStats beta ver02",', '{"EpiStats beta ver03",', 1),
        ('{"Exposed+/Case:", "Exposed+/No Case:", "Exposed-/Case:", "Exposed-/No Case:"},',
         '{"Exp+/Case:", "Exp+/No Case:", "Exp-/Case:", "Exp-/No Case:"},', 1),
        ('{"Cases (exposed):", "Cases (unexposed):", "Person-Time (exp):", "Person-Time (unexp):"},',
         '{"Cases (exp):", "Cases (unexp):", "Time (exp):", "Time (unexp):"},', 1),
        ('{"Mean Difference (δ):", "Std Dev (σ):", "Alpha (α):", "Power (1-β):"},',
         '{"Mean Diff (δ):", "Std Dev (σ):", "Alpha (α):", "Power (1-β):"},', 1),
        ('{"Expected p:", "Margin of Error (E):", "Alpha (α):"},', '{"Expected p:", "Margin (E):", "Alpha (α):"},', 1),
        ('{"Std Dev (σ):", "Margin of Error (E):", "Alpha (α):"},', '{"Std Dev (σ):", "Margin (E):", "Alpha (α):"},', 1),
        ('// beta ver02 (13 Dec 2026): Round 81:', EPI_NOTE + '// beta ver02 (13 Dec 2026): Round 81:', 1),
    ], [(t, 3, ROOM_LABEL) for t in ('Exp+/Case:', 'Exp+/No Case:', 'Exp-/Case:', 'Exp-/No Case:', 'Cases (exp):',
                                      'Cases (unexp):', 'Time (exp):', 'Time (unexp):', 'Mean Diff (δ):', 'Margin (E):')], []),
    'DNAMixLR': ('programs/DNAMixLR_beta_ver03.txt', 'programs/DNAMixLR_beta_ver04.txt', [
        ('// DNAMIXLR - beta ver03\n', '// DNAMIXLR - beta ver04\n', 1),
        ('{"Victim typed?", "Suspect typed?", "Third person typed?"},', '{"Victim typed?", "Suspect typed?", "Third person?"},', 1),
        ('{"Victim contributes?", "Suspect contributes?", "Third contributes?", "Unknown contributors:"},',
         '{"Victim?", "Suspect?", "Third person?", "Unknowns:"},', 2),
        ('{"Alleles in the mixture:"},', '{"Alleles seen:"},', 1),
        ('// beta ver03 (13 Dec 2026): Round 81:', DNA_NOTE + '// beta ver03 (13 Dec 2026): Round 81:', 1),
    ], [(t, 3, ROOM_LABEL) for t in ('Third person?', 'Victim?', 'Suspect?', 'Unknowns:', 'Alleles seen:')], []),
    'BurrLab': ('programs/BurrLab_beta_ver02.txt', 'programs/BurrLab_beta_ver03.txt', [
        ("// BurrLab - beta ver02  (30 Nov 2026) -- the returned line in the Program Catalog's box.\n",
         "// BurrLab - beta ver03  (21 Dec 2026) -- the labels of two forms, whole.\n", 1),
        ('bu_Frame("BurrLab beta ver02: the long right tail");', 'bu_Frame("BurrLab beta ver03: the long right tail");', 1),
        ('{"Seed (0 = fresh random numbers)"}, {"0 to 9,999; a whole number repeats the same run"});',
         '{"Seed:"}, {"0 = fresh numbers; 1 to 9,999 repeats a run"});', 1),
        ('{"Observation x (" + buUnit + ")"}', '{"Observation x:"}', 1),
        ('// beta ver02 (30 Nov 2026): Round 39:', BURR_NOTE + '// beta ver02 (30 Nov 2026): Round 39:', 1),
    ], [('Seed:', 3, ROOM_LABEL), ('Observation x:', 3, ROOM_LABEL),
        ('0 = fresh numbers; 1 to 9,999 repeats a run', 3, ROOM_HELP)],
        ['{"Observation x:"}']),
}


def make(name, src):
    old, new, table = PROGRAMS[name][:3]
    crlf = '\r\n' in src
    s = src.replace('\r\n', '\n')
    for a, b, n in table:
        k = s.count(a)
        if k != n:
            sys.exit('STOP: %r stands %d times in %s, not %d' % (a[:60], k, old, n))
        s = s.replace(a, b)
    return s.replace('\n', '\r\n') if crlf else s


def note_of(name):
    return PROGRAMS[name][2][-1][1].rsplit('// beta ver0', 1)[0]


def main():
    bad = 0
    for name, (old, new, table, fit, code) in PROGRAMS.items():
        out = make(name, old_source(old))
        path = os.path.join(ROOT, new)
        if '--check' in sys.argv:
            same = os.path.exists(path) and \
                io.open(path, encoding='utf-8', newline='').read().replace('\r\n', '\n') == out.replace('\r\n', '\n')
            print('the build gives %s byte for byte, line endings aside: %s' % (new, same))
            bad += 0 if same else 1
            continue
        io.open(path, 'w', encoding='utf-8', newline='').write(out)
        print('wrote %s, %d characters (%s: %d)' % (new, len(out), old, len(old_source(old))))
    sys.exit(1 if bad else 0)


if __name__ == '__main__':
    main()
