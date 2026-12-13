"""G0c (computed, on S-APP's size model, scratchpad/sapp/model.py, imported unchanged except the derivative weights):
pages of the printed approximant when the residual is certified at level N.
  - W_Gam runs over l <= N (the level-N commutation fields, weights mu^(l/2)) instead of l <= 3;
  - optionally the rho requirement of def:tl5-hf-constants: the unweighted sup of L^J Ric for |J| <= N - 1 (W_Gam with
    mu = 1, l <= N - 1), uniform target f_rho (rho is one global sup: no allocation);
  - the quantum per element and field is the smaller of the two; V2 levers of S-APP (interior growth, seed subtraction
    amplitudes, worst-case rule, phi allocation for f).
usage: pages.py CASE LAYOUT N MU LOG10F [LOG10FRHO] [LPHI]"""
import sys, math, json, numpy as np
sys.path.insert(0, '../sapp')
import model as M
from cases import CASES
case, lay, N, mu, lf = sys.argv[1], sys.argv[2], int(sys.argv[3]), float(sys.argv[4]), float(sys.argv[5])
lfr = float(sys.argv[6]) if len(sys.argv) > 6 and sys.argv[6] != '-' else None
f0, mu0, umax, L3, run, pre = CASES[case]
Lphi = float(sys.argv[7]) if len(sys.argv) > 7 else L3
rj = '../sapp/%s%s_%s.json' % (pre, lay, '-1.1' if umax == -1.1 else '-2')
OV = 1 / 0.9 ** 2
M.WMODE['mode'] = 'interior'; M.AMP.clear(); M.AMP.update({'R': 0.03, 'W': 0.2})

def weightsN(lmax):
    def w(i, j, k, g, mu_):
        i = i.astype(float); j = j.astype(float); k = k.astype(float)
        st, ss, sx = g['st'], g['ss'], g['sx']; T = M.Tgrowth
        WR = np.maximum.reduce([np.ones_like(i), T(i, 2) * st ** 2, T(j, 2) * ss ** 2, (k * sx) ** 2,
                                T(i, 1) * T(j, 1) * st * ss, T(i, 1) * k * st * sx, T(j, 1) * k * ss * sx])
        WG = np.ones_like(i)
        for l in range(1, lmax + 1):
            WG = np.maximum(WG, mu_ ** (l / 2) * np.maximum.reduce([T(i, l) * g['gt'] ** l, T(j, l) * g['gs'] ** l, (2 * k) ** l]))
        return M.KAPPA * WR * WG
    return w

E = json.load(open(rj))
Z = np.load(M.G0 + 'runs/' + run); Z = {k: Z[k] for k in ('u', 'v', 'R', 'W')}
mu_phi = min((1e-5, 1e-4, 1e-3), key=lambda m: abs(math.log(m) - math.log(max(mu, 1e-5))))
phi = M.phi_fn(umax, mu_phi, Lphi)
tot_n = 0; tot_d = 0.0; maxdeg = [0, 0, 0]; f = 10 ** lf
for el in E:
    g = M.geometry(el, Z)
    fe = f * math.exp(phi(el['u'][0], el['v'][0]) / 2)
    for F, d in el['fields'].items():
        A = d['A'] * 10 ** d['dq'] * M.AMP.get(F, 1.0); lr = [math.log(r) for r in d['rho']]
        M.weights = weightsN(N)
        delta, n, dig, mi, mj, mk = M.solve(A, lr, g, mu, fe / M.NF, 'cons')
        if lfr is not None:
            M.weights = weightsN(N - 1)
            d2 = M.solve(A, lr, g, 1.0, 10 ** lfr / M.NF, 'cons')[0]
            if d2 < delta:
                delta = d2
                i, j, k, lc = M.lattice(A, lr, delta / 2)
                z = np.exp(lc) / delta
                n = len(z); dig = float((np.floor(np.log10(np.maximum(z, 0.5)) + 1e-12) + 1).sum())
                mi, mj, mk = int(i.max()), int(j.max()), int(k.max())
        tot_n += n; tot_d += dig; maxdeg = [max(maxdeg[0], mi), max(maxdeg[1], mj), max(maxdeg[2], mk)]
n, dg = tot_n * OV, tot_d * OV
pg = (dg + 1.5 * n) / (79 * 121 * 0.86)
print('%s %s N=%d mu=%g f=1e%.1f%s Lphi=%.1f: entries %.3g digits %.3g (%.1f/entry) maxdeg %s pages %.0f' %
      (case, lay, N, mu, lf, '' if lfr is None else ' f_rho=1e%.1f' % lfr, Lphi, n, dg, dg / n, maxdeg, pg), flush=True)
