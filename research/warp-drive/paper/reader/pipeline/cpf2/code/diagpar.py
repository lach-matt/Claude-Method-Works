"""why the parity control of cpfself is not caught: e values met by the reality rule, and what each variant changes
(centre values, m <= MMAX, one 2^-10 cell, seed 1).  usage: diagpar.py MMAX"""
import sys, os, json
import numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import memguard, cpf, cpfp, tmk as TK, cells as CL
TK.set_order(3)
mm = int(sys.argv[1])
c = (-0.0625, -0.3125, -0.5); k = 10
bx = np.array([[[ci - 2.0 ** -k, ci + 2.0 ** -k] for ci in c]])
bg = CL.Background(1)
orig = cpf._sgnmask
seen = {}
def recm(par, p2):
    e = par.reshape((-1,) + (1,) * p2.ndim) + p2[None]
    u, n = np.unique(e, return_counts=True)
    for a, b in zip(u, n):
        seen[int(a)] = seen.get(int(a), 0) + int(b)
    return orig(par, p2)
variants = {
    'rule': recm,
    'e2 -> +1': lambda par, p2: np.where(orig(par, p2) == -1.0, 1.0, orig(par, p2)),
    'odd kept (+1)': lambda par, p2: np.where((par.reshape((-1,) + (1,) * p2.ndim) + p2[None]) % 2 == 1, 1.0, orig(par, p2)),
    'e0 -> -1 (e>=4 kept)': lambda par, p2: np.where((par.reshape((-1,) + (1,) * p2.ndim) + p2[None]) == 0, -1.0, orig(par, p2)),
}
out = {}
for nm, f in variants.items():
    cpf._sgnmask = f
    try:
        out[nm] = cpfp.cell_F(bg, bx, mmax=mm, batch=1, centres=True)
    finally:
        cpf._sgnmask = orig
print('e values met (count of mask entries):', seen)
for nm in variants:
    print('%-22s' % nm, ' '.join('%s %.3e' % (q, abs(out[nm][q][0] / out['rule'][q][0] - 1)) for q in sorted(out['rule'])))
