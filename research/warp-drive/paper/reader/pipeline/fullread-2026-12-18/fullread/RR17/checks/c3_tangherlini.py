#!/usr/bin/env python3
"""RR17 check c3: Tangherlini (and Schwarzschild) computations of the chapter on the gauge potential operator.

Independent direct computation with sympy, in coordinates, of
  * prop np-10-29 (i)/(iv): the 1-form □^Υ(t_* ω_s0), ω_s0 = -f dt, on 5D Tangherlini (trace weight 2/3)
    and on 4D Schwarzschild (trace weight 1), with E^Υ h = -γ(2 ι_{g^{-1}c} h - w(1-e) c tr h), c = r^{-1} dt;
  * eq s13-chris (ingoing chart), the form W*, δW* = 0, dW* = 2 r^{-3} dt∧dr, □W* = 0,
    the pairings of lem iii-d1-3-1 and prop np-10-15 (v), and E_H G = 2 ι_{c#};
  * prop np-10-15 (ii): the mode equations for A S dt, B S dr + C d_S S, V Y (l = 1, 2), the identity used in
    the proof and the determinant;
  * prop np-10-15 (vi): [□, t_*] W* = -r^{-3} dt + O(r^{-4}) in the static chart.
Conventions (as in the chapter): δ = -div, δ* = symmetrised ∇, G h = h - ½ g tr h, □ = dδ + δd.
Runs in about a minute.
"""
import sympy as sp

OK = True


def check(name, cond):
    global OK
    print(("ok   " if cond else "FAIL ") + name)
    OK = OK and bool(cond)


def iszero(x):
    """Exact simplification, with trigonometric expansion; a vector or matrix is zero if every entry is."""
    if hasattr(x, 'shape'):
        return all(iszero(y) for y in x)
    y = sp.simplify(x)
    if y == 0:
        return True
    return sp.simplify(sp.expand_trig(sp.expand(sp.together(y)))) == 0 or sp.simplify(y.rewrite(sp.cos)) == 0


def christoffel(g, X):
    n = len(X)
    gi = sp.simplify(g.inv())
    G = [[[0] * n for _ in range(n)] for _ in range(n)]
    for k in range(n):
        for i in range(n):
            for j in range(n):
                G[k][i][j] = sp.simplify(sum(gi[k, l] * (sp.diff(g[l, i], X[j]) + sp.diff(g[l, j], X[i])
                                                         - sp.diff(g[i, j], X[l])) for l in range(n)) / 2)
    return gi, G


class Geo:
    def __init__(self, g, X):
        self.g, self.X = g, X
        self.n = len(X)
        self.gi, self.G = christoffel(g, X)
        self.sqrtg = sp.sqrt(sp.factor(-g.det()))

    def nabla1(self, u):  # (∇u)_{ij} = ∇_i u_j
        n, X, G = self.n, self.X, self.G
        return sp.Matrix(n, n, lambda i, j: sp.diff(u[j], X[i]) - sum(G[k][i][j] * u[k] for k in range(n)))

    def dstar(self, u):
        N = self.nabla1(u)
        return (N + N.T) / 2

    def div2(self, h):  # (δh)_j = - g^{ik} ∇_k h_{ij}
        n, X, G, gi = self.n, self.X, self.G, self.gi
        out = []
        for j in range(n):
            s = 0
            for i in range(n):
                for k in range(n):
                    if gi[i, k] == 0:
                        continue
                    nab = (sp.diff(h[i, j], X[k]) - sum(G[l][k][i] * h[l, j] for l in range(n))
                           - sum(G[l][k][j] * h[i, l] for l in range(n)))
                    s += gi[i, k] * nab
            out.append(-s)
        return sp.Matrix(out)

    def tr(self, h):
        return sum(self.gi[i, j] * h[i, j] for i in range(self.n) for j in range(self.n))

    def Gop(self, h):
        return h - self.g * self.tr(h) / 2

    def sharp(self, c):
        return self.gi * c

    def iota(self, V, h):
        return sp.Matrix([sum(V[i] * h[i, j] for i in range(self.n)) for j in range(self.n)])

    def delta1(self, u):  # δu = -∇^i u_i
        n, X = self.n, self.X
        return -sum(sp.diff(self.sqrtg * sum(self.gi[i, j] * u[j] for j in range(n)), X[i]) for i in range(n)) / self.sqrtg

    def d0(self, phi):
        return sp.Matrix([sp.diff(phi, x) for x in self.X])

    def d1(self, u):
        n, X = self.n, self.X
        return sp.Matrix(n, n, lambda i, j: sp.diff(u[j], X[i]) - sp.diff(u[i], X[j]))

    def hodge_box(self, u):
        return self.d0(self.delta1(u)) + self.div2(self.d1(u))

    def box0(self, phi):  # scalar □_0 = δd = -∇^μ∇_μ
        n, X = self.n, self.X
        return -sum(sp.diff(self.sqrtg * sum(self.gi[i, j] * sp.diff(phi, X[j]) for j in range(n)), X[i])
                    for i in range(n)) / self.sqrtg


