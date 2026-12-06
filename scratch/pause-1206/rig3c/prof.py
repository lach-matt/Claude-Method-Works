"""RIG-COND: (i) the shared-contraction enclosures (cells3.cell_jets_tmk_shared) against the per-cell ones
(cells3.cell_jets_tmk_list) on B&B-shaped cell lists: the |R^| bounds must agree to rounding; (ii) where the time goes:
jets (list / shared) versus the closed-form formula (rnew.rnorm_bounds), per cell, at several list sizes.
usage: prof.py SEED K NPARENT E"""
import sys, time, json, numpy as np
sys.path.insert(0, '../g0')
import cells as CL, cells3 as C3, rnew as RN, tmk as TK
SEED, Kk, NP, E = int(sys.argv[1]), int(sys.argv[2]), int(sys.argv[3]), int(sys.argv[4])
TK.set_order(Kk)
bg = CL.Background(SEED)
rng = np.random.default_rng(5)
h = 2.0 ** -E
# NP parent cells of half-width 2h on the dyadic grid of D_A's chart box, each split in 8 (as one B&B level does)
par = np.zeros((NP, 3, 2))
lim = [(-1.0, -0.0234), (-1.0, 1.0), (-1.0, 1.0)]
for i in range(3):
    n = int((lim[i][1] - lim[i][0]) / (4 * h))
    k = rng.integers(0, n, NP)
    par[:, i, 0] = lim[i][0] + 4 * h * k; par[:, i, 1] = par[:, i, 0] + 4 * h
kids = []
for bits in range(8):
    ch = par.copy(); m = 0.5 * (par[:, :, 0] + par[:, :, 1])
    for ax in range(3):
        if (bits >> ax) & 1: ch[:, ax, 0] = m[:, ax]
        else: ch[:, ax, 1] = m[:, ax]
    kids.append(ch)
cells = np.concatenate(kids)
out = {'seed': SEED, 'K': Kk, 'nparent': NP, 'e': E, 'ncells': len(cells)}
T0 = time.time(); F1, (U1, V1, X1) = C3.cell_jets_tmk_list(bg, cells, 2); t_list = time.time() - T0
T0 = time.time(); u1, l1 = RN.rnorm_bounds(F1, X1, U1); t_form = time.time() - T0
T0 = time.time(); F2, (U2, V2, X2) = C3.cell_jets_tmk_shared(bg, cells, 2); t_sh = time.time() - T0
u2, l2 = RN.rnorm_bounds(F2, X2, U2)
pre = C3.share_plan(cells, bg)
out.update(t_jets_list_ms=1e3 * t_list / len(cells), t_jets_shared_ms=1e3 * t_sh / len(cells), t_formula_ms=1e3 * t_form / len(cells),
           distinct_t=len(pre['ut']), distinct_ts=len(pre['up']),
           max_rel_diff_upper=float(np.max(np.abs(u1 - u2) / u1)), max_rel_diff_lower=float(np.max(np.abs(l1 - l2) / np.maximum(u1, 1e-300))))
print(json.dumps(out), flush=True)
json.dump(out, open('prof_s%d_K%d_n%d_e%d.json' % (SEED, Kk, NP, E), 'w'))
