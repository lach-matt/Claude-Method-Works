"""WPE: r1/phi_<case>_<var>.npz with every rate multiplied by s -> r1/phi_<case>_<var>x<s>.npz (to measure what a rate margin
costs f and rho through the patched evaluator).  usage: scalephi.py CASE VAR S"""
import sys, numpy as np
S = '/tmp/claude-0/-home-user-Claude-Method-Works/36602a96-aefb-52fa-89f4-29a4ab038dc7/scratchpad'
case, var, s = sys.argv[1], sys.argv[2], float(sys.argv[3])
Z = dict(np.load('%s/rwpe/w/r1/phi_%s_%s.npz' % (S, case, var)))
for k in list(Z):
    if k.startswith('tao_') or k.startswith('tai_'):
        Z[k] = Z[k] * s
np.savez('%s/rwpe/w/r1/phi_%s_%sx%g.npz' % (S, case, var, s), **Z)
print('wrote', '%s/rwpe/w/r1/phi_%s_%sx%g.npz' % (S, case, var, s))
