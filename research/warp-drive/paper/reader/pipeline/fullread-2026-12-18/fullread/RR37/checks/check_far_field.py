#!/usr/bin/env python3
"""Ch 47 (RR37): symbolic checks of the far-field formula, the horizon charges and the value -7/24.

Checks, with sympy, on the 5-dimensional Tangherlini metric with r_h^2 = m0:
  1. the T-chart: g = -f dT^2 - 2 dT dr, W* = r^-2 dT + dr/(r(r-r_h)), dpsi = dT + p(r) dr, p = 1 + m0/(r(r-r_h));
  2. Hodge box = d delta + delta d agrees with -nabla^a nabla_a on spherically symmetric 1-forms (Ricci flat);
  3. the formulas for phi = delta Y, q = r^3 (dY)_{Tr}, (box Y)_T, (box Y)_r;
  4. the formulas for phi and q of u_ex, and eq:hr-far (R_T, R_r and the (Pa) dpsi term);
  5. lem:hr-charges, and Q[W*] = 4 pi^2, Q[(d_v)^flat] = 4 pi^2 m0;
  6. (L_{W*} g)_{vr} = -2 r^-3 - f'/(r(r+r_h)) and its value -(7/24) r_h^-3 at r = 2 r_h.
Runs in a few seconds.  python3 check_far_field.py
"""
import sympy as sp

r, rh = sp.symbols('r r_h', positive=True)
m0 = rh**2
f = 1 - m0 / r**2
X1, th, ph = sp.symbols('chi theta phi', real=True)
ang = [X1, th, ph]
sqrt_gam = sp.sin(X1)**2 * sp.sin(th)
gam = sp.diag(1, sp.sin(X1)**2, sp.sin(X1)**2 * sp.sin(th)**2)


def metric(two_by_two, t):
    g = sp.zeros(5, 5)
    g[0:2, 0:2] = two_by_two
    for i in range(3):
        g[2 + i, 2 + i] = r**2 * gam[i, i]
    coords = [t, r] + ang
    sqrtg = r**3 * sqrt_gam  # |det| of the 2x2 block is 1 in both charts used
    return g, coords, sqrtg


def delta1(w, g, ginv, X, sqrtg):
    return sp.simplify(-sum(sp.diff(sqrtg * sum(ginv[m, n] * w[n] for n in range(5)), X[m]) for m in range(5)) / sqrtg)


def d1(w, X):
    return sp.Matrix(5, 5, lambda a, b: sp.diff(w[b], X[a]) - sp.diff(w[a], X[b]))


def delta2(F, g, ginv, X, sqrtg):
    Fup = ginv * F * ginv.T
    up = [-sum(sp.diff(sqrtg * Fup[m, l], X[m]) for m in range(5)) / sqrtg for l in range(5)]
    return [sp.simplify(sum(g[n, l] * up[l] for l in range(5))) for n in range(5)]


def hodge_box(w, g, X, sqrtg):
    ginv = g.inv()
    dl = delta1(w, g, ginv, X, sqrtg)
    dd = delta2(d1(w, X), g, ginv, X, sqrtg)
    return [sp.simplify(sp.diff(dl, X[n]) + dd[n]) for n in range(5)], dl


def christoffel(g, X):
    ginv = g.inv()
    return [[[sp.simplify(sum(ginv[a, d] * (sp.diff(g[d, b], X[c]) + sp.diff(g[d, c], X[b]) - sp.diff(g[b, c], X[d]))
                              for d in range(5)) / 2) for c in range(5)] for b in range(5)] for a in range(5)]


def rough_box(w, g, X):
    """-nabla^a nabla_a w_n."""
    G = christoffel(g, X)
    ginv = g.inv()
    nab = [[sp.diff(w[n], X[a]) - sum(G[k][a][n] * w[k] for k in range(5)) for n in range(5)] for a in range(5)]
    out = []
    for n in range(5):
        s = 0
        for a in range(5):
            for b in range(5):
                if ginv[a, b] == 0:
                    continue
                t = sp.diff(nab[b][n], X[a]) - sum(G[k][a][b] * nab[k][n] for k in range(5)) \
                    - sum(G[k][a][n] * nab[b][k] for k in range(5))
                s += ginv[a, b] * t
        out.append(sp.simplify(-s))
    return out


