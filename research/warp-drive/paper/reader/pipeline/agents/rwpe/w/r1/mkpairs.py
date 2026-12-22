"""WPE: make every pair of an R1c/R1m phi file carry the SAME hat rates as the fitted pair 0, so that whichever pair the
evaluator chooses, its rates pass the cell test: tao_k = tao_0 (1 - t1_0)/(1 - t1_k), tai_k = tai_0 (1 - t2_0)/(1 - t2_k)
(admissibility is of the hat rates (1 - theta) a, def:tl5-hf-rates with thm:tl5-hfaleph4 (b)).
usage: mkpairs.py CASE VAR -> r1/phi_<case>_<var>p.npz"""
import sys, numpy as np
S = '/tmp/claude-0/-home-user-Claude-Method-Works/36602a96-aefb-52fa-89f4-29a4ab038dc7/scratchpad'
case, var = sys.argv[1], sys.argv[2]
Z = dict(np.load('%s/rwpe/w/r1/phi_%s_%s.npz' % (S, case, var))); P = Z['pairs']
for k in range(len(P)):
    Z['tao_%d' % k] = Z['tao_0'] * (1 - P[0, 0]) / (1 - P[k, 0])
    Z['tai_%d' % k] = Z['tai_0'] * (1 - P[0, 1]) / (1 - P[k, 1])
    print(case, var, 'pair', k, P[k].tolist(), 'hat o max diff', float(np.max(np.abs(Z['tao_%d' % k] * (1 - P[k, 0]) - Z['tao_0'] * (1 - P[0, 0])))))
np.savez('%s/rwpe/w/r1/phi_%s_%sp.npz' % (S, case, var), **Z)
