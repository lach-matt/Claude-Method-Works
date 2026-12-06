"""time the axis-regular residual kernel per node in double, double-double (numpy) and arb (python-flint); accuracy of
double-double against 60-digit mpmath at one point (computed)"""
import time, numpy as np, mpmath as mp
from dd import DD
from regform import regular_components
import flint
FN = ('R', 'm', 'n', 'W', 's'); D2 = ('', 'u', 'v', 'x', 'uu', 'uv', 'vv', 'ux', 'vx', 'xx')
rng = np.random.default_rng(0)
n = 20000
base = {'R': 3.0, 'W': -0.4}
J = {k: {d: rng.uniform(-0.1, 0.1, n) + (base.get(k, 0) if d == '' else 0) for d in D2} for k in FN}
X = rng.uniform(-1, 1, n)
S = ((1 + X) * J['m'][''] + (1 - X) * J['n']['']) / 3
t0 = time.time(); f = regular_components(X, J, np.exp(S), np.exp(2 * J['W']['']), one=1.0); t1 = time.time()
print('double (numpy, %d nodes): %.2f us/node' % (n, (t1 - t0) / n * 1e6))
Jd = {k: {d: DD(J[k][d]) for d in D2} for k in FN}
Xd = DD(X); Sd = ((1 + Xd) * Jd['m'][''] + (1 - Xd) * Jd['n']['']) / 3
t0 = time.time(); fd = regular_components(Xd, Jd, Sd.exp(), (Jd['W'][''] * 2.0).exp(), one=1.0); t1 = time.time()
print('double-double (numpy, %d nodes): %.2f us/node' % (n, (t1 - t0) / n * 1e6))
# accuracy at node 0 against mpmath
mp.mp.dps = 60
Jm = {k: {d: mp.mpf(float(J[k][d][0])) for d in D2} for k in FN}
xm = mp.mpf(float(X[0])); Sm = ((1 + xm) * Jm['m'][''] + (1 - xm) * Jm['n']['']) / 3
fm = regular_components(xm, Jm, mp.e ** Sm, mp.e ** (2 * Jm['W']['']), one=mp.mpf(1))
err = max(abs((mp.mpf(float(fd[ab].hi[0])) + mp.mpf(float(fd[ab].lo[0]))) - fm[ab]) / max(abs(fm[ab]), 1e-30) for ab in fm)
errd = max(abs(mp.mpf(float(f[ab][0])) - fm[ab]) / max(abs(fm[ab]), 1e-30) for ab in fm)
print('relative error at a node: double %.1e, double-double %.1e' % (errd, err))
# arb
flint.ctx.prec = 192
m = 300
Ja = {k: {d: [flint.arb(float(J[k][d][i])) for i in range(m)] for d in D2} for k in FN}
t0 = time.time()
for i in range(m):
    Ji = {k: {d: Ja[k][d][i] for d in D2} for k in FN}
    xi = flint.arb(float(X[i])); Si = ((1 + xi) * Ji['m'][''] + (1 - xi) * Ji['n']['']) / 3
    fa = regular_components(xi, Ji, Si.exp(), (2 * Ji['W']['']).exp(), one=flint.arb(1))
t1 = time.time()
print('arb 192-bit (python-flint, scalar loop): %.0f us/node' % ((t1 - t0) / m * 1e6))