ok = True


def check(name, expr):
    global ok
    e = sp.simplify(expr)
    res = (e == 0)
    ok &= res
    print(('PASS ' if res else 'FAIL ') + name + ('' if res else '   residual: ' + str(e)))


# ---------------------------------------------------------------- 1. the T-chart
v, T = sp.symbols('v T', real=True)
Fp = -(r**2 + r * rh + rh**2) / (r * (r + rh))           # F' of dpsi = dv + F' dr
Wst_v = (r**-2, -1 / (r * (r + rh)))                       # W* in the ingoing chart
# dv = dT + 2 f^-1 dr on {r >= 2 R_T}
check('W*_r in T-chart = 1/(r(r-r_h))', Wst_v[1] + 2 / f * Wst_v[0] - 1 / (r * (r - rh)))
p = 1 + m0 / (r * (r - rh))
check('dpsi_r in T-chart = 1 + m0/(r(r-r_h))', Fp + 2 / f - p)
gT = sp.Matrix([[-f, -1], [-1, 0]])
g_in = sp.Matrix([[-f, 1], [1, 0]])
Jac = sp.Matrix([[1, 2 / f], [0, 1]])   # (dv, dr) in terms of (dT, dr): rows v, r ; columns T, r
check('g in T-chart', sp.simplify(Jac.T * g_in * Jac - gT).norm())
check('1 + f F\' = r_h^3/r^3', 1 + f * Fp - rh**3 / r**3)

# ---------------------------------------------------------------- 2.-3. box formulas in the T-chart
g5, X, sqrtg = metric(gT, T)
A = sp.Function('A')(T, r)
B = sp.Function('B')(T, r)
Y = [A, B, 0, 0, 0]
boxY, delY = hodge_box(Y, g5, X, sqrtg)
rb = rough_box(Y, g5, X)
for n in range(5):
    check(f'Hodge box = rough box, component {n}', boxY[n] - rb[n])
phi = sp.diff(B, T) + r**-3 * sp.diff(r**3 * (A - f * B), r)
q = r**3 * (sp.diff(B, T) - sp.diff(A, r))
check('phi = delta Y', delY - phi)
F = d1(Y, X)
check('q = r^3 (dY)_{Tr}', r**3 * F[0, 1] - q)
check('(box Y)_T', boxY[0] - (sp.diff(phi, T) + r**-3 * (f * sp.diff(q, r) - sp.diff(q, T))))
check('(box Y)_r', boxY[1] - (sp.diff(phi, r) + r**-3 * sp.diff(q, r)))
check('no angular components', sum(abs(boxY[k]) for k in (2, 3, 4)))

# ---------------------------------------------------------------- 4. u_ex and eq:hr-far
chi = sp.Function('chi')(T)
aa = sp.Function('aa')(T, r)
Aex = chi * r**-2 + aa
Bex = chi / (r * (r - rh)) + aa * p
Yex = [Aex, Bex, 0, 0, 0]
boxE, delE = hodge_box(Yex, g5, X, sqrtg)
chip = sp.diff(chi, T)
phi_txt = chip / (r * (r - rh)) + p * sp.diff(aa, T) - rh**3 * r**-3 * sp.diff(aa, r)
q_txt = 2 * chi + r**2 * chip / (r - rh) + r**3 * p * sp.diff(aa, T) - r**3 * sp.diff(aa, r)
check('phi of u_ex', delE - phi_txt)
check('q of u_ex', r**3 * d1(Yex, X)[0, 1] - q_txt)
a = chi * r**-2 + aa
Pa = 2 * sp.diff(a, T, r) - sp.diff(a, r, 2) - 3 / r * sp.diff(a, r) + 3 / r * sp.diff(a, T)
ar, arr, aT = sp.diff(aa, r), sp.diff(aa, r, 2), sp.diff(aa, T)
R_T = m0 * r**-2 * arr + 3 * m0 * r**-3 * ar - 2 * m0 * r**-3 * p * aT - 2 * m0 * r**-4 / (r - rh) * chip
R_r = (m0 * r**-2 * p * arr + 3 * m0 * (r**2 + r * rh - rh**2) * r**-4 / (r - rh) * ar
       - 2 * m0 * (2 * r - rh) * r**-2 / (r - rh)**2 * aT
       - rh * (3 * r**2 - 2 * r * rh + rh**2) * r**-4 / (r - rh)**2 * chip)
