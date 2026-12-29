#!/usr/bin/env python3
"""update_tests.py: the saved tests after round 146.  Six changes, each an exact replacement:
  1. the file name of Norm3 in its two tests (built.json has the old and the new);
  2. the four changed lines of the nine on the first page of Help, in test_Norm3.py;
  3. test_FirstRun.py reads words.json of this round over the words of round 142.
No check of a number is touched, and no check is taken out.  A second run changes nothing."""
import json, os
HERE = os.path.dirname(os.path.abspath(__file__)); REPO = os.path.normpath(os.path.join(HERE, '..', '..'))
b = json.load(open(os.path.join(HERE, 'built.json'), encoding='utf-8'))['Norm3']
E = [('verify/standard/tests/test_Norm3.py', b['old'], b['file']), ('verify/round105/test/test_Norm3.py', b['old'], b['file']),
     ('verify/standard/tests/test_Norm3.py', "H9 = ['Red shows the share of scores above x₀.'", "H9 = ['Light red shows the proportion of scores above x₀.'"),
     ('verify/standard/tests/test_Norm3.py', "'Blue shows the share at or below x₀.'", "'Blue shows the proportion at or below x₀.'"),
     ('verify/standard/tests/test_Norm3.py', "'Change x₀ and the two shares change, too.'", "'Change x₀ and the two proportions change, too.'"),
     ('verify/standard/tests/test_Norm3.py', "The S-curve shows the share ≤ x.'", "The S-curve shows the proportion ≤ x.'"),
     ('verify/standard/tests/test_FirstRun.py',
      "    if 'words' in d142: W135[n142]['words'] = d142['words']          # that page now says the short forms in ChatGPT's sentences\n",
      "    if 'words' in d142: W135[n142]['words'] = d142['words']          # that page now says the short forms in ChatGPT's sentences\n"
      "for n146, d146 in json.load(open(R + 'verify/round146/words.json', encoding='utf-8'))['programs'].items(): W[n146]['help'], W135[n146]['words'] = d146['help'], d146['words']     # round 146: \"Light red\" and \"proportion\" on the first page of Norm3's Help\n")]
done = 0
for f, old, new in E:
    p = os.path.join(REPO, f); s = open(p, encoding='utf-8', newline='').read(); nl = '\r\n' if '\r\n' in s else '\n'
    old, new = old.replace('\n', nl), new.replace('\n', nl)
    if new in s: continue
    assert s.count(old) == 1, (f, old[:60], s.count(old))
    open(p, 'w', encoding='utf-8', newline='').write(s.replace(old, new)); done += 1; print('%s: %s' % (f, new.strip().split(nl)[-1][:110]))
print('%d places changed' % done)
