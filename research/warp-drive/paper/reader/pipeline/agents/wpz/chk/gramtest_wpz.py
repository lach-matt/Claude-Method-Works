"""WP-Z copy of R-WP-CPL gramtest.py, on the fixed cpl.py (S/wpz/run/code): a matrix on which cpl.gram_top is not an upper bound, and a random search at larger spreads, old vs fixed"""
import sys, os, itertools, numpy as np
R = '/tmp/claude-0/-home-user-Claude-Method-Works/36602a96-aefb-52fa-89f4-29a4ab038dc7/scratchpad/rwpcpl'; WZ = '/tmp/claude-0/-home-user-Claude-Method-Works/36602a96-aefb-52fa-89f4-29a4ab038dc7/scratchpad/wpz/run'
sys.path.insert(0, os.path.join(WZ, 'code')); sys.path.insert(0, os.path.join(WZ, 'code', 'eng'))
import cpl, tmk as TK
sys.path.insert(0, R)
import gramfix
TK.set_order(3)
d = TK.var(np.zeros(1), np.ones(1), 0)
def mk(A0, A1):
    T = cpl.tzeros(A0.shape + (1,))
    for idx in itertools.product(*[range(s) for s in A0.shape]):
        T[idx] = d * A1[idx] + A0[idx]
    return T
def samp(A0, A1):
    return max(np.linalg.eigvalsh((A0 + s * A1).T @ (A0 + s * A1))[-1] for s in np.linspace(-1, 1, 2001))
for a in (0.5, 0.2, 0.05, 0.01):
    A0 = np.array([[1.0, 0.0], [0.0, 0.5]]); A1 = np.array([[0.0, 0.0], [a, 0.0]])
    T = mk(A0, A1)
    old = float(cpl.gram_top(T)[0]); new = float(gramfix.gram_top_fixed(T, record=False)[0]); s = samp(A0, A1)
    print('a=%-5g sampled max %.9f  cpl.gram_top %.9f (%s)  fixed %.9f (%s)' % (a, s, old, 'HOLDS' if old >= s else 'FAILS', new, 'HOLDS' if new >= s else 'FAILS'))
rng = np.random.default_rng(11)
for eps in (0.05, 0.2, 0.5):
    fo = fn = 0
    for t in range(200):
        A0 = rng.normal(size=(7, 5)); A1 = rng.normal(size=(7, 5)) * eps
        T = mk(A0, A1); s = max(np.linalg.eigvalsh((A0 + x * A1).T @ (A0 + x * A1))[-1] for x in np.linspace(-1, 1, 81))
        fo += float(cpl.gram_top(T)[0]) < s; fn += float(gramfix.gram_top_fixed(T, record=False)[0]) < s
    print('random 7x5, eps %.2f: 200 trials, cpl.gram_top below the sampled max in %d, fixed in %d' % (eps, fo, fn))
