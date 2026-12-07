import t, time
V = t.V


def tap(x, y):
    V.click(V.SX + x, V.SY + y); time.sleep(0.6); V.settle()


print('run', V.run_program('FinanceLab_beta_ver07')); V.settle()
t.shot('x01_welcome')
V.act(V.key, 'Enter'); V.settle(); V.pick(7); V.settle(); V.pick(1); V.settle(); t.shot('x02_fcst')
# LOG, x from y = 999,999,999: refused, above 5E477
V.act(V.soft, 5); V.settle(); V.pick(2); V.settle(); t.shot('x03_log')
V.act(V.soft, 4); V.settle(); t.digits('999999999'); V.act(V.key, 'Enter'); V.settle(); t.shot('x04_big')
V.act(V.soft, 6); V.settle(); t.shot('x05_big_plot')
V.act(V.soft, 6); V.settle()
# y = -999,999,999, typed with the minus key: refused, below 2E-478
V.act(V.soft, 4); V.settle(); V.act(V.key, 'Minus'); time.sleep(0.45); t.digits('999999999'); t.shot('x06_typing')
V.act(V.key, 'Enter'); V.settle(); t.shot('x07_small')
V.act(V.soft, 6); V.settle(); t.shot('x08_small_plot')
V.act(V.soft, 6); V.settle()
# break-even: the chart of the 10bII+'s item, then FIXED below 0
V.act(V.key, 'Esc'); V.settle(); V.pick(7); V.settle(); V.pick(3); V.settle(); t.shot('x09_brev')
V.act(V.soft, 6); V.settle(); t.shot('x10_chart')
V.act(V.soft, 6); V.settle()
V.act(V.soft, 4); V.settle(); t.shot('x11_fixed')
tap(100, 37); t.digits('100'); V.act(V.key, 'Enter'); V.settle()
tap(100, 60); t.digits('1'); V.act(V.key, 'Enter'); V.settle()
tap(100, 83); t.digits('0.9999'); V.act(V.key, 'Enter'); V.settle(); t.shot('x12_fixed_neg')
V.act(V.soft, 6); V.settle(); t.shot('x13_refused')
V.act(V.key, 'Enter'); V.settle(); t.shot('x14_after')
V.act(V.key, 'Esc'); V.settle(); V.act(V.key, 'Esc'); V.settle(); t.shot('x15_returned')
