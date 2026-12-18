"""level-0 rates (V and Sym^2) for an approximant given by Chebyshev tensors on a chart, against the seed on the same
nodes; zeroth-order weights from the seed's radius (functions of (u, v) only).  computed."""
import numpy as np, sys, time
import sources as S, lemmaF as LF, drive0 as D0

def nodes(n):
    return np.cos(np.pi * np.arange(n) / (n - 1))[::-1]

def gauss(n):
    return np.cos(np.pi * (np.arange(n) + 0.5) / n)[::-1]

def run(Cd, chart, nt=61, ns=37, nx=33, par0=None, iters=40, umax=None, vmax=None, label='', N=2, full=True, xcap=None):
    tg, sg = nodes(nt), nodes(ns); xg = gauss(nx)
    if xcap is not None:
        xg = xg[np.abs(xg) <= xcap]
    F, U, V, X = S.approx_from_cheb(Cd, chart, tg, sg, xg, N)
    u = U[:, 0, 0]; v = V[0, :, 0]
    t0 = time.time()
    geo = LF.pointwise(F, U, V, X, N=N, full=full)
    Fs = S.seed(U, V, X, N)
    geos = LF.pointwise(Fs, U, V, X, N=N, full=full)
    Rs = Fs['R'].val; Rv = Fs['R'].deriv_value((0, 1, 0)); Ru = Fs['R'].deriv_value((1, 0, 0))
    print('%s geometry %.0f s; min R %.4f; max |Ric|/sqrt(K0) %.2e; max HS ratio approx/seed %.2f' %
          (label, time.time() - t0, F['R'].val.min(), (geo['ricN'] * F['R'].val.ravel() ** 4 / np.sqrt(72)).max(),
           (geo['HS'] / geos['HS']).max()), flush=True)
    iu = np.arange(len(u)) if umax is None else np.nonzero(u <= umax + 1e-9)[0]
    jv = np.arange(len(v)) if vmax is None else np.nonzero(v <= vmax + 1e-9)[0]
    res = {}
    if par0 is None:
        par0 = np.array([0.008, -0.015, 2.844, 2.153, -0.016, 0.033])
    for tag, g in (('approx', geo), ('seed', geos)):
        def sub(G):
            out = {}
            sh = G['shape']
            for k, val in G.items():
                if isinstance(val, np.ndarray) and val.shape[0] == np.prod(sh):
                    out[k] = val.reshape(sh + val.shape[1:])[np.ix_(iu, jv)].reshape((-1,) + val.shape[1:])
                else:
                    out[k] = val
            return out
        gs = sub(g)
        Us, Vs = U[np.ix_(iu, jv)], V[np.ix_(iu, jv)]
        Rss, Rvs, Rus = Rs[np.ix_(iu, jv)], Rv[np.ix_(iu, jv)], Ru[np.ix_(iu, jv)]
        p, f = D0.optimise(gs, Us, Vs, Rss, Rvs, Rus, u[iu], v[jv], par0=par0, iters=iters)
        A, B, a_o, a_i, ar = D0.solve(gs, Us, Vs, Rss, Rvs, Rus, p, u[iu], v[jv])
        out = dict(A=A, B=B, a_o=a_o, a_i=a_i, par=p)
        if full:
            Af, Bf, a_of, a_if, _ = D0.solve(gs, Us, Vs, Rss, Rvs, Rus, p, u[iu], v[jv], full=True)
            out.update(Af=Af, Bf=Bf, a_of=a_of, a_if=a_if)
        res[tag] = out
        print('%s %-6s u <= %s v <= %s: V: A = %.3f B = %.3f log10 F0^2 = %.2f%s' % (label, tag, umax, vmax, A, B,
              (A + B) / np.log(10) + np.log10(2),
              ('' if not full else ' | Sym2: A = %.3f B = %.3f log10 = %.2f' % (Af, Bf, (Af + Bf) / np.log(10) + np.log10(2)))), flush=True)
    return res, geo, geos, (u, v, U, V, X)
