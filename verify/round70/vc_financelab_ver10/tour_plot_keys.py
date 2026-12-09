# round 70 (8 Dec 2026): FinanceLab beta ver10 on the Virtual Calculator, after its Check: every plot from soft key 6, Plot;
# Flows on the NPV plot and Grow on the EFF% plot (soft key 5), and the words of the help pages and the break-even menu.
import t, time
V = t.V
print('run', V.run_program('FinanceLab_beta_ver10')); V.settle()
t.shot('p01_welcome')
V.act(V.key, 'Enter'); V.settle(); t.shot('p02_menu')
# ---- Bonds: Plot, Back; help page 2
V.pick(2); V.settle(); t.shot('p03_bonds')
V.act(V.soft, 6); V.settle(); t.shot('p04_bonds_plot')
V.act(V.soft, 6); V.settle(); t.shot('p05_bonds_back')
V.act(V.key, 'Enter'); V.settle(); V.pick(6); V.settle(); V.act(V.key, 'Enter'); V.settle(); t.shot('p06_bonds_help2')
V.act(V.key, 'Esc'); V.settle(); V.act(V.key, 'Esc'); V.settle()
# ---- Cash flows: soft key 5 does nothing; Plot; Flows; Back; Esc; help pages 1 and 3
V.pick(3); V.settle(); t.shot('p07_cflo')
V.soft(5); time.sleep(1.5); V.settle(); t.shot('p08_cflo_key5')
V.act(V.soft, 6); V.settle(); t.shot('p09_npv_plot')
V.act(V.soft, 5); V.settle(); t.shot('p10_flows')
V.act(V.soft, 6); V.settle(); t.shot('p11_npv_again')
V.act(V.key, 'Esc'); V.settle(); t.shot('p12_cflo_back')
V.act(V.key, 'Enter'); V.settle(); V.pick(5); V.settle(); t.shot('p13_cflo_help1')
V.act(V.key, 'Enter'); V.settle(); V.act(V.key, 'Enter'); V.settle(); t.shot('p14_cflo_help3')
V.act(V.key, 'Enter'); V.settle(); V.act(V.key, 'Esc'); V.settle()
# ---- Interest rates: soft key 5 does nothing; Plot; Grow; Right; Esc; Back; help page 2
V.pick(5); V.settle(); t.shot('p15_icnv')
V.soft(5); time.sleep(1.5); V.settle(); t.shot('p16_icnv_key5')
V.act(V.soft, 6); V.settle(); t.shot('p17_eff_plot')
V.act(V.soft, 5); V.settle(); t.shot('p18_grow')
V.act(V.key, 'Right'); V.settle(); t.shot('p19_grow_12')
V.act(V.key, 'Esc'); V.settle(); t.shot('p20_eff_plot_12')
V.act(V.soft, 6); V.settle(); t.shot('p21_icnv_back')
V.act(V.key, 'Enter'); V.settle(); V.pick(6); V.settle(); V.act(V.key, 'Enter'); V.settle(); t.shot('p22_icnv_help2')
V.act(V.key, 'Enter'); V.settle(); V.act(V.key, 'Esc'); V.settle()
# ---- Break-even: Plot, Back; its menu; help page 2
V.pick(7); V.settle(); V.pick(3); V.settle(); t.shot('p23_bkev')
V.act(V.soft, 6); V.settle(); t.shot('p24_bkev_plot')
V.act(V.soft, 6); V.settle(); V.act(V.key, 'Enter'); V.settle(); t.shot('p25_bkev_menu')
V.pick(3); V.settle(); V.act(V.key, 'Enter'); V.settle(); t.shot('p26_bkev_help2')
V.act(V.key, 'Enter'); V.settle(); V.act(V.key, 'Esc'); V.settle(); V.act(V.key, 'Esc'); V.settle(); V.act(V.key, 'Esc'); V.settle()
t.shot('p27_returned')
