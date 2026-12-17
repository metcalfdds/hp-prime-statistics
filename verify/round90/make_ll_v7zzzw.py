#!/usr/bin/env python3
"""make_ll_v7zzzw.py -- builds Lessons Learned v7zzzw from v7zzzv (git 97a2683) by exact replacements, each of which
must match exactly once.  Round 90, 16 Dec 2026.

v7zzzw adds: a paragraph at the top for an AI assistant that reads this document for the first time; the What-changed
block of v7zzzw; section 17 (section17.md beside this script), the steps by which we test a program, written for any AI
assistant; and rules 171 and 172 in section 14.  The count of checks in the What-changed block is read from
check_steps_output.txt, which check_steps.py writes.
"""
import os
import re
import subprocess

HERE = os.path.dirname(os.path.abspath(__file__))
REPO = os.path.abspath(os.path.join(HERE, '..', '..'))
OUT = os.path.join(REPO, 'docs', 'lessons-learned_v7zzzw.md')
s = subprocess.run(['git', '-C', REPO, 'show', '97a2683:docs/lessons-learned_v7zzzv.md'],
                   capture_output=True, text=True, check=True).stdout
sec17 = open(os.path.join(HERE, 'section17.md'), encoding='utf-8').read().rstrip('\n') + '\n'
out = open(os.path.join(HERE, 'check_steps_output.txt'), encoding='utf-8').read()
m = re.search(r'^(\d+) checks, (\d+) failures$', out, re.M)
assert m and m.group(2) == '0', 'check_steps_output.txt must end with 0 failures'
n_checks = int(m.group(1))
_rules = open(os.path.join(REPO, 'docs', 'ppl-rules-for-any-assistant.md'), encoding='utf-8').read()
rules_words = len(re.sub(r'```.*?```', ' ', _rules, flags=re.S).split())   # the rules, without the example's code
rules_round = int(round(rules_words, -2))


def rep(old, new):
    global s
    n = s.count(old)
    assert n == 1, (n, old[:90])
    s = s.replace(old, new)


# the version line: v7zzzw in front of the chain, and one more closing parenthesis at its end
lines = s.split('\n')
assert lines[1].startswith('*Roger Metcalf & Claude · v7zzzv · 15 December 2026, round 88:') and lines[1].endswith('))*')
lines[1] = ('*Roger Metcalf & Claude · v7zzzw · 16 December 2026, round 90: steps for any AI assistant to test a program, '
            'and the short rules for other AIs brought up to date (' + lines[1][len('*Roger Metcalf & Claude · '):-1] + ')*')
s = '\n'.join(lines)

# a paragraph for an AI that reads this for the first time, and the What-changed block of v7zzzw
block = (
    "**For an AI assistant that reads this document for the first time.** The rules begin at section 1, below this "
    "record of what changed in each version, which is more than half of the document. Section 14 lists the working rules "
    "one by one, and section 17 gives the steps by which we test a program, with the command for each step. For a model "
    "that cannot hold all of this, give it `docs/ppl-rules-for-any-assistant.md` instead (version 5, about %s words of "
    "rules and an example program), which holds the same rules for writing PPL without the history, and section 17 of this document by itself.\n\n"
    "**What changed in v7zzzw** (16 Dec 2026; round 90, `verify/round90/README.md`). No program changed. Roger asked for "
    "our test programs to be described for the book's programming volume and for the website, and for instructions in "
    "these notes that he can give to another AI (16 Dec 2026, 20:49: \"information about the test programs need to go "
    "in the programming volume and on the website\"; 20:54: \"And instructions in our Lessons Learned to deliver to "
    "another AI\"). He then asked whether these notes would let another AI write programs that work right away (20:56), "
    "and the honest answer was \"not yet\": this document is 116,285 words (in v7zzzv), more than half of them the "
    "record of changes, which comes before the rules; the short version for other AIs was a month old and still advised "
    "writing a program as an app; and neither had been tried with another AI.\n\n"
    "- **Section 17: testing a program with our tools, step by step, for any AI assistant** (§17; §14 rule 171). The "
    "setup, the ten steps in the order we take them with the command for each, what a pass looks like, what each step "
    "cannot show, and a checklist. Every command in it was run as it is printed (`verify/round90/check_steps.py`: "
    "%d checks, 0 failures).\n"
    "- **`docs/ppl-rules-for-any-assistant.md` is version 5** (§14 rule 172), about 6,200 words of rules and an example "
    "program of about 150 lines. It adds the findings of v7zy to v7zzzw "
    "about writing PPL: the first line and the four Home settings, the syntax that Check refuses (`MOD(a, b)`, "
    "`STEP -1`, a parameter named after a command, a file-level variable spelled like a routine), lists, how many of the "
    "12 digits a screen may show, how a message box and `TEXTOUT_P` cut text, pictures inside a program, long jobs, and "
    "how to run a program from the Program Catalog. It corrects version 4's advice to write a program as an app (§14 rule "
    "167), brings its section 12 up to our testing steps, and makes its example program version 3, which keeps every "
    "rule of the file and passes the gate, the case scan, the harness in eight states and 1,000 runs of the monkey test.\n"
    "- **The smallest verify script, as an example** (`verify/round90/example/`): MeanDemo, a program of one routine, and "
    "`verify_MeanDemo.py`, which checks that routine against Python's own mean through the harness.\n"
    "- **The paragraph above**, for an AI that opens this document at its first line.\n"
    "- **Still to do: the real test.** Give the short version to another AI, ask it for a small program, and run what "
    "comes back through the gate, the harness and the Virtual Calculator. Until that has been done, this document and "
    "the short version have not been tried with any assistant but Claude.\n\n"
) % ('{:,}'.format(rules_round), n_checks)
rep("\n**What changed in v7zzzv** (15 Dec 2026; round 88,", "\n" + block + "**What changed in v7zzzv** (15 Dec 2026; round 88,")

# rules 171 and 172, after rule 170
i = s.index('\n170. **A program reads D1 only where the student asks, and copies it**')
j = s.index('\n', i + 1)
rule171 = (
    "\n171. **Instructions written for another AI are checked by running every command as it is printed** (v7zzzw; "
    "round 90, `verify/round90/check_steps.py`). Run them on a fresh copy, the way a newcomer would, from the setup to "
    "the last step, and keep the output beside the script: a flag that a tool has lost, a file that has moved or a step "
    "that only works on our own computer shows itself there, and nowhere else.\n"
    "172. **An example program that a rules file offers for imitation keeps every rule of that file** (v7zzzw). An AI "
    "imitates the example before it has weighed the rules, and version 4's example lacked the first line, the Home "
    "settings and the commas in big numbers that the file itself asked for. The example is checked as a program is "
    "(§17), read out of the file itself, so that the text a reader copies is the text that was checked.")
s = s[:j] + rule171 + s[j:]

# section 17, after section 16 and before the closing line
foot = "\n---\n\n*Free for educational and personal use. © 2026 Roger Metcalf. Written with AI assistance (Anthropic Claude).*"
assert s.rstrip('\n').endswith(foot.strip('\n')), s[-300:]
k = s.rindex('\n---\n')
s = s[:k] + '\n\n' + sec17 + s[k:]

open(OUT, 'w', encoding='utf-8').write(s)
print('wrote', OUT, len(s.split()), 'words;', n_checks, 'checks;', rules_words, 'words in the short rules file')
