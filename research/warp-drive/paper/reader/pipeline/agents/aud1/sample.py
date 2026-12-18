"""RIG-AUD1: independent float search for max |R^| over D^kappa (grid by chebgrid3d, then SLSQP from the top cells)."""
import sys, json, time, numpy as np
from numpy.polynomial import chebyshev as Ch
from scipy.optimize import minimize
import indep as I, rfrm
seed, dom = int(sys.argv[1]), sys.argv[2]
US = -2.0 if dom == 'A' else -1.1; VS = 3.5; KP = 0.01
fl = I.Fields(seed)
def tau_ok(u, v):
    return (u + KP * (v - 0.5) <= US) & (v + KP * (u + 10) <= VS) & (u <= US) & (u >= -10) & (v >= 0.5) & (v <= VS)
def rgrid(u, v, x):
    """u (Nu,), v (Nv,), x (Nx,) -> |R^| on the tensor grid"""
    t, t1, t2 = I.chart_t(u); s, s1 = I.chart_s(v)
    Fd = {key: Ch.chebgrid3d(t, s, x, c) for key, c in fl.D.items()}
    T1 = t1[:, None, None]; T2 = t2[:, None, None]
    J = I.uvx_jets(Fd, T1, T2, s1)
    X = x[None, None, :]; U = u[:, None, None]
    P0 = (2 * (1 + X) * J['m0'] - (1 - X) * J['n0']) / 3
    Q0 = (2 * (1 - X) * J['n0'] - (1 + X) * J['m0']) / 3
    for nm, (a, b, c) in rfrm.EXPS.items():
        J[nm] = np.exp(a * J['W0'] + b * P0 + c * Q0)
    J['iR'] = 1 / J['R0']
    C = rfrm.comps(J, X, I.ArF)
    cc = (1 - 1 / U ** 2) / 2
    Ssum = 0
    for Ck, (w, o, mult) in zip(C, I.INFO):
        Ssum = Ssum + mult * cc ** w * (1 - X * X) ** o * Ck ** 2
    return np.sqrt(Ssum)
t0 = time.time()
tt = np.linspace(-1, I.chart_t(np.array(US))[0], 61)
xi = I.CH.xa + (tt + 1) * I.CH.h
u = -1 + I.CH.a * np.sinh(xi); u[0] = -10.0; u[-1] = US
v = np.linspace(0.5, VS, 31)
x = np.unique(np.clip(np.concatenate([np.cos(np.linspace(0, np.pi, 33)), [-1.0, 1.0]]), -1, 1))
best = []
for j0 in range(0, len(x), 3):
    xs = x[j0:j0 + 3]
    R = rgrid(u, v, xs)
    M = tau_ok(u[:, None], v[None, :])[:, :, None] & np.ones_like(R, bool)
    R = np.where(M, R, -1)
    for f in np.argsort(R.ravel())[-20:]:
        a, b, c = np.unravel_index(f, R.shape)
        best.append((float(R[a, b, c]), float(u[a]), float(v[b]), float(xs[c])))
print('global grid %d x %d x %d: max %.6f at u, v, x = %s  (%.0fs)' % (len(u), len(v), len(x), max(best)[0], max(best)[1:], time.time() - t0), flush=True)
# the face tau1 = u* (and tau2 <= v*), pointwise
V, X = np.meshgrid(np.linspace(0.5, VS, 121), np.unique(np.clip(np.concatenate([np.cos(np.linspace(0, np.pi, 65)), [-1.0, 1.0]]), -1, 1)), indexing='ij')
V, X = V.ravel(), X.ravel(); Uf = US - KP * (V - 0.5); ok = tau_ok(Uf, V)
V, X, Uf = V[ok], X[ok], Uf[ok]
Rf = np.concatenate([I.rnorm_uvx(fl, Uf[i:i + 500], V[i:i + 500], X[i:i + 500]) for i in range(0, len(V), 500)])
for f in np.argsort(Rf)[-40:]:
    best.append((float(Rf[f]), float(Uf[f]), float(V[f]), float(X[f])))
best.sort(reverse=True)
print('face grid %d points: max %.6f at %s  (%.0fs)' % (len(V), Rf.max(), best[0][1:], time.time() - t0), flush=True)
# local maximisation (SLSQP) with the D^kappa constraints
def f(z):
    return -float(I.rnorm_uvx(fl, z[0], z[1], z[2]))
cons = [{'type': 'ineq', 'fun': lambda z: US - (z[0] + KP * (z[1] - 0.5))},
        {'type': 'ineq', 'fun': lambda z: VS - (z[1] + KP * (z[0] + 10))}]
res = []
seen = []
for val, uu, vv, xx in best:
    if any(abs(uu - a) < 0.05 and abs(vv - b) < 0.05 and abs(xx - c) < 0.05 for a, b, c in seen):
        continue
    seen.append((uu, vv, xx))
    if len(seen) > 8: break
    r = minimize(f, [uu, vv, xx], method='SLSQP', bounds=[(-10, US), (0.5, VS), (-1, 1)], constraints=cons,
                 options={'ftol': 1e-14, 'maxiter': 300})
    z = r.x
    ok = bool(tau_ok(np.array(z[0]), np.array(z[1]))) and -1 <= z[2] <= 1
    res.append((float(-r.fun), list(map(float, z)), bool(ok), float(val)))
res.sort(reverse=True)
for r in res[:6]:
    print('  local max %.12f at u=%.10f v=%.10f x=%.10f  feasible=%s  (start %.6f)' % (r[0], *r[1], r[2], r[3]), flush=True)
json.dump({'grid_top': best[:20], 'local': res}, open('sample_%d%s.json' % (seed, dom), 'w'))
print('total %.1fs' % (time.time() - t0))