t, r, v, a, b, c = sp.symbols('t r v a b c')
m0, M, gam, e, rh = sp.symbols('m_0 M gamma e r_h', positive=True)
rho = sp.Symbol('rho', positive=True)
Rst = sp.Function('R')  # tortoise coordinate r_*(r)


def static_metric(nu, f):
    if nu == 3:
        X = [t, r, a, b, c]
        g = sp.diag(-f, 1 / f, r**2, r**2 * sp.sin(a)**2, r**2 * sp.sin(a)**2 * sp.sin(b)**2)
    else:
        X = [t, r, a, b]
        g = sp.diag(-f, 1 / f, r**2, r**2 * sp.sin(a)**2)
    return Geo(g, X)


def E_ups(geo, h, cform, w):
    trh = geo.tr(h)
    return -gam * (2 * geo.iota(geo.sharp(cform), h) - w * (1 - e) * cform * trh)


def box_ups(geo, u, cform, w):
    h = geo.dstar(u)
    Gh = geo.Gop(h)
    return 2 * (geo.div2(Gh) + E_ups(geo, Gh, cform, w))


def subs_tortoise(expr, f):
    expr = expr.subs(sp.Derivative(Rst(r), (r, 2)), sp.diff(1 / f, r))
    expr = expr.subs(sp.Derivative(Rst(r), r), 1 / f)
    return sp.simplify(expr)


print("== prop np-10-29 (i): Tangherlini, trace weight 2/3 ==")
f5 = 1 - m0 / r**2
geo5 = static_metric(3, f5)
n5 = 5
cform5 = sp.Matrix([1 / r, 0, 0, 0, 0])
ts = t - Rst(r)
u = ts * sp.Matrix([-f5, 0, 0, 0, 0])
res = box_ups(geo5, u, cform5, sp.Rational(2, 3))
res = sp.Matrix([subs_tortoise(x, f5) for x in res])
fp5 = sp.diff(f5, r)
claim = sp.Matrix([-(fp5 + 3 * f5 / r + 2 * (2 - e) * gam / r), (fp5 + 2 * gam / r) / f5, 0, 0, 0])
check("box^Y(t_* w_s0) = (-(f'+3f/r+2(2-e)γ/r), f^{-1}(f'+2γ/r)) on (dt, dr), angular 0",
      iszero(res - claim))
