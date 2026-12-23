"""fix_Keno.py: Keno, the small faults (round 127)"""
from pk import *
S = Prg('Keno', 4, 'extras/games'); r = S.r
S.head('''// beta ver05 (22 Dec 2026): Round 127, from the Virtual Calculator check: the numbers under the ends of the chart are nets that
//   a player can have ("-51" stood there for 50 games).
''')
r('mdS := keSg(mdVlo, 0);', 'mdS := keSg(CEILING(mdVlo), 0);')
r('mdS := keSg(mdVhi, 0) + " chips";', 'mdS := keSg(FLOOR(mdVhi), 0) + " chips";')
r('mdS := keSg(mdVhi, 0) + ", and "', 'mdS := keSg(FLOOR(mdVhi), 0) + ", and "')
S.save()
