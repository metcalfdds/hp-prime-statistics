import os, sys, time
sys.path.insert(0, '/home/claude/hp-prime-statistics/tools/vc_cloud_v2')
import vcdrive as V
OUT = '/tmp/claude-0/-home-claude/6157958e-03ce-51f4-bf77-e038db8d37e9/scratchpad/r70/'
def shot(name):
    p = V.cap(OUT + name + '.png'); t = V.norm(V.ocr(p, None, 6)); print(name, t[:200], flush=True); return t
