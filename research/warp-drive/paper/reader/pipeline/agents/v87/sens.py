"""First-order spread of f_ab over ALL approximants of a kind (|C - C~| <= eps0), at every point of G.
For each field F and multi-index alpha (|alpha| <= 2) the jet entry F_alpha(c) moves by at most
   rad = eps0/alpha! * sum_i |T_i^(a1)(t)| sum_j |T_j^(a2)(s)| sum_k |T_k^(a3)(x)|,
so f_ab moves by at most  sum_{F,alpha} |d f_ab / d F_alpha| rad  + O(rad^2).
Partial derivatives by central differences of the generic-Ricci evaluation of grid.py."""
import sys, pickle
import numpy as np
sys.argv = [sys.argv[0], sys.argv[1]]
import grid

EPS0 = 5e-19
fields = "RmnWs"
for kind, bound in (("first", 2.42e-3), ("second", 3.73e-5)):
    base_jets = {F: grid.field_jet(kind, F) for F in fields}
    orig = grid.field_jet
    def run(jets):
        grid.field_jet = lambda k, F: jets[F]
        f, _ = grid.residuals(kind)
        grid.field_jet = orig
        return np.stack([f[k] for k in ['ll', 'ln', 'nn', 'lx', 'nx', 'xx', '11', '22']])
    f0 = run(base_jets)
    absB = {"t": [np.abs(B) for B in grid.Bt], "s": [np.abs(B) for B in grid.Bs], "x": [np.abs(B) for B in grid.Bx]}
    var = np.zeros_like(f0)
    for F in fields:
        for idx, (a, b, c) in enumerate(grid.MULTI):
            rad = EPS0 / grid.FACT[idx] * (absB["t"][a].sum(1)[:, None, None] * absB["s"][b].sum(1)[None, :, None]
                                           * absB["x"][c].sum(1)[None, None, :])
            h = 1e-6 * max(1.0, np.abs(base_jets[F][idx]).max())
            jp = {G: v.copy() for G, v in base_jets.items()}; jm = {G: v.copy() for G, v in base_jets.items()}
            jp[F][idx] += h; jm[F][idx] -= h
            d = (run(jp) - run(jm)) / (2 * h)
            var += np.abs(d) * rad[None]
    tot = np.abs(f0) + var
    i = np.unravel_index(np.argmax(tot.max(0)), tot.shape[1:])
    print("%s kind: max over G, ab of |f_ab| + spread = %.9e at %s; spread there (ll) = %.3e; claimed bound %.3g; margin %.3e"
          % (kind, tot.max(), i, var[0][i], bound, bound - tot.max()))
    print("   largest spread anywhere on G, any ab: %.3e ; at (0,23,*) ll spreads: %s" %
          (var.max(), np.array2string(var[0, 0, 23, [6, 8, 9, 10]], precision=3)))
    np.save("spread_%s.npy" % kind, var)