check('eq:hr-far, dT component', boxE[0] - (Pa * 1 + R_T))
check('eq:hr-far, dr component', boxE[1] - (Pa * p + R_r))
# leading terms of the chi' coefficients
print('   chi\' coefficient of R_T ~', sp.limit(-2 * m0 * r**-4 / (r - rh) * r**5, r, sp.oo), '* r^-5   (text: -2 m0)')
print('   chi\' coefficient of R_r ~', sp.limit(-rh * (3 * r**2 - 2 * r * rh + rh**2) * r**-4 / (r - rh)**2 * r**4, r, sp.oo),
      '* r^-4   (text: -3 r_h)')

# ---------------------------------------------------------------- 5. charges, ingoing chart
gi5, Xi, sqrtgi = metric(g_in, v)
ginvi = gi5.inv()


def Q(w):
    dl = delta1(w, gi5, ginvi, Xi, sqrtgi)
    Fv = d1(w, Xi)
    return sp.simplify((2 * sp.pi**2 * r**3 * (dl + Fv[0, 1])).subs(r, rh))


beta = sp.Function('beta')(v, r)
phif = sp.Function('phif')(v, r)
Wst = [Wst_v[0], Wst_v[1], 0, 0, 0]
dpsi = [1, Fp, 0, 0, 0]
check('Q[beta W*]', Q([beta * c for c in Wst]) - 4 * sp.pi**2 * (beta - rh * sp.diff(beta, r)).subs(r, rh))
check('Q[phi dpsi]', Q([phif * c for c in dpsi]) - (-4 * sp.pi**2 * rh**3 * sp.diff(phif, r)).subs(r, rh))
check('Q[W*] = 4 pi^2', Q(Wst) - 4 * sp.pi**2)
check('Q[(d_v)^flat] = 4 pi^2 m0', Q([-f, 1, 0, 0, 0]) - 4 * sp.pi**2 * m0)
for k_, (a_, b_) in enumerate(zip(dpsi[:2], (m0 * Wst[0] + f, m0 * Wst[1] - 1))):
    check(f'dpsi = m0 W* - (d_v)^flat, component {k_}', a_ - b_)

# ---------------------------------------------------------------- 6. (L_{W*} g)_{vr}
G = christoffel(gi5, Xi)
check('Gamma^v_{vr} = 0', G[0][0][1])
check('Gamma^r_{vr} = -f\'/2', G[1][0][1] + sp.diff(f, r) / 2)
LW = sp.diff(Wst[1], v) + sp.diff(Wst[0], r) - 2 * sum(G[k][0][1] * Wst[k] for k in range(5))
check('(L_W* g)_vr = -2 r^-3 - f\'/(r(r+r_h))', LW - (-2 * r**-3 - sp.diff(f, r) / (r * (r + rh))))
val = sp.simplify(LW.subs(r, 2 * rh) * rh**3)
print('   (L_W* g)_vr at r = 2 r_h, times r_h^3:', val, '  (text: -7/24 = -1/4 - 1/24)')
check('value -7/24', val + sp.Rational(7, 24))

print('ALL PASS' if ok else 'SOME CHECK FAILED')