check("result is stationary (no t)", all(sp.diff(x, t) == 0 for x in res))
# E G h = -γ(2 ι h - e c tr h) at weight 2/3 (lem iii-b-6-2 form)
H = sp.Matrix(5, 5, lambda i, j: sp.Symbol('h%d%d' % (min(i, j), max(i, j))))
lhs = E_ups(geo5, geo5.Gop(H), cform5, sp.Rational(2, 3))
rhs = -gam * (2 * geo5.iota(geo5.sharp(cform5), H) - e * cform5 * geo5.tr(H))
check("E G h = -γ(2 ι_{g^-1 c} h - e c tr h) at weight 2/3, nu = 3", sp.simplify(lhs - rhs) == sp.zeros(5, 1))
# series in rho
dtc = sp.simplify(res[0].subs(r, 1 / rho))
drc = sp.simplify(res[1].subs(r, 1 / rho))
check("dt component = (2eγ-4γ-3)ρ + m_0ρ^3 exactly", sp.simplify(dtc - ((2 * e * gam - 4 * gam - 3) * rho + m0 * rho**3)) == 0)
ser = sp.series(drc, rho, 0, 5).removeO()
check("dr component = 2γρ + 2m_0(γ+1)ρ^3 + O(ρ^5), no ρ^2, ρ^4 term",
      sp.expand(ser - (2 * gam * rho + 2 * m0 * (gam + 1) * rho**3)) == 0)

print("== prop np-10-29 (iv): Schwarzschild, trace weight 1 ==")
f4 = 1 - 2 * M / r
geo4 = static_metric(2, f4)
cform4 = sp.Matrix([1 / r, 0, 0, 0])
u4 = ts * sp.Matrix([-f4, 0, 0, 0])
res4 = box_ups(geo4, u4, cform4, sp.Integer(1))
res4 = sp.Matrix([subs_tortoise(x, f4) for x in res4])
fp4 = sp.diff(f4, r)
claim4 = sp.Matrix([-(fp4 + 2 * f4 / r + 2 * (2 - e) * gam / r), (fp4 + 2 * gam / r) / f4, 0, 0])
check("Schwarzschild: same formula at nu = 2", iszero(res4 - claim4))
d4t = sp.expand(sp.simplify(res4[0].subs(r, 1 / rho)))
d4r = sp.series(sp.simplify(res4[1].subs(r, 1 / rho)), rho, 0, 3).removeO()
check("dt: (2eγ-4γ-2)ρ + 2Mρ^2", sp.simplify(d4t - ((2 * e * gam - 4 * gam - 2) * rho + 2 * M * rho**2)) == 0)
check("dr: 2γρ + 2M(2γ+1)ρ^2 + O(ρ^3)", sp.expand(d4r - (2 * gam * rho + 2 * M * (2 * gam + 1) * rho**2)) == 0)

print("== ingoing chart, W*, pairings ==")
fh = 1 - rh**2 / r**2  # m_0 = r_h^2
Xi = [v, r, a, b, c]
gin = sp.Matrix([[-fh, 1, 0, 0, 0], [1, 0, 0, 0, 0], [0, 0, r**2, 0, 0], [0, 0, 0, r**2 * sp.sin(a)**2, 0],
                 [0, 0, 0, 0, r**2 * sp.sin(a)**2 * sp.sin(b)**2]])
