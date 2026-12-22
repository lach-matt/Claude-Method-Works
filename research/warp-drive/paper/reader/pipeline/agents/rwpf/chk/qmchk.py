# R-WPF: qm_ = (C2(0, mu^-2, mu^-1)/C2(0, 1, 1))^(1/2) with the evaluator's own ceq (a copy), J2MAX 80,000 as levelM_dz 806-813,
# against the dumps' w_qm_ (four cases).
import sys, math, os
import numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, '/tmp/claude-0/-home-user-Claude-Method-Works/36602a96-aefb-52fa-89f4-29a4ab038dc7/scratchpad/rwpf/code')
import ceq_copy as ceq
from wprov import dump_paths, CASES
c11 = ceq.C2(0, 1.0, 1.0, 80000)
print('C2(0, 1, 1, 80000) = %.10g' % c11)
for k in sorted(CASES):
    mu = CASES[k][1]
    q = math.sqrt(ceq.C2(0, mu ** -2, mu ** -1, 80000) / c11)
    z = np.load(dump_paths(*k)[0])
    qd = float(z['w_qm_'])
    print('%s mu %g: ceq qm_ %.16g  dump w_qm_ %.16g  rel diff %.2e' % (k, mu, q, qd, q / qd - 1))
