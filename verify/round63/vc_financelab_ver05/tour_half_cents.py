import t, time
V = t.V
print('run', V.run_program('FinanceLab_beta_ver05')); V.settle()
V.act(V.key, 'Enter'); V.settle(); V.pick(6); V.settle(); t.shot('s01_deprc')
for k, v in [(1, '999951950'), (2, '0'), (3, '19'), (4, '3'), (5, '2')]:
    V.act(V.soft, k); V.settle(); t.digits(v); V.act(V.key, 'Enter'); V.settle()
t.shot('s02_codex_half')
for k, v in [(1, '8975.41'), (2, '5557.81'), (4, '150'), (5, '1')]:
    V.act(V.soft, k); V.settle(); t.digits(v); V.act(V.key, 'Enter'); V.settle()
t.shot('s03_year1_half')
V.act(V.key, 'Esc'); V.settle(); V.pick(8); V.settle(); t.shot('s04_returned')