gi = Geo(gin, Xi)
G = gi.G
fp = sp.diff(fh, r)
check("Γ^v_vv = f'/2", sp.simplify(G[0][0][0] - fp / 2) == 0)
check("Γ^r_vv = f f'/2", sp.simplify(G[1][0][0] - fh * fp / 2) == 0)
check("Γ^r_vr = -f'/2", sp.simplify(G[1][0][1] + fp / 2) == 0)
check("Γ^v_vr = 0", sp.simplify(G[0][0][1]) == 0)
check("Γ^λ_va = 0", all(sp.simplify(G[l][0][k]) == 0 for l in range(5) for k in (2, 3, 4)))
check("f'(r_h) = 2/r_h", sp.simplify(fp.subs(r, rh) - 2 / rh) == 0)
check("|g| = r^6 sin^4 a sin^2 b (so |dg| = r^3|dv dr dg_S|)", sp.simplify(gi.sqrtg**2 - r**6 * sp.sin(a)**4 * sp.sin(b)**2) == 0)
W = sp.Matrix([r**-2, -1 / (r * (r + rh)), 0, 0, 0])
# agreement with r^-2 dt + r_h r^-3 f^-1 dr, dt = dv - f^-1 dr
Wst = sp.Matrix([r**-2, -r**-2 / fh + rh * r**-3 / fh, 0, 0, 0])
check("the two forms of W* agree (eq iii-d1-2-1)", sp.simplify(W - Wst) == sp.zeros(5, 1))
check("δW* = 0", sp.simplify(gi.delta1(W)) == 0)
dW = gi.d1(W)
check("dW* = 2 r^-3 dt∧dr (= 2r^-3 dv∧dr)", sp.simplify(dW[0, 1] - 2 * r**-3) == 0 and
      sp.simplify(dW - sp.Matrix(5, 5, lambda i, j: (2 * r**-3 if (i, j) == (0, 1) else
                                                       (-2 * r**-3 if (i, j) == (1, 0) else 0)))) == sp.zeros(5, 5))
bW = sp.simplify(gi.hodge_box(W))
check("□W* = 0 (Hodge)", bW == sp.zeros(5, 1))
bW2 = sp.simplify(2 * gi.div2(gi.Gop(gi.dstar(W))))
check("2δGδ*W* = 0 (Ricci flat)", bW2 == sp.zeros(5, 1))
NW = gi.nabla1(W)
check("(∇_r W*)_v = -2r^-3 - f'/(2r(r+r_h))", sp.simplify(NW[1, 0] - (-2 * r**-3 - fp / (2 * r * (r + rh)))) == 0)
check("(∇_r W*)_v(r_h) = -5/(2 r_h^3)", sp.simplify(NW[1, 0].subs(r, rh) + sp.Rational(5, 2) / rh**3) == 0)
check("(∇_v W*)_r(r_h) = -1/(2 r_h^3)", sp.simplify(NW[0, 1].subs(r, rh) + sp.Rational(1, 2) / rh**3) == 0)
DW = gi.dstar(W)
check("(δ*W*)_vv(r_h) = -r_h^-3", sp.simplify(DW[0, 0].subs(r, rh) + rh**-3) == 0)
check("(δ*W*)_rv(r_h) = -3/(2 r_h^3)", sp.simplify(DW[1, 0].subs(r, rh) + sp.Rational(3, 2) / rh**3) == 0)
check("□_0 v = -3/r", sp.simplify(gi.box0(v) + 3 / r) == 0)
comm = sp.simplify(gi.hodge_box(v * W) - v * gi.hodge_box(W))
check("([□, v]W*)_v(r_h) = 2/r_h^3", sp.simplify(comm[0].subs(r, rh) - 2 / rh**3) == 0)
area = sp.integrate(sp.integrate(sp.integrate(sp.sin(a)**2 * sp.sin(b), (a, 0, sp.pi)), (b, 0, sp.pi)), (c, 0, 2 * sp.pi))
check("|S^3| = 2π^2", sp.simplify(area - 2 * sp.pi**2) == 0)
ell = lambda val: rh**3 * area * val  # ℓ of a stationary, rotation invariant form with given v-component at r_h
check("ℓ([□, v]W*) = 4π^2", sp.simplify(ell(comm[0].subs(r, rh)) - 4 * sp.pi**2) == 0)
# E_H G = 2 ι_{c#} at weight 2/3, with E_H h = 2 ι_{c#} h - (2/3) c tr h
cv, cr = sp.symbols('c_v c_r')
cH = sp.Matrix([cv, cr, 0, 0, 0])


def E_H(h):
    return 2 * gi.iota(gi.sharp(cH), h) - sp.Rational(2, 3) * cH * gi.tr(h)


