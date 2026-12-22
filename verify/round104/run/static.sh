#!/bin/bash
# static checks of stage $1 beside the rest of the fleet
S=/home/user/loop/stage/$1; R=/home/claude/hp-prime-statistics; cd $R
others=$(ls math-theory-claude/*Lab_Claude.txt programs/*.txt cipherlab/*_Claude.txt | grep -vE 'Goldbach|PerfectN|PrimeRace|PrimeSp|TwinPr')
python3 tools/fleet_names_v2.py $S/*.txt $others | grep -iE "COLLI|built-in" | head -20
for f in $S/*.txt; do b=$(basename $f _Claude.txt)
python3 tools/case_scan_v3.py --strict $f | grep CASE; python3 -W ignore tools/lint_ppl.py $f | grep PROBLEM | grep -vE "not a GROB|max 6|EXPORT|INPUT wants|bare"
python3 tools/ppl_check_v5.py /home/user/loop/wl.json,tools/HP_Prime_Builtin_Names.txt $f | grep -E "E(2|4|5|6|7|8|9|10|11|12) "; done
python3 tools/screen_text_v1.py $S/*.txt | grep -v "against the rules"
