"""N-APP1 (computed, floating point; a diagnostic, never a certificate): the printed approximant of a case assembled from
its integers (F = F_seed + (v - 1/2)^4 sum chi_i psi_j G_ij), its 2-jets in (u, v, x) by truncated Taylor arithmetic,
and its residual by the axis-regular scheme (regform.py)."""
import sys, numpy as np
sys.path.insert(0, '/tmp/claude-0/-home-user-Claude-Method-Works/36602a96-aefb-52fa-89f4-29a4ab038dc7/scratchpad/g0')
from jets import Jet, compose_chart, basis
import sources as S0
import rep
from regform import regular_components

D2 = ('', 'u', 'v', 'x', 'uu', 'uv', 'vv', 'ux', 'vx', 'xx')
SRCMODE = {}
ALPHA = {'': (0, 0, 0), 'u': (1, 0, 0), 'v': (0, 1, 0), 'x': (0, 0, 1), 'uu': (2, 0, 0), 'uv': (1, 1, 0),
         'vv': (0, 2, 0), 'ux': (1, 0, 1), 'vx': (0, 1, 1), 'xx': (0, 0, 2)}


def phi_jet(sj, N):
    s0 = sj.val
    inn = (s0 > 0) & (s0 < 1)
    out = Jet.const(np.where(s0 >= 1, 1.0, 0.0), N)
    if inn.any():
        ss = Jet(np.where(inn[None], sj.c, 0.5 * (np.arange(sj.c.shape[0]) == 0)[(slice(None),) + (None,) * s0.ndim]), N)
        A = (-1 * ss.recip()).exp(); B = (-1 * (1 - ss).recip()).exp()
        P = A / (A + B)
        out = Jet(np.where(inn[None], P.c, out.c), N)
    return out


def pou_jets(yj, cuts, d, N):
    n = len(cuts) + 1
    Ps = [phi_jet((yj - float(c) + float(d)) / (2 * float(d)), N) for c in cuts]
    out = []
    for i in range(n):
        lo = Ps[i - 1] if i > 0 else Jet.const(np.ones(yj.val.shape), N)
        hi = Ps[i] if i < n - 1 else Jet.const(np.zeros(yj.val.shape), N)
        out.append(lo - hi)
    return out


def eval_poly_derivs(Cf, t, s, x, N):
    """values of d^a G at scattered points (t, s, x) for |a| <= N (G Chebyshev tensor Cf)"""
    from numpy.polynomial import chebyshev as Ch
    idx, pos, pairs, fact = basis(N)
    out = {}
    for a in idx:
        A = Cf
        for ax in range(3):
            if a[ax]:
                A = Ch.chebder(A, m=a[ax], axis=ax)
        # evaluate at scattered points: contract x, then s, then t
        Vt = Ch.chebvander(t, A.shape[0] - 1); Vs = Ch.chebvander(s, A.shape[1] - 1); Vx = Ch.chebvander(x, A.shape[2] - 1)
        out[a] = np.einsum('pi,pj,pk,ijk->p', Vt, Vs, Vx, A, optimize=True)
    return out


def field_jets(case, Z, p, U, V, X, N=2, L=None):
    """jets of order N in (u, v, x) of the five fields of the printed approximant at points (U, V, X) (1-D arrays)"""
    C = rep.CASES[case]
    if L is None:
        L = rep.layout(case, enlarge=True) if SRCMODE.get('enlarged') else rep.layout(case, enlarge=True, clip=(rep.xi_of_u(-10), 0.5, 3.5))
    seed = S0.seed(U, V, X, N)
    u = Jet.var(0, U, N); v = Jet.var(1, V, N); xj = Jet.var(2, X, N)
    xi = S0.asinh_jet((u + 1) / float(rep.A_CH))
    chis = pou_jets(xi, L['cxi'], L['dxi'], N); psis = pou_jets(v, L['cv'], L['dv'], N)
    vq = (v - 0.5) * (v - 0.5); vq = vq * vq
    F = {k: (seed[k] if k in ('R', 'W') else Jet.const(np.zeros(U.shape), N)) for k in rep.FIELDS}
    for i, (mx, hx) in enumerate(L['xi']):
        for j, (mv, hv) in enumerate(L['v']):
            w = chis[i] * psis[j]
            act = np.abs(w.c).max(axis=0) > 0
            if not act.any():
                continue
            tj = (xi - float(mx)) / float(hx); sj = (v - float(mv)) / float(hv)
            for k in rep.FIELDS:
                Cf = Z['%d_%d_%s' % (i, j, k)].astype(float) * 10.0 ** -p
                d = eval_poly_derivs(Cf, tj.val, sj.val, X, N)
                Gj = compose_chart(d, tj, sj, xj, N)
                F[k] = F[k] + vq * w * Gj
    return F


def residual(F, X):
    J = {k: {d: F[k].deriv_value(ALPHA[d]) for d in D2} for k in rep.FIELDS}
    Sv = ((1 + X) * J['m'][''] + (1 - X) * J['n']['']) / 3
    f = regular_components(X, J, np.exp(Sv), np.exp(2 * J['W']['']), one=1.0)
    rho = J['R'][''] ** 4 / np.sqrt(72)
    q = np.sqrt(np.maximum(1 - X * X, 0))
    return {ab: rho * f[ab] * (q if ab in ('lx', 'nx') else 1) for ab in f}


if __name__ == '__main__':
    case = sys.argv[1]
    import json
    SRC = sys.argv[2] if len(sys.argv) > 2 else 'prov'; SRCMODE['enlarged'] = SRC == 'prov2'; meta = json.load(open('%s_%s.json' % (SRC, case))); p = meta['p']
    Z = dict(np.load('%s_%s.npz' % (SRC, case)))
    C = rep.CASES[case]
    rng = np.random.default_rng(1)
    for (ua, ub, va, vb, tag) in ((-10, -4, 0.5, 2, 'far, early'), (-10, -4, 2, 3.5, 'far, late'),
                                  (-4, float(C['ustar']), 0.5, 2, 'near, early'), (-4, float(C['ustar']), 2, 3.5, 'near, late'),
                                  (-4.2, -3.8, 0.5, 3.5, 'xi-transition'), (-10, float(C['ustar']), 1.95, 2.05, 'v-transition')):
        n = 4000
        U = rng.uniform(ua, ub, n); V = rng.uniform(va, vb, n); X = rng.uniform(-1, 1, n)
        X[:200] = -1 + rng.uniform(0, 1e-3, 200); X[200:400] = 1 - rng.uniform(0, 1e-3, 200)
        F = field_jets(case, Z, p, U, V, X)
        f = residual(F, X)
        m = max(np.abs(f[ab]).max() for ab in f)
        med = np.median(np.max(np.abs(np.stack([f[ab] for ab in f])), axis=0))
        print('%s %-14s u [%g, %g] v [%g, %g]: max_ab |f_ab| sampled: max %.2e median %.2e (floating point)' %
              (case, tag, ua, ub, va, vb, m, med), flush=True)