Hs = sp.Matrix(5, 5, lambda i, j: sp.Symbol('k%d%d' % (min(i, j), max(i, j))))
check("E_H G h = 2 ι_{c#} h (eq iii-d1-1-2)", sp.simplify(E_H(gi.Gop(Hs)) - 2 * gi.iota(gi.sharp(cH), Hs)) == sp.zeros(5, 1))
val = sp.simplify((2 * E_H(gi.Gop(DW)))[0].subs(r, rh))
check("(2E_H G δ*W*)_v(r_h) = -(6c_v + 4c_r) r_h^-3", sp.simplify(val + (6 * cv + 4 * cr) / rh**3) == 0)
check("ℓ(2E_H G δ*W*) = -12π^2 c_v - 8π^2 c_r", sp.simplify(ell(val) + 12 * sp.pi**2 * cv + 8 * sp.pi**2 * cr) == 0)
check("c_H = -½ dr gives 4π^2", sp.simplify(ell(val).subs({cv: 0, cr: -sp.Rational(1, 2)}) - 4 * sp.pi**2) == 0)
# lem iii-d1-3-1 (2): c# = -½ ∇r at r_h
cdr = sp.Matrix([0, -sp.Rational(1, 2), 0, 0, 0])
check("c# = -½ ∂_v at r_h for c = -½ dr", sp.simplify((gi.sharp(cdr)).subs(r, rh) - sp.Matrix([-sp.Rational(1, 2), 0, 0, 0, 0])) == sp.zeros(5, 1))
# ℓ(ζ_1 dt_*) = 2π^2 r_h^3: v-component of dt_* is 1
check("ℓ(ζ_1 dt_*) = 2π^2 r_h^3", sp.simplify(ell(1) - 2 * sp.pi**2 * rh**3) == 0)
# □_0 H(r - r_h): r^3 g^{rr} = r^3 f vanishes at r_h
check("r^3 g^{rr} vanishes at r_h", sp.simplify((r**3 * gi.gi[1, 1]).subs(r, rh)) == 0)

print("== prop np-10-15 (ii): mode equations at σ = 0 ==")
A_, B_, C_, V_ = [sp.Function(nm)(r) for nm in ('A', 'B', 'C', 'V')]
for l in (1, 2):
    kap = l * (l + 2)
    S = sp.sin((l + 1) * a) / sp.sin(a)  # zonal harmonic of degree l on S^3
    check("l=%d: S is a degree-%d harmonic (Δ_S S = -κ S)" % (l, l),
          sp.simplify(sp.diff(sp.sin(a)**2 * sp.diff(S, a), a) / sp.sin(a)**2 + kap * S) == 0)
    # dt part
    u = sp.Matrix([A_ * S, 0, 0, 0, 0])
    bx = sp.simplify(geo5.hodge_box(u))
    claim = (-f5 * r**-3 * sp.diff(r**3 * sp.diff(A_, r), r) + kap * r**-2 * A_) * S
    check("l=%d: □(A S dt) = (-f r^-3 (r^3 A')' + κ r^-2 A) S dt" % l,
          sp.simplify(bx[0] - claim) == 0 and all(sp.simplify(x) == 0 for x in bx[1:]))
    # scalar spatial part
    u = sp.Matrix([0, B_ * S, C_ * sp.diff(S, a), 0, 0])
    bx = sp.simplify(geo5.hodge_box(u))
    EB = sp.simplify(bx[1] / S)
    EC = sp.simplify(bx[2] / sp.diff(S, a))
    eq1 = -sp.diff(r**3 * f5**2 * sp.diff(B_, r), r) + r * f5 * (kap + 3 * f5) * B_ - 2 * kap * f5 * C_
    eq2 = -kap * sp.diff(r * f5 * sp.diff(C_, r), r) - 2 * kap * f5 * B_ + kap**2 / r * C_
    check("l=%d: r^3 f E_B = -(r^3 f^2 B')' + r f(κ+3f)B - 2κ f C" % l, sp.simplify(r**3 * f5 * EB - eq1) == 0)
    check("l=%d: κ r E_C = -κ(r f C')' - 2κ f B + κ^2 r^-1 C" % l, sp.simplify(kap * r * EC - eq2) == 0)
    check("l=%d: dt and other angular components vanish" % l,
          sp.simplify(bx[0]) == 0 and sp.simplify(bx[3]) == 0 and sp.simplify(bx[4]) == 0)
