"""Chapter 7 (data): exact checks of the stated formulas. sympy, exact; negative controls must be detected.
Usage: python3 ch7_checks.py"""
import sympy as sp

ok_all = True


def check(name, expr, want_zero=True):
    global ok_all
    e = sp.simplify(sp.powsimp(sp.expand(expr), force=True))
    good = (e == 0) if want_zero else (e != 0)
    ok_all &= bool(good)
    print(('ok      ' if good else 'MISMATCH') + '  ' + name + ('' if good else '   residual: ' + str(e)))


r, mu = sp.symbols('r mu', positive=True)

# ---- line 79-82: the coefficients of y_s = d_tau g_(s tau) in D_s, 5 dimensions (tau, x1..x4)
n = 5
gi = sp.Matrix(n, n, lambda i, j: sp.Symbol('g%d%d' % (min(i, j), max(i, j))))  # inverse metric, symmetric
y = sp.symbols('y0:5')
# D_s = g^(ab)(d_a g_(sb) - 1/2 d_s g_(ab)) + ...; keep only d_tau g_(s tau) = y_s (index 0 is tau)
dg = {}  # dg[(a, s, b)] = d_a g_(sb), only the y-terms


def d(a, s, b):
    if a != 0:
        return 0
    if b == 0:
        return y[s]
    if s == 0:
        return y[b]
    return 0


Dy = [sum(gi[a, b] * (d(a, s, b) - sp.Rational(1, 2) * d(s, a, b)) for a in range(n) for b in range(n))
      for s in range(n)]
Cm = sp.Matrix(n, n, lambda s, k: sp.diff(Dy[s], y[k]))
check('D_tau = (1/2) g^(tau tau) y_tau', Dy[0] - gi[0, 0] * y[0] / 2)
check('D_j = g^(tau tau) y_j', sum((Dy[j] - gi[0, 0] * y[j])**2 for j in range(1, n)))
check('det = (1/2) (g^(tau tau))^5', Cm.det() - gi[0, 0]**5 / 2)
gtt = -1 - mu / r**2  # g0^(tau tau) from g0^-1 = eta^-1 - (mu/r^2) L0 L0, L0 = d_tau - xhat.d_x
check('g0^(tau tau) = -(r^2 + mu)/r^2', gtt + (r**2 + mu) / r**2)
check('det at g0 = -(r^2 + mu)^5/(2 r^10)', gtt**5 / 2 + (r**2 + mu)**5 / (2 * r**10))

# ---- lem:constraints-evolution, data of g0: gamma = (1 + mu/r^2) dr^2 + r^2 dOmega^2
grr_up = 1 / (1 + mu / r**2)
check('gamma^(rr) = r^2/(r^2 + mu)', grr_up - r**2 / (r**2 + mu))
e_r = sp.sqrt(grr_up)  # unit normal e_r = gamma_rr^(-1/2) d_r
H = e_r * sp.diff(sp.log(r**3), r)  # mean curvature of the round S^3 of radius r
check('H = 3/(r^2 + mu)^(1/2)', H - 3 / sp.sqrt(r**2 + mu))
check('p = (gamma^(rr))^(3/2) H = 3 r^3/(r^2 + mu)^2', grr_up**sp.Rational(3, 2) * H - 3 * r**3 / (r**2 + mu)**2)

