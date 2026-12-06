import t, time
V = t.V
print('run', V.run_program('FinanceLab_beta_ver03')); V.settle()
t.shot('k01_welcome')
V.act(V.key, 'Enter'); V.pick(4); V.settle(); t.shot('k02_amrt_none')
V.act(V.key, 'Enter'); V.pick(2); V.settle(); V.pick(1); V.settle(timeout=60); t.shot('k03_amrt_19b')
V.act(V.soft, 2); V.act(V.soft, 2); t.shot('k04_amrt_bar3')
V.act(V.key, 'Esc'); V.settle(); V.pick(3); V.settle(); t.shot('k05_cflo')
V.act(V.soft, 4, wait=90); V.settle(timeout=90); t.shot('k06_irr')
V.act(V.key, 'Esc'); V.settle(); V.pick(6); V.settle(); t.shot('k07_returned')