# identity used in the proof, and the determinant
Bf = sp.Function('B')(r)
ident = -r**3 * f5 * sp.diff(r**-3 * sp.diff(r**3 * f5 * Bf, r), r) + sp.diff(r**3 * f5**2 * sp.diff(Bf, r), r)
check("-r^3 f (r^-3 (r^3 f B)')' + (r^3 f^2 B')' = 3 r f^2 B", sp.simplify(ident - 3 * r * f5**2 * Bf) == 0)
check("r^3 f'^2 = (r^3 f f')' for f = 1 - m_0/r^2", sp.simplify(r**3 * fp5**2 - sp.diff(r**3 * f5 * fp5, r)) == 0)
kk = sp.Symbol('kappa', positive=True)
Zm = sp.Matrix([[r * f5 * (kk + 3 * f5), -2 * kk * f5], [-2 * kk * f5, kk**2 / r]])
check("det Z = κ^2 f(κ - 1 + m_0/r^2)", sp.simplify(Zm.det() - kk**2 * f5 * (kk - 1 + m0 / r**2)) == 0)
# vector part, l = 1: Y = sin^2 a sin^2 b dc is a Killing 1-form on S^3
u = sp.Matrix([0, 0, 0, 0, V_ * sp.sin(a)**2 * sp.sin(b)**2])
bx = sp.simplify(geo5.hodge_box(u))
claim = (-sp.diff(r * f5 * sp.diff(V_, r), r) / r + 4 * V_ / r**2) * sp.sin(a)**2 * sp.sin(b)**2
check("l=1 vector: □(V Y) = (-r^-1 (r f V')' + (l+1)^2 r^-2 V) Y",
      sp.simplify(bx[4] - claim) == 0 and all(sp.simplify(x) == 0 for x in bx[:4]))
check("δ(V Y) = 0", sp.simplify(geo5.delta1(u)) == 0)

print("== prop np-10-15 (iii): l = 0 stationary solutions ==")
a0, a2, b1, b3 = sp.symbols('a_0 a_2 b_1 b_3')
Asol = a0 + a2 / r**2
Bsol = b3 / (r**3 * f5) + b1 * r / f5
bx = sp.simplify(geo5.hodge_box(sp.Matrix([Asol, Bsol, 0, 0, 0])))
check("A dt + B dr with A = a_0 + a_2 r^-2, B = b_3 r^-3 f^-1 + b_1 r f^-1 is in ker □", bx == sp.zeros(5, 1))
num = sp.simplify((Bsol - Asol / f5).subs(m0, rh**2) * (r**2 - rh**2) / r**2)
check("B - A/f = (b_3 r^-3 + b_1 r - a_0 - a_2 r^-2)/f",
      sp.simplify(num - (b3 / r**3 + b1 * r - a0 - a2 / r**2)) == 0)
check("numerator at r_h vanishes iff b_3 = a_2 r_h (a_0 = b_1 = 0)",
      sp.solve(sp.Eq((b3 / r**3 - a2 / r**2).subs(r, rh), 0), b3) == [a2 * rh])

