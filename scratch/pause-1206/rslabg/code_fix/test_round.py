"""R-SLAB-G: the two rounding sites of integrals.py, original against fixed, held against exact rational arithmetic on
the same binary64 inputs.  A site is a bound only if its float result is >= the exact value of the expression it
stands for, for every input.  Stdlib + numpy; small."""
import math, sys
from fractions import Fraction as F
import numpy as np
rup = lambda x: np.nextafter(x, np.inf)
rng = np.random.default_rng(7)
N = 200000
mu = 10 ** rng.uniform(-6, -4, N); T = 10 ** rng.uniform(-2, 6, N); t31 = 10 ** rng.uniform(-3, 5, N)
UM = np.exp(rng.choice(np.linspace(math.log(0.1), math.log(1e5), 49), N)); l2 = 10 ** rng.uniform(-2, 3, N)
a = rup(t31 / UM); b = rup(l2 ** 2)                       # both rounded up in the original too
orig = rup(mu * T + a * b)                                  # integrals.py:276 (0111cec2)
fixd = rup(rup(mu * T) + rup(a * b))                        # code_fix
bad_o = bad_f = 0
for i in range(N):
    ex = F(float(mu[i])) * F(float(T[i])) + F(float(a[i])) * F(float(b[i]))
    bad_o += F(float(orig[i])) < ex; bad_f += F(float(fixd[i])) < ex
print('circ_sq (276): inputs %d, original below exact %d, fixed below exact %d' % (N, bad_o, bad_f))
U = np.exp(rng.choice(np.linspace(math.log(10 ** -2), math.log(10 ** 5), 97), N)); m = 10 ** rng.uniform(-3, 5, N)
fs = rng.integers(1, 3, N)
bo = bf = 0
for i in range(N):
    num = 2.0 if fs[i] == 1 else 1.0
    c1o = num / U[i]; c1f = rup(num / U[i])                 # integrals.py:502 original, fixed
    qo = rup(rup(c1o * m[i]) / 2.0); qf = rup(rup(c1f * m[i]) / 2.0)
    ex = F(num) / F(float(U[i])) * F(float(m[i])) / 2
    bo += F(float(qo)) < ex; bf += F(float(qf)) < ex
print('q = c1 t31 / 2 (502): inputs %d, original below exact %d, fixed below exact %d' % (N, bo, bf))
# integrals.py:504: Yp = rup(c7 rup(sqrt(q) sig)), original sqrt to nearest inside the product, fixed rup(sqrt(q))
q = 10 ** rng.uniform(-6, 8, N); sg = 10 ** rng.uniform(-3, 3, N)
po = rup(np.sqrt(q) * sg); pf = rup(rup(np.sqrt(q)) * sg)
so_ = sf_ = 0
for i in range(N):
    # exact: sqrt(q) sg <= p  iff  q sg^2 <= p^2 (all positive), in exact rationals
    lhs = F(float(q[i])) * F(float(sg[i])) ** 2
    so_ += F(float(po[i])) ** 2 < lhs; sf_ += F(float(pf[i])) ** 2 < lhs
print('sqrt(q) sig (504): inputs %d, original below exact %d, fixed below exact %d' % (N, so_, sf_))
sys.exit(1 if (bad_f or bf or sf_) else 0)
