"""WPE: which couplings the rates' admissibility is sensitive to (FLOAT, computed). For a case: lam_max at the nodes (evaluator's
reading M0, and the R1-candidate reading M3) with (a) all of O scaled by gam, (b) only the same-level part (C[j][j]) scaled,
(c) only the cross-level part (C[j][j'], j' < j) scaled, (d) the m >= 1 inputs (M, F, H of orders >= 1) scaled through the
recursion; the location and the Perron vector's leading entries at the maximum; gam* where lam_max reaches 1 (bisection)."""
import sys, os, json, math, numpy as np
LIGHT = os.environ.get('CD_LIGHT') == '1'       # fewer scale points and 12 bisection steps (the cases after 1A)
GPTS = (1.0, 1.25, 2.0, 3.0) if LIGHT else (1.0, 1.05, 1.1, 1.25, 1.5, 2.0, 3.0)
NBIS = 12 if LIGHT else 18
from wpelib import *
import rigio
from margins import tlp


def bulk_parts(Z, gs, gx):
    Z2 = dict(Z); C = Z['C'].copy(); N = C.shape[0] - 1
    for j in range(N + 1):
        for jj in range(j + 1):
            C[j][jj] = C[j][jj] * (gs if jj == j else gx)
    Z2['C'] = C
    return bulkN(Z2)


def recur(Z, gm):
    """C from the dumped per-order pieces with the m >= 1 inputs scaled by gm (the evaluator's recursion, as eq:tl5-hfxi-recursion)"""
    N = Z['C'].shape[0] - 1; npts = len(Z['O2']); w = np.array([1 / math.sqrt(2), 1 / math.sqrt(2), 1.0, 0.0])
    C = np.zeros((N + 1, N + 1, npts, 4))
    for j in range(1, N + 1):
        for s in range(j):
            g = 1.0 if s == 0 else gm
            m = math.comb(j, s + 1); j1, j0 = j - s, j - 1 - s
            C[j][j1] += m * g * Z['mv_%d' % s]
            C[j][j0] += m * g * (Z['P2_%d' % s] + Z['P1_%d' % s])[:, None] * w[None]
            C[j][j0][:, 3] += m * g * (Z['P3_%d' % s] + Z['P0_%d' % s])
            for jj in range(j0 + 1):
                C[j][jj] += m * g * Z['Q11_%d' % s][:, None] * C[j0][jj]
    return C


def main(case):
    Z = load(case); nu, nv, nx = [int(a) for a in Z['sh']]; kap = float(Z['KAP'][0]); ust = float(Z['ust'][0])
    Do, Di = EN(Z); t1g, t2g, ins = taus(Z)
    C0 = recur(Z, 1.0)
    out = dict(case=case, recur_rel_err=float(np.max(np.abs(C0 - Z['C']) / np.maximum(np.abs(Z['C']), 1e-300) * (np.abs(Z['C']) > 0))))
    bo, bi = Z['b_o'], Z['b_i']
    wu, wv = Z['wu'] / (1 - Z['t1']), Z['wv'] / (1 - Z['t2'])
    eo, ei = tlp(Z['ar0'], Z['RTS'], Z['uu'], Z['vv'], ust, VSTAR, kap, kap, wu, wv)
    Eo_t, Ei_t = np.interp(t1g, Z['uu'], eo), np.interp(t2g, Z['vv'], ei)
    RD = {'M0': (per_point(Z, np.repeat(bo[:, None], nv, 1), np.repeat(bi[None, :], nu, 0)), np.ones((nu, nv), bool)),
          'M3': (per_point(Z, Eo_t + kap * Ei_t, Ei_t + kap * Eo_t), ins)}
    def lm(Bn, rd, where=False):
        (Ao, Ai), mask = RD[rd]
        l, V = lam(Bn, Do, Di, Ao, Ai, vec=True)
        L = np.where(mask[:, :, None], l.reshape(nu, nv, nx), -np.inf)
        if not where:
            return float(L.max())
        k = int(np.argmax(L)); i, j, x = np.unravel_index(k, L.shape)
        v = V[k] / V[k].max(); top = np.argsort(v)[::-1][:5]
        lab = ['(%d,%s)' % (q // 4, '+-p0'[q % 4]) for q in top]
        return dict(lam=float(L.max()), u=float(Z['uu'][i]), v=float(Z['vv'][j]), ix=int(x), perron_top=list(zip(lab, [round(float(v[q]), 3) for q in top])))
    for rd in ('M0', 'M3'):
        res = {}
        for name, f in (('all', lambda g: bulk_parts(Z, g, g)), ('same', lambda g: bulk_parts(Z, g, 1.0)), ('cross', lambda g: bulk_parts(Z, 1.0, g)),
                        ('m>=1', lambda g: (lambda Z2: (Z2.__setitem__('C', recur(Z, g)), bulkN(Z2))[1])(dict(Z)))):
            pts = {('%g' % g): lm(f(g), rd) for g in GPTS}
            lo, hi = 1.0, 3.0
            if pts['1'] < 1 and pts['3'] > 1:
                for _ in range(NBIS):
                    mid = 0.5 * (lo + hi)
                    if lm(f(mid), rd) > 1: hi = mid
                    else: lo = mid
                gstar = 0.5 * (lo + hi)
            else:
                gstar = None
            res[name] = dict(lam=pts, gam_star=gstar)
        res['where_gam1'] = lm(bulk_parts(Z, 1, 1), rd, True)
        res['where_gam1.25'] = lm(bulk_parts(Z, 1.25, 1.25), rd, True)
        res['where_gam0'] = lm(bulk_parts(Z, 0, 0), rd, True)
        out[rd] = res
        print(case, rd, json.dumps({k: (v['gam_star'], v['lam']) if 'gam_star' in v else v for k, v in res.items()}), flush=True)
    json.dump(out, open('%s/rwpe/w/m/cdecomp_%s.json' % (S, case), 'w'), indent=1)
    print('recur rel err', out['recur_rel_err'])


if __name__ == '__main__':
    for c in sys.argv[1:]:
        main(c)
