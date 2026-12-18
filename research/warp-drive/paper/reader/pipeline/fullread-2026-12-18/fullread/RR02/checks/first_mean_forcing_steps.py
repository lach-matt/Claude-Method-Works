"""Intermediate values of the evaluation in the proof of the forcing of the first mean (chapter 8):
the four theta-means, X_t = 12 k^2 h^2 c s / r^3, the formula for (div_gamma w_dot)_t and V_t = 10 k^2 h^2 c s / r^3,
and a negative control (the total changes if the gauge term is dropped).
sympy, exact."""
import sympy as sp
t, th, kap = sp.symbols('t theta kappa', real=True)
H = sp.Function('H')(t)
c, s = sp.cos(t), sp.sin(t)
mean = lambda e: sp.simplify(sp.integrate(sp.expand(e), (th, 0, 2 * sp.pi)) / (2 * sp.pi))
Q1 = kap * H * (2 * c**2 * sp.cos(th) - s**2 * sp.sin(th))
Q2 = kap * H * (-c**2 * sp.cos(th) + 2 * s**2 * sp.sin(th))
P = Q1 + Q2
d = lambda e: sp.diff(e, th)
ok = True
def chk(name, got, want, control=False):
    global ok
    good = sp.simplify(got - want) == 0
    if control:
        ok &= not good
    else:
        ok &= good
    print('%-22s %-40s %s' % (name, sp.simplify(got), 'ok' if good else 'MISMATCH, stated ' + str(want)))
chk('<dP d_t P>', mean(d(P) * sp.diff(P, t)), -kap**2 * H**2 * c * s)
chk('<dQ1 d_t Q1>', mean(d(Q1) * sp.diff(Q1, t)), 2 * kap**2 * H**2 * c * s)
chk('<dQ2 d_t Q2>', mean(d(Q2) * sp.diff(Q2, t)), 2 * kap**2 * H**2 * c * s)
chk('<P dQ1>', mean(P * d(Q1)), -sp.Rational(3, 2) * kap**2 * H**2 * c**2 * s**2)
chk('<P dQ2>', mean(P * d(Q2)), sp.Rational(3, 2) * kap**2 * H**2 * c**2 * s**2)
# omega = -2P dt^2 + 2 c^2 Q1 dx1^2 + 2 s^2 Q2 dx2^2; gamma = diag(1, c^2, s^2)
gam = sp.diag(1, c**2, s**2)
om = sp.diag(-2 * P, 2 * c**2 * Q1, 2 * s**2 * Q2)
omd = om.applyfunc(d)
gi = gam.inv()
# X_t = r^-3 <omd . d_t om> (contraction by gamma)
Xt = mean(sum(gi[i, i] * gi[i, i] * omd[i, i] * sp.diff(om[i, i], t) for i in range(3)))
chk('r^3 X_t', Xt, 12 * kap**2 * H**2 * c * s)
# divergence on the unit S^3 of a diagonal tensor depending on t (and theta) only, computed from Christoffels
y = [t] + list(sp.symbols('y1 y2'))
Gm = [[[sum(gi[p, q] * (sp.diff(gam[b, q], y[a]) + sp.diff(gam[a, q], y[b]) - sp.diff(gam[a, b], y[q]))
            for q in range(3)) / 2 for b in range(3)] for a in range(3)] for p in range(3)]
def div(T, b):
    # (div T)_b = gamma^{ac} nabla_c T_ab
    tot = 0
    for a in range(3):
        for cc in range(3):
            if gi[a, cc] == 0:
                continue
            nab = sp.diff(T[a, b], y[cc]) - sum(Gm[p][cc][a] * T[p, b] + Gm[p][cc][b] * T[a, p] for p in range(3))
            tot += gi[a, cc] * nab
    return sp.simplify(tot)
divt = div(omd, 0)
stated = -2 * sp.diff(d(P), t) + (4 * s / c - 2 * c / s) * d(Q1) + (2 * s / c - 4 * c / s) * d(Q2)
chk('(div omd)_t', divt - stated, 0)
chk('(div omd)_x1', div(omd, 1), 0)
chk('(div omd)_x2', div(omd, 2), 0)
# V_t = r^-3 <omega_t^t (div omd)_t>, omega_t^t = -2P
Vt = mean(-2 * P * divt)
chk('r^3 V_t', Vt, 10 * kap**2 * H**2 * c * s)
tot = sp.simplify(-Xt / 4 - Vt / 2)
chk('r^3 <R1>_vt', tot, -8 * kap**2 * H**2 * c * s)
# negative controls
chk('control: no gauge', -Xt / 4, -8 * kap**2 * H**2 * c * s, control=True)
print('PASS (the control line is expected to MISMATCH)' if ok else 'FAIL')
