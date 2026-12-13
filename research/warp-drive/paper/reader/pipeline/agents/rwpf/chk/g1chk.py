"""R-WPF: recompute the query-cell W of wpfrun from its saved cells with g1 = 1 + 2 s_b(case) in place of 1.0006"""
import sys, os, json, math
S = '/tmp/claude-0/-home-user-Claude-Method-Works/36602a96-aefb-52fa-89f4-29a4ab038dc7/scratchpad'
W_ = os.path.join(S, 'wpf'); PB = os.path.join(W_, 'pb')
sys.path.insert(0, W_); sys.path.insert(0, PB)
import numpy as np
import face as FC, phi as PH
from ball import U as UR
seed, dom = int(sys.argv[1]), sys.argv[2]
cases = {(1, 'A'): ('-2.0', 'mu1e-05_t0.00561258_0.03_sb0.0003_th0.6875_x0.2', 3e-4),
         (2, 'A'): ('-2.0', 'mu3e-05_t0.00187086_0.01_sb0.0001_th0.75_x0.25', 1e-4),
         (1, 'S'): ('-1.1', 'mu1e-06_t0.0042972_0.1_sb0.001_th0.75_x0.65', 1e-3),
         (2, 'S'): ('-1.1', 'mu3e-06_t0.00128916_0.03_sb0.0001_th0.875_x0.45', 1e-4)}
u, tag, sb = cases[(seed, dom)]
sg = dict(np.load(os.path.join(W_, 'ev', 'sgdump2_s%d_%s_%s_s1.npz' % (seed, u, tag))))
z = np.load(os.path.join(W_, 'out', 'wpfrun_s%d_%s_cells.npz' % (seed, dom)))
o = {k: z[k] for k in z.files}
r = json.load(open(os.path.join(W_, 'out', 'wpfrun_s%d_%s.json' % (seed, dom))))
D = FC.Domain(dom)
ro = PH.PLRate(sg['g_uu'], sg['g_a_o'], -10.0); ri = PH.PLRate(sg['g_vv'], sg['g_a_i'], 0.5)
wt = PH.Weight(ro, ri, D.ustar if dom == 'A' else -1.1, 3.5)
if dom == 'S': wt.us = PH._fr(D.US_HI)
mu = float(r['mu']); U53 = 2.0 ** -53
pref = 1.0 / (mu * mu) * (1 + 6 * U53)
tr = FC.tau_ranges(o['boxes'])
ph = wt.sup_arr(tr[1], tr[3])
fac = pref * np.exp(0.5 * ph) * (1 + 4 * U53) ** 2
W0 = fac * o['entry_txtPi1L2']
print('recomputed log10 W', math.log10(W0.max()), 'json', r['log10W']['entry_txtPi1L2'])
g_old = 1 + 2 * 3e-4; g_new = 1 + 2 * sb
mx_old = np.maximum.reduce([o['CSh3_g1'], o['CSf3'], o['C1L2'], o['krec_Pi1L2']])
i1q = o['entry_txtPi1L2'] / mx_old
print('i1q spread', i1q.min(), i1q.max(), '1/(1-xpsiq)', 1 / (1 - r['xpsiq']))
mx_new = np.maximum.reduce([o['CSh3_g1'] * (g_new / g_old), o['CSf3'], o['C1L2'], o['krec_Pi1L2']])
W1 = fac * mx_new * i1q.max()
print('g1 old %.6f new %.6f: log10 W new %.6f  shift %+.2e decades' % (g_old, g_new, math.log10(W1.max()), math.log10(W1.max() / W0.max())))
i0, i1 = int(np.argmax(W0)), int(np.argmax(W1))
print('argmax old', i0, 'new', i1, 'box', o['boxes'][i1].tolist())
lead = (o['CSh3_g1'] >= np.maximum.reduce([o['CSf3'], o['C1L2'], o['krec_Pi1L2']]))
print('cells where g1CSh leads: %d of %d; max W among them (old g1) log10 %.6f, (new g1) %.6f' %
      (lead.sum(), len(lead), math.log10(W0[lead].max()), math.log10(W1[lead].max())))
# the stub's text W (bnbw) uses the evaluator's x_CP0v with G1X = 1.02 >= every case's 1 + 2 s_b: valid, larger
import time, resource
print('cpu %.1f s, VmHWM %s' % (time.process_time(), [l.split()[1] + ' kB' for l in open('/proc/self/status') if l.startswith('VmHWM')][0]))