print("== prop np-10-15 (vi): [□, t_*]W* near infinity, static chart ==")
Wst5 = sp.Matrix([r**-2, rh * r**-3 / f5, 0, 0, 0]).subs(rh, sp.sqrt(m0))
ts = t - Rst(r)
comm = geo5.hodge_box(ts * Wst5) - ts * geo5.hodge_box(Wst5)
comm = sp.Matrix([subs_tortoise(x, f5) for x in comm])
lead_t = sp.series(sp.simplify(comm[0].subs(r, 1 / rho)), rho, 0, 5).removeO()
check("dt component of [□, t_*]W* = -r^-3 + O(r^-5)", sp.expand(lead_t + rho**3) == 0)
lead_r = sp.series(sp.simplify(comm[1].subs(r, 1 / rho)), rho, 0, 4).removeO()
check("dr component of [□, t_*]W* = O(r^-4)", sp.expand(lead_r) == 0)
check("angular components vanish", all(sp.simplify(x) == 0 for x in comm[2:]))
check("□_0 t_* = 3/r (static chart)", sp.simplify(subs_tortoise(geo5.box0(ts), f5) - 3 / r) == 0)
# 3+1 contrast: (ρ∂_ρ - 1)ρ = 0, (ρ∂_ρ - 3/2)ρ^2 = ½ρ^2
check("(ρ∂_ρ - 3/2)ρ^2 = ½ρ^2 and (ρ∂_ρ - 1)ρ = 0",
      sp.simplify(rho * sp.diff(rho**2, rho) - sp.Rational(3, 2) * rho**2 - rho**2 / 2) == 0 and
      sp.simplify(rho * sp.diff(rho, rho) - rho) == 0)

print("== prop np-10-28 (v): h_A ==")
th, ph, ps = sp.symbols('theta phi psi')
m = sp.Symbol('m', positive=True)
fm = 1 - m / r**2
Xh = [t, r, th, ph, ps]
gh = sp.diag(-fm, 1 / fm, r**2, r**2 * sp.sin(th)**2, r**2 * sp.cos(th)**2)
geoh = Geo(gh, Xh)
hA = sp.zeros(5, 5)
hA[0, 3] = hA[3, 0] = (m / r**4) * r**2 * sp.sin(th)**2
check("tr h_A = 0", sp.simplify(geoh.tr(hA)) == 0)
check("δ_g h_A = 0", sp.simplify(geoh.div2(hA)) == sp.zeros(5, 1))
cf = sp.Matrix([1 / r, 0, 0, 0, 0])
eta = E_ups(geoh, geoh.Gop(hA), cf, sp.Rational(2, 3))
wform = sp.Matrix([0, 0, 0, r**2 * sp.sin(th)**2, 0])
check("E^Υ h_A = (2γ m/(f r^5)) w", sp.simplify(eta - 2 * gam * m / (fm * r**5) * wform) == sp.zeros(5, 1))
check("ι_{g^-1 dr} h_A = 0", sp.simplify(geoh.iota(geoh.sharp(sp.Matrix([0, 1, 0, 0, 0])), hA)) == sp.zeros(5, 1))
# (vi): single-spin Myers-Perry; ∂_a at a = 0 is -h_A; Ricci-flat at a = 0 (Tangherlini) checked by □ identities above
aa = sp.Symbol('a')
Sig = r**2 + aa**2 * sp.cos(th)**2
Del = r**2 + aa**2 - m
gmp = sp.zeros(5, 5)
gmp[0, 0] = -1 + m / Sig
gmp[0, 3] = gmp[3, 0] = -(m / Sig) * aa * sp.sin(th)**2
gmp[3, 3] = (m / Sig) * aa**2 * sp.sin(th)**4 + (r**2 + aa**2) * sp.sin(th)**2
gmp[1, 1] = Sig / Del
gmp[2, 2] = Sig
gmp[4, 4] = r**2 * sp.cos(th)**2
check("MP at a = 0 is g_m", sp.simplify(gmp.subs(aa, 0) - gh) == sp.zeros(5, 5))
check("∂_a MP at a = 0 is -h_A", sp.simplify(sp.diff(gmp, aa).subs(aa, 0) + hA) == sp.zeros(5, 5))

print("ALL OK" if OK else "SOME CHECKS FAILED")
