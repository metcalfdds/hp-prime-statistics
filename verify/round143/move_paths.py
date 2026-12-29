#!/usr/bin/env python3
"""move_paths.py -- round 143 (28 Dec 2026): after the seven programs moved from candidates/ to programs/, the scripts
and the notes for programmers that named the old places, changed by exact replacement (each old text must stand
exactly as often as this script says, or nothing is written).

The move itself was done with git (git mv), byte for byte:
    candidates/<Name>_beta_verNN.txt          ->  programs/<Name>_beta_verNN.txt
    candidates/<Name>_beta_verNN_checked.zip  ->  verify/round143/checked/<Name>_beta_verNN_checked.zip
for BetaDistLab_beta_ver02, BloodLab_beta_ver03, DamagesLab_beta_ver03, DisparityLab_beta_ver03,
EyewitnessLab_beta_ver03, JuryLab_beta_ver04 and MatchLab_beta_ver03.

What had to change:
  - Two verify scripts read the checked zip beside the program: verify_BetaDistLab_beta_ver02.py (check Z) and
    verify_BloodLab_beta_ver03.py (check Z1).  Each now looks in the old place and in verify/round143/checked/.
    The other five verify scripts and the seven saved tests already look in both folders.
  - BetaDistLab's build script, verify/betadistlab_ver02/make_betadistlab_ver02.py, read the program in candidates/
    only, so check W1 of its verify script stopped after the move (found by running the script).  It now reads the
    program in programs/ when candidates/ does not hold it, as the build scripts of the other six already did.
  - The seven pages of docs/programmer-notes/ named the file in candidates/ and called the program a candidate.
    Five of them also said that the newest version "has run on a PC only", which was no longer true: on 28 December
    2026 another Claude session ran each newest version on the Virtual Calculator on Roger's PC, and the record is in
    each program's calculator_check.md (pull request #184).  The pages now say that.
The records of earlier days (change notes, the READMEs and calculator checks of each version's folder) keep the paths
of the day they were written.

    python3 verify/round143/move_paths.py [--dry]      (--dry: look for every old text, write nothing)
A change that is already in its file (the new text stands and the old one is gone) is counted as done, so the script
can be run again after a change has been added to its list.
"""
import io, os, sys
ROOT = os.path.normpath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
os.chdir(ROOT)
DRY = '--dry' in sys.argv
SAID = '(round 143; Roger: "Put them all in please")'
N = 'docs/programmer-notes/'
EDITS = [
    # ---- the two verify scripts that read the checked zip beside the program ----
    ('verify/verify_BetaDistLab_beta_ver02.py',
     "    zp = os.path.join('candidates', NAME + '_checked.zip'); ok_z = os.path.exists(zp)\n",
     "    zp = next((p for p in (os.path.join('candidates', NAME + '_checked.zip'), os.path.join('verify', 'round143', 'checked', NAME + '_checked.zip')) if os.path.exists(p)), ''); ok_z = bool(zp)\n", 1),
    ('verify/verify_BloodLab_beta_ver03.py',
     "zdata = zipfile.ZipFile(PROG.replace('.txt', '_checked.zip')).read(NAME + '.hpprgm');",
     "zdata = zipfile.ZipFile(next(p for p in (PROG.replace('.txt', '_checked.zip'), os.path.join('verify', 'round143', 'checked', NAME + '_checked.zip')) if os.path.exists(p))).read(NAME + '.hpprgm');", 1),

    ('verify/betadistlab_ver02/make_betadistlab_ver02.py',
     "OUT = os.path.join(REPO, 'candidates', 'BetaDistLab_beta_ver02.txt')\n",
     "OUT = os.path.join(REPO, 'candidates', 'BetaDistLab_beta_ver02.txt')\n"
     "if not os.path.exists(OUT) and os.path.exists(os.path.join(REPO, 'programs', 'BetaDistLab_beta_ver02.txt')): OUT = os.path.join(REPO, 'programs', 'BetaDistLab_beta_ver02.txt')   # round 143\n", 1),
    ('verify/betadistlab_ver02/make_betadistlab_ver02.py',
     "print('candidates/BetaDistLab_beta_ver02.txt', 'is what this script makes' if same else 'DIFFERS from what this script makes')",
     "print(os.path.relpath(OUT, REPO).replace(os.sep, '/'), 'is what this script makes' if same else 'DIFFERS from what this script makes')", 1),

    # ---- the notes for programmers: where the file is ----
    (N + 'BetaDistLab.md', '`candidates/BetaDistLab_beta_ver02.txt`. PPL only.', '`programs/BetaDistLab_beta_ver02.txt`. PPL only.', 1),
    (N + 'BloodLab.md', '`candidates/BloodLab_beta_ver03.txt`. PPL only.', '`programs/BloodLab_beta_ver03.txt`. PPL only.', 1),
    (N + 'DamagesLab.md', '`candidates/DamagesLab_beta_ver03.txt`. PPL only.', '`programs/DamagesLab_beta_ver03.txt`. PPL only.', 1),
    (N + 'DisparityLab.md', '`candidates/DisparityLab_beta_ver03.txt`. PPL only.', '`programs/DisparityLab_beta_ver03.txt`. PPL only.', 1),
    (N + 'EyewitnessLab.md', '`candidates/EyewitnessLab_beta_ver03.txt`. PPL only.', '`programs/EyewitnessLab_beta_ver03.txt`. PPL only.', 1),
    (N + 'JuryLab.md', '`candidates/JuryLab_beta_ver04.txt`. PPL only.', '`programs/JuryLab_beta_ver04.txt`. PPL only.', 1),
    (N + 'MatchLab.md', '`candidates/MatchLab_beta_ver03.txt`. PPL only.', '`programs/MatchLab_beta_ver03.txt`. PPL only.', 1),

    # ---- BetaDistLab and BloodLab: no longer candidates ----
    (N + 'BetaDistLab.md',
     'It is a candidate for Volume IV: written and checked on 24 December 2026 (round 140), given ChatGPT\'s wording on 25 December (beta ver02, '
     'the same math), and waiting in `candidates/` until Roger has run it on a calculator. So the last parts of this page, its history and its '
     'tests, are written by hand.',
     'It is a program of Volume IV: written and checked on 24 December 2026 (round 140), given ChatGPT\'s wording on 25 December (beta ver02, '
     'the same math), and taken into `programs/` on 28 December 2026 ' + SAID + ', before a real calculator had run it. The last parts of this '
     'page, its history and its tests, were written by hand while it was a candidate.', 1),
    (N + 'BloodLab.md',
     'It is a candidate for Volume III, written on 24 December 2026, and it waits in `candidates/`.',
     'It is a program of Volume III, written on 24 December 2026 and taken into `programs/` on 28 December 2026 ' + SAID + '.', 1),
    (N + 'BloodLab.md',
     'The last parts, its history and its tests, are written by hand until it is in `programs/`.',
     'The last parts, its history and its tests, were written by hand while it was a candidate.', 1),
    (N + 'BloodLab.md',
     'The checked file from the Virtual Calculator is `candidates/BloodLab_beta_ver03_checked.zip`.',
     'The checked file from the Virtual Calculator is `verify/round143/checked/BloodLab_beta_ver03_checked.zip`.', 1),

    # ---- the five court programs: no longer candidates, and where the newest version has run ----
    (N + 'DamagesLab.md',
     'It is a candidate for Volume III, written on 25 December 2026; beta ver02 has the wording of ChatGPT\'s copyedit, and beta ver03 the '
     'corrections from its check of the sources. Beta ver02 has run on a PC and on the Virtual Calculator. Beta ver03 has run on a PC only.',
     'It is a program of Volume III, written on 25 December 2026 and taken into `programs/` on 28 December 2026 ' + SAID + '; beta ver02 has '
     'the wording of ChatGPT\'s copyedit, and beta ver03 the corrections from its check of the sources. Beta ver02 has run on a PC and on the '
     'Virtual Calculator. Beta ver03 has run on a PC and, on 28 December 2026, on the Virtual Calculator on Roger\'s PC, 16 of 16 steps as '
     'listed (`verify/damageslab_ver03/calculator_check.md`). No version has run on a real Prime.', 1),
    (N + 'DamagesLab.md',
     '- Beta ver03 has not been Checked or run on the Virtual Calculator, and no version has run on a real Prime.',
     '- No version has run on a real Prime. Beta ver03 was Checked and run on the Virtual Calculator on 28 December 2026.', 1),
    (N + 'DisparityLab.md', 'It is a candidate for Volume III, written on 25 December 2026 from one line of a plan by Gemini.',
     'It is a program of Volume III, written on 25 December 2026 from one line of a plan by Gemini, and taken into `programs/` on 28 December '
     '2026 ' + SAID + '.', 1),
    (N + 'DisparityLab.md', 'Beta ver02 has run on a PC and on the Virtual Calculator, beta ver03 on a PC only, and none on a real Prime.',
     'Beta ver02 and beta ver03 have run on a PC and on the Virtual Calculator (beta ver03 on 28 December 2026 on Roger\'s PC, 10 of 10 steps '
     'as listed, `verify/disparitylab_ver03/calculator_check.md`), and none on a real Prime.', 1),
    (N + 'EyewitnessLab.md', 'It is a candidate for Volume III, written on 25 December 2026.',
     'It is a program of Volume III, written on 25 December 2026 and taken into `programs/` on 28 December 2026 ' + SAID + '.', 1),
    (N + 'EyewitnessLab.md', 'Beta ver02 has run on the Virtual Calculator. Beta ver03 has run on a PC only. Neither has run on a real Prime.',
     'Beta ver02 has run on the Virtual Calculator, and so has beta ver03, on 28 December 2026 on Roger\'s PC, 9 of 9 steps as listed '
     '(`verify/eyewitnesslab_ver03/calculator_check.md`). Neither has run on a real Prime.', 1),
    (N + 'JuryLab.md', 'It is a candidate for Volume III, written on 25 December 2026.',
     'It is a program of Volume III, written on 25 December 2026 and taken into `programs/` on 28 December 2026 ' + SAID + '.', 1),
    (N + 'JuryLab.md', 'Beta ver03 has run on the Virtual Calculator. Beta ver04 has run on a PC only, and none has run on a real Prime.',
     'Beta ver03 has run on the Virtual Calculator, and so has beta ver04, on 28 December 2026 on Roger\'s PC, 9 of 9 steps as listed '
     '(`verify/jurylab_ver04/calculator_check.md`). None has run on a real Prime.', 1),
    (N + 'JuryLab.md', '- Beta ver04 has not been through the gate, the monkey test or the Virtual Calculator. Beta ver03 has.',
     '- Beta ver04 went through the gate, the monkey test and the Virtual Calculator on 28 December 2026, as beta ver03 had before it.', 1),
    (N + 'MatchLab.md', 'It is a candidate for Volume III, written on 25 December 2026 from a design by Gemini.',
     'It is a program of Volume III, written on 25 December 2026 from a design by Gemini, and taken into `programs/` on 28 December 2026 ' +
     SAID + '.', 1),
    (N + 'MatchLab.md', 'Beta ver03 has the same code with new words in Help, and has run on a PC only. No version has run on a real Prime.',
     'Beta ver03 has the same code with new words in Help, and has run on a PC and, on 28 December 2026, on the Virtual Calculator on Roger\'s '
     'PC, 6 of 6 steps as listed (`verify/matchlab_ver03/calculator_check.md`). No version has run on a real Prime.', 1),

    # ---- the index of the notes ----
    (N + 'README.md', '**A candidate for Volume IV** (`candidates/`)\n', '**A program of Volume IV that was a candidate until round 143** (`programs/`)\n', 1),
    (N + 'README.md', '**A candidate for Volume III** (`candidates/`), here because it is new and its design belongs to the same story\n',
     '**A program of Volume III that was a candidate until round 143** (`programs/`), here because it is new and its design belongs to the '
     'same story\n', 1),
    (N + 'README.md', 'The history and the tests of these two are written by hand on their pages until they are in `programs/`.',
     'The history and the tests of these two were written by hand on their pages while they were candidates.', 1),
]
done = {}
already = 0
for path, old, new, n in EDITS:
    if path not in done:
        done[path] = io.open(path, encoding='utf-8', newline='').read()
    crlf = '\r\n' in done[path]
    s = done[path].replace('\r\n', '\n')
    c = s.count(old) - (s.count(new) if old in new else 0)      # an old text that is part of its new text is not counted there
    if c == 0 and s.count(new) == n:
        already += 1
        continue
    if c != n:
        sys.exit('move_paths: %s: the old text stands %d times, not %d: %r' % (path, c, n, old[:90]))
    s = s.replace(old, new)
    done[path] = s.replace('\n', '\r\n') if crlf else s
if DRY:
    sys.exit('move_paths --dry: every old text was found, or its new text stands (%d changes in %d files, %d of them already made); nothing written' % (len(EDITS), len(done), already))
for path, s in done.items():          # nothing is written unless every text was found
    io.open(path, 'w', encoding='utf-8', newline='').write(s)
print('move_paths: %d changes in %d files, %d of them made now and %d already there' % (len(EDITS), len(done), len(EDITS) - already, already))