# ---- the symmetric class
A0 = sp.diag(6, -2 * r**2 / (r**2 + mu))
Ath = sp.Matrix([[0, -2 / r**2], [4, 0]])
S = sp.diag(1, -1 / (2 * r**2))
check('S A0 = diag(6, 1/(r^2 + mu))', sp.Matrix(S * A0 - sp.diag(6, 1 / (r**2 + mu))).norm()**2)
check('S A^theta = [[0, -2/r^2], [-2/r^2, 0]]', sp.Matrix(S * Ath - sp.Matrix([[0, -2 / r**2], [-2 / r**2, 0]])).norm()**2)
cc = sp.Symbol('c')
detc = sp.expand((Ath - cc * A0).det())
check('det(A^theta - c A0) = -12 c^2 r^2/(r^2 + mu) + 8/r^2', detc - (-12 * cc**2 * r**2 / (r**2 + mu) + 8 / r**2))
sol = sp.solve(detc, cc**2) if False else sp.solve(detc.subs(cc**2, sp.Symbol('C2')), sp.Symbol('C2'))
check('c^2 = 2 (r^2 + mu)/(3 r^4)', sol[0] - 2 * (r**2 + mu) / (3 * r**4))
check('control: c^2 = 2 (r^2 + mu)/(2 r^4) is detected', sol[0] - 2 * (r**2 + mu) / (2 * r**4), want_zero=False)

# ---- uniqueness of the symmetrizer where gamma_rA = 0 (frame orthonormal for Pi), 4x4
gU = sp.Symbol('gU', positive=True)
A0f = sp.diag(6, -2 * gU, -2 * gU, -2 * gU)
AC = []
for C in range(3):
    M = sp.zeros(4, 4)
    M[0, 1 + C] = -2
    M[1 + C, 0] = 4
    AC.append(M)
Sv = sp.Matrix(4, 4, lambda i, j: sp.Symbol('S%d%d' % (i, j)))
eqs = []
for M in [A0f] + AC:
    P = Sv * M
    eqs += [P[i, j] - P[j, i] for i in range(4) for j in range(i + 1, 4)]
sol = sp.solve(eqs, list(Sv), dict=True)[0]
Sgen = Sv.subs(sol)
free = sorted(Sgen.free_symbols - {gU}, key=str)
print(('ok      ' if len(free) == 1 else 'MISMATCH') + '  symmetrizers where gamma_rA = 0 form a space of dimension '
      + str(len(free)))
ok_all &= len(free) == 1
s0 = Sgen[0, 0]  # the generator's free parameter, s
check('its generator is s diag(1, -1/2, -1/2, -1/2)', (Sgen - s0 * sp.diag(1, -sp.Rational(1, 2), -sp.Rational(1, 2),
                                                                                 -sp.Rational(1, 2))).norm()**2)
check('and s A0 is s diag(6, gU, gU, gU) > 0 for s > 0', (Sgen * A0f - s0 * sp.diag(6, gU, gU, gU)).norm()**2)

# ---- line 333: |d_theta W|^2 is a positive multiple of c^4 sin^2 + s^4 cos^2 + c^2 s^2 sin cos
c2, s2, th = sp.symbols('c2 s2 theta', positive=True)
Gp, Fp = -sp.sin(th), sp.cos(th)  # d_theta of (cos, sin) up to the common factor lam A env h
p1p = (2 * c2 * Gp - s2 * Fp) / 3
p2p = (2 * s2 * Fp - c2 * Gp) / 3
check('p1\'^2 + p1\' p2\' + p2\'^2 = (1/3)(c^4 sin^2 + s^4 cos^2 + c^2 s^2 sin cos)',
      p1p**2 + p1p * p2p + p2p**2 - (c2**2 * sp.sin(th)**2 + s2**2 * sp.cos(th)**2
                                     + c2 * s2 * sp.sin(th) * sp.cos(th)) / 3)
check('control: with -c^2 s^2 sin cos it is detected',
      p1p**2 + p1p * p2p + p2p**2 - (c2**2 * sp.sin(th)**2 + s2**2 * sp.cos(th)**2
                                     - c2 * s2 * sp.sin(th) * sp.cos(th)) / 3, want_zero=False)
# not a multiple of sin^2 + cos^2: would need c^4 = s^4 and c^2 s^2 = 0 with c^2 + s^2 = 1
print(('ok      ' if not sp.solve([c2**2 - s2**2, c2 * s2, c2 + s2 - 1], [c2, s2], dict=True) else 'MISMATCH')
      + '  the form is never a multiple of sin^2 + cos^2')

print('PASS' if ok_all else 'FAIL')
