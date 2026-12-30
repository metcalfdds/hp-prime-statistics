"""words_j.py: the last reading of every line that names a button. A button is tapped (a key is pressed), and a button or a row whose name is
not a plain word (K+, n =, SETT) is called what it is."""
W = {}


def add(name, *L): W.setdefault(name, []).extend(L)


add('OCLab', ('"probability drastically: press Plans, and add n = 200 with"', '"probability drastically: tap Plans, and add n = 200 with"'))
add('SampleLab', ('"settings, and press Draw several times."', '"settings, and tap Draw several times."'))
add('MetaLab', ('Tap Fixed or Random, or press Model, to"', 'Tap Fixed or Random, or tap Model, to"'))
add('DrugSampLab', ('"Press N "', '"Tap the button N "'))
add('PowerViz', (' TEXTOUT_P("Tap n = to type n.  Tap μ, p, d or h to type the effect.",G1,12,124,1,cblk);',
                 ' TEXTOUT_P("Tap the number after n = to type another n.",G1,12,124,1,cblk); TEXTOUT_P("Tap the number after μ, p, d or h to type another effect.",G1,12,137,1,cblk);'))
add('NetworkLab', ('"Look at the example network, then tap E and I to"', '"Look at the example network.  Tap the circles"'), ('"change the tie between them."', '"E and I to change the tie between them."'))
add('StudRange', ('"Tap the q crit box, or press 0: q obs = q crit."', '"The 0 key, or a tap on q crit, sets q obs = q crit."', 2))
add('SurvLab', ('"Tap a % below for another median or quantile.  Tap CI for its kind."', '"Tap a percent below for its quantile.  Tap CI to change the interval."'))
add('FinanceLab', ('"tap SETT or MAT to change one of them."', '"tap the row SETT or the row MAT to change it."'), ('"settlement: tap SETT or MAT to change one."', '"settlement: tap the row SETT or MAT to change it."'))
add('RiemannLab_Claude', ('"What to do: tap K+ and watch orange bend toward the blue"', '"What to do: tap the button K+ and watch orange bend toward"'), ('"steps. The zeros hold the places of the primes."', '"the blue steps. The zeros hold the places of the primes."'),
    ('"Tap K+ to bring in the zeros of zeta (orange)."', '"Tap the button K+ to bring in the zeros of zeta (orange)."'), ('"Counting Primes: with x = 100, tap K+ and"', '"Counting Primes: with x = 100, tap the button K+"'),
    ('"watch the orange curve climb the steps."', '"and watch the orange curve climb the steps."'))
add('CipherLab3_Claude', ('"Work Against Key Size: press More twice. Whose"', '"Work Against Key Size: tap More twice. Whose"'))
add('CipherLab5_Claude', ('"On Seal, press Tamper, then Check: which"', '"On Seal, tap Tamper, then Check: which"'))
