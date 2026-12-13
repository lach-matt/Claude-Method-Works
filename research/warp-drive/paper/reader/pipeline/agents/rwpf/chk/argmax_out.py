"""R-WPF: where the record's node maximum sits, against D^kappa (exact tau membership)"""
import sys, os, math, glob
from fractions import Fraction as Fr
import numpy as np
EV = '/tmp/claude-0/-home-user-Claude-Method-Works/36602a96-aefb-52fa-89f4-29a4ab038dc7/scratchpad/wpf/ev'
seed, dom = int(sys.argv[1]), sys.argv[2]
u = '-2.0' if dom == 'A' else '-1.1'
f = sorted(glob.glob(os.path.join(EV, 'wpfdump_s%d_%s_*' % (seed, u))), key=lambda p: float(os.path.basename(p).split('_t')[1].split('_')[0]))[0]
z = np.load(f); sg = np.load(f.replace('wpfdump_', 'sgdump2_'))
uu, vv = sg['g_uu'], sg['g_vv']; mu = float(z['k_mu'])
CP = np.asarray(z['x_CP'], float).reshape(len(uu), len(vv), -1).max(axis=2)
ev = np.log(CP) + sg['g_phi'] / 2 - 2 * math.log(mu)
us = Fr(-2) if dom == 'A' else Fr(-11, 10)
i, j = np.unravel_index(np.argmax(ev), ev.shape)
U, V = Fr(float(uu[i])), Fr(float(vv[j]))
t1 = U + Fr(1, 100) * (V - Fr(1, 2)); t2 = V + Fr(1, 100) * (U + 10)
print(os.path.basename(f))
print('grid u [%g, %g] (%d), v [%g, %g] (%d)' % (uu[0], uu[-1], len(uu), vv[0], vv[-1], len(vv)))
print('record node max log10 %.9f at node (u, v) = (%.6f, %.6f): tau1 = %.6f (u* %s), tau2 = %.6f (v* 3.5); inside D^kappa: %s'
      % (ev[i, j] / math.log(10), uu[i], vv[j], float(t1), float(us), float(t2), t1 <= us and t2 <= Fr(7, 2)))
print('w_LSUP/ln10 %.9f' % (float(z['w_LSUP']) / math.log(10)))
ins = np.zeros_like(ev, bool)
for a in range(len(uu)):
    for b in range(len(vv)):
        A, B = Fr(float(uu[a])), Fr(float(vv[b]))
        ins[a, b] = (A + Fr(1, 100) * (B - Fr(1, 2)) <= us) and (B + Fr(1, 100) * (A + 10) <= Fr(7, 2))
k = np.unravel_index(np.argmax(np.where(ins, ev, -np.inf)), ev.shape)
print('inside max log10 %.9f at (%.6f, %.6f); nodes inside %d of %d (u, v) nodes' % (ev[k] / math.log(10), uu[k[0]], vv[k[1]], ins.sum(), ins.size))
print('nodes outside D^kappa with value above the inside max: %d' % int(np.sum((~ins) & (ev > ev[k]))))
import time
print('cpu %.1f s, VmHWM %s' % (time.process_time(), [l.split()[1] + ' kB' for l in open('/proc/self/status') if l.startswith('VmHWM')][0]))
