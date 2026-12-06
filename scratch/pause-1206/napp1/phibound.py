"""Rigorous bounds phi_k >= sup_[0,1] |Phi^(k)| for k <= 6, Phi(s) = e^{-1/s}/(e^{-1/s} + e^{-1/(1-s)}) (computed in ball
arithmetic).  By Phi(1 - s) = 1 - Phi(s) it suffices to take s in (0, 1/2].  On [delta, 1/2]: Taylor coefficients of
Phi at each covering interval by ball power-series arithmetic.  On (0, delta]: Cauchy's estimate on the disc
|z - s| <= s/2, on which Re(1/z) >= 2/(3s) and Re(1/(1-z)) <= 1/(1 - 3 delta/2), so
|Phi(z)| <= e^{-2/(3s)} / (e^{-1/(1-3delta/2)} - e^{-2/(3s)}) and |Phi^(k)(s)| <= k! (2/s)^k sup |Phi|."""
import math, flint
from flint import arb, arb_series, fmpq
flint.ctx.prec = 96
K = 6
flint.ctx.cap = K + 1
def phi_series(s):
    x = arb_series([s, 1])
    a = (-(1 / x)).exp(); b = (-(1 / (1 - x))).exp()
    return a / (a + b)
best = [0.0] * (K + 1)
n = 20000
delta = fmpq(1, 100)
for q in range(n):
    lo = delta + (fmpq(1, 2) - delta) * fmpq(q, n); hi = delta + (fmpq(1, 2) - delta) * fmpq(q + 1, n)
    s = arb(lo).union(arb(hi))
    S = phi_series(s)
    for k in range(K + 1):
        val = abs(S[k]) * math.factorial(k)
        best[k] = max(best[k], float(val.upper()))
d = 1 / 100
for k in range(K + 1):
    # Cauchy bound on (0, delta]: maximise over s in (0, d] the explicit expression; it increases in s here, take s = d
    s = d
    sup = math.exp(-2 / (3 * s)) / (math.exp(-1 / (1 - 1.5 * d)) - math.exp(-2 / (3 * s)))
    cb = math.factorial(k) * (2 / s) ** k * sup
    best[k] = max(best[k], cb)
for k in range(K + 1):
    print('sup |Phi^(%d)| <= %.4g' % (k, best[k] * (1 + 1e-9)))
