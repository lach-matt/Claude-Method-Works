#!/usr/bin/env python3
"""RR19 check: the auxiliary claim (*) in the proof of prop:iv5-6-1 and the constants it feeds.

(*) u past timelike, G(u) <= -gamma|u|^2, gamma in (0,1], |v| <= m, X|u| >= 6 m max(1, Gamma/gamma),
    Gamma >= operator norm of G. Then G(Xu+v) <= -(gamma/4)|Xu+v|^2 and |Xu+v| >= (3/4) X|u|.
Part 1: the printed chain of inequalities, exactly (sympy, rationals), as a worst case over the box
        mu := m/q in [0, 1/6], nu := Gamma m/(gamma q) in [0, 1/6].
Part 2: random tests with random Lorentzian G (5x5), random u, v at the threshold (floats, orientation only).
Part 3: the numerical constants used in the four applications (|u|^2 <= 5/4 at T_0 = 1/2, gamma = 3/5, 1/2,
        the bound 3|alpha_K| + 1 on the added covectors).
"""
import random
import sympy as sp

ok = True
q, g, Gm = sp.symbols('q gamma Gamma', positive=True)
mu, nu = sp.symbols('mu nu', nonnegative=True)
# m = mu q, Gamma m = nu gamma q
m = mu * q
bound0 = -g * q**2 + 2 * (nu * g * q) * q + (nu * g * q) * m          # -gamma q^2 + 2 Gamma m q + Gamma m^2
bound1 = -g * q**2 + sp.Rational(9, 4) * (nu * g * q) * q             # -gamma q^2 + (9/4) Gamma m q
# step 1: 2 Gamma m q + Gamma m^2 <= (9/4) Gamma m q  iff m <= q/4 ; true for mu <= 1/6
step1 = sp.simplify(bound1 - bound0)          # = nu g q^2 (1/4 - mu)
print("bound1 - bound0 =", sp.factor(step1))
ok &= all(sp.factor(step1).subs({mu: x, nu: sp.Rational(1, 6), q: 1, g: 1}) >= 0
          for x in [0, sp.Rational(1, 12), sp.Rational(1, 6)])
# step 2: with nu <= 1/6, bound1 <= -(5/8) gamma q^2
worst = bound1.subs(nu, sp.Rational(1, 6))
print("bound1 at nu = 1/6:", sp.simplify(worst))
ok &= sp.simplify(worst + sp.Rational(5, 8) * g * q**2) == 0
# step 3: -(5/8) gamma q^2 <= -(gamma/4)(5q/4)^2
ok &= sp.Rational(5, 8) >= sp.Rational(1, 4) * sp.Rational(25, 16)
# lengths: q - m >= 5q/6 >= 3q/4 and q + m <= 7q/6 <= 5q/4
ok &= sp.Rational(5, 6) >= sp.Rational(3, 4) and sp.Rational(7, 6) <= sp.Rational(5, 4)
print("Part 1 (exact chain):", ok)

# Part 2: random Lorentzian G
random.seed(19)


def rand_lorentz(D=5):
    import numpy as np
    A = np.random.randn(D, D)
    Q, _ = np.linalg.qr(A)
    lam = np.abs(np.random.randn(D)) + 0.1
    lam[0] = -lam[0]
    return Q @ np.diag(lam) @ Q.T


try:
    import numpy as np
    np.random.seed(19)
    worst_len = 1e9
    for trial in range(20000):
        Gn = rand_lorentz()
        Gamma = np.max(np.abs(np.linalg.eigvalsh(Gn)))
        # a timelike u: eigenvector of the negative eigenvalue plus a small perturbation
        w, V = np.linalg.eigh(Gn)
        u = V[:, 0] + 0.3 * np.random.randn(5) * np.random.rand()
        Gu = u @ Gn @ u
        if Gu >= 0:
            continue
        gamma = min(1.0, -Gu / (u @ u))
        mm = np.random.rand() * 3
        v = np.random.randn(5)
        v *= mm / np.linalg.norm(v)
        X = 6 * mm * max(1, Gamma / gamma) / np.linalg.norm(u)
        y = X * u + v
        if not (y @ Gn @ y <= -(gamma / 4) * (y @ y) + 1e-9):
            ok = False
            print("violation", trial)
            break
        worst_len = min(worst_len, np.linalg.norm(y) / (X * np.linalg.norm(u)))
    print("Part 2 (random, 20000 trials): min |Xu+v|/(X|u|) =", round(worst_len, 4), ">= 0.75:", worst_len >= 0.75)
    ok &= worst_len >= 0.75
except ImportError:
    print("numpy absent; Part 2 skipped")

# Part 3: constants of the applications
T0 = sp.Rational(1, 2)
ok &= 1 + T0**2 <= sp.Rational(5, 4)                          # |u|^2 = 1 + tau^2 <= 5/4 on tau <= T_0
ok &= sp.Rational(3, 4) >= sp.Rational(3, 5) * sp.Rational(5, 4)   # G(u) <= -3/4 <= -(3/5)|u|^2
ok &= sp.Rational(3, 5) / 4 == sp.Rational(3, 20)
# w^2 r^-4 >= e^{-2 X tau} rho^{-2 alpha} >= e^{-X} rho^{-2alpha} on tau <= T_0 = 1/2
ok &= 2 * T0 <= 1
# added covector alpha_K (dr - r(dt+dr)/(t+r)) (+ dr): Euclidean norm <= (1 + sqrt2 r/(t+r))|alpha_K| + 1
ok &= (1 + sp.sqrt(2)) <= 3
print("Part 3 (constants):", ok)
print("ALL OK" if ok else "FAIL")
