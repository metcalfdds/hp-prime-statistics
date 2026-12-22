"""fix_AnovaLab.py: builds AnovaLab beta ver05 from beta ver04 (round 124)"""
from pk import *
S = Prg('AnovaLab', 4); r = S.r
S.head('''// beta ver05 (22 Dec 2026): Round 124: THE SOURCE OF THE INSECT SPRAYS is Biometrika volume 32, page 243.  The program
//   said volume 29, as R's own help page does (found by ChatGPT).  No number changed.
''')
r('Beall (1942) Biometrika 29:243 (R datasets)', 'Beall (1942) Biometrika 32:243 (R datasets)')
r('"Beall 1942 Biometrika 29:243 (R InsectSprays)"', '"Beall 1942 Biometrika 32:243 (R InsectSprays)"')
r('av_Band("AnovaLab - beta ver04")', 'av_Band("AnovaLab - beta ver05")')
S.save()
