"""SCOPE-P: summarise ebud.py's output (FLOAT).  Per-group elasticities and rho_g at V0x's cells; which groups decide lam
at the tight cells; per-group budgets under the per-group Lemma 8 (sum_g delta_g rho_g <= 1 - lam); counts by delta."""
import sys, json
import numpy as np
d = np.load(sys.argv[1])
G = ['B', 'O', 'M0', 'M1p', 'F0', 'F1p', 'H0', 'H1p', 'E']
lam, rho, de = d['lam'], d['rho'], d['delta']
L = len(lam)
out = dict(cells=L, lam_max=float(lam.max()), delta_min=float(de.min()),
           delta_q=[float(x) for x in np.quantile(de, [0.001, 0.01, 0.1, 0.5, 0.9])],
           n_delta_below={str(x): int((de < x).sum()) for x in (0.01005, 0.0125, 0.015, 0.02, 0.03, 0.05, 0.1)})
e = np.stack([d['e_' + g] for g in G], 1); r = np.stack([d['r_' + g] for g in G], 1)
up = [i for i, g in enumerate(G) if g != 'E']
euler = e[:, up].sum(1) / lam                      # sum of upper-end elasticities / lam: 1 by homogeneity (check)
out['euler_check'] = [float(np.min(euler)), float(np.median(euler)), float(np.max(euler))]
share = e / lam[:, None]
tight = de < np.quantile(de, 0.1)
for nm, m in (('all', np.ones(L, bool)), ('tight10pct', tight), ('tightest100', np.argsort(de)[:100])):
    if m.dtype != bool:
        mm = np.zeros(L, bool); mm[m] = True; m = mm
    out['share_' + nm] = {g: [float(np.quantile(share[m, i], q)) for q in (0.1, 0.5, 0.9)] for i, g in enumerate(G)}
    out['rho_' + nm] = {g: [float(np.quantile(r[m, i], q)) for q in (0.1, 0.5, 0.9)] for i, g in enumerate(G)}
# per-group Lemma 8: budgets if one group takes the whole slack (others exact): delta_g = (1 - lam)/rho_g
slack = 1 - lam
for i, g in enumerate(G):
    dg = slack / np.maximum(r[:, i], 1e-300)
    out.setdefault('alone_delta_q', {})[g] = [float(np.quantile(dg, q)) for q in (0.001, 0.01, 0.1, 0.5)]
# an allocation: m >= 1 couplings (M1p, F1p, H1p) given a factor 2 (delta 1.0); the rest share the remaining slack uniformly
loose = [G.index(g) for g in ('M1p', 'F1p', 'H1p')]
rest = [i for i in range(len(G)) if i not in loose]
rem = slack - 1.0 * r[:, loose].sum(1)
du = rem / r[:, rest].sum(1)
out['alloc_m1_factor2'] = dict(cells_infeasible=int((rem <= 0).sum()),
                               delta_rest_q=[float(np.quantile(du[rem > 0], q)) for q in (0.001, 0.01, 0.1, 0.5)] if (rem > 0).any() else None)
rem2 = slack - 0.5 * r[:, loose].sum(1); du2 = rem2 / r[:, rest].sum(1)
out['alloc_m1_half'] = dict(cells_infeasible=int((rem2 <= 0).sum()),
                            delta_rest_q=[float(np.quantile(du2[rem2 > 0], q)) for q in (0.001, 0.01, 0.1, 0.5)] if (rem2 > 0).any() else None)
# uniform per-entry delta (WPE-K's) against the per-group sum
out['uniform_vs_groupsum'] = [float(np.median(r[:, up].sum(1) / rho)), float(np.max(r[:, up].sum(1) / rho))]
B = d['box']; i = int(np.argmin(de))
out['argmin'] = dict(box=[float(x) for x in B[i]], lam=float(lam[i]), rho=float(rho[i]),
                     share={g: float(share[i, k]) for k, g in enumerate(G)}, rho_g={g: float(r[i, k]) for k, g in enumerate(G)})
print(json.dumps(out, indent=1))
