import t, time
V = t.V
print('run', V.run_program('FinanceLab_beta_ver03')); V.settle()
t.shot('h01_welcome')
V.act(V.key, 'Enter'); V.pick(3); V.settle(); t.shot('h02_cflo')
V.act(V.soft, 6, wait=60); V.settle(timeout=60); t.shot('h03_flows')
V.act(V.soft, 1); t.shot('h04_flows_nopv')
V.act(V.soft, 6); V.settle(); V.act(V.key, 'Esc'); V.settle(); V.pick(6); V.settle(); t.shot('h05_returned')
