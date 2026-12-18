#!/usr/bin/env python3
"""RR52 checks (sympy, exact): seed geometry and first-degree profiles of the equality layer chapter.

A. Christoffel symbols of the seed g0 = -F dv^2 + 2 dv dr + r^2 gamma, F = 1 - mu0/r^2, in (v, r, th, p1, p2);
   the symbols with a lower index r; Box v = 3/r; (nabla_l H)_ab components and the T-operator list.
B. Pol+ at a point (Frobenius structure on Cartesian components) against the stated Y.
C. div_gamma T on the round S^3 for T = -(a+b) dth^2 + c^2 a dp1^2 + s^2 b dp2^2 (general a, b).
D. Waves: Re[a e^{i theta}], Re[b e^{i theta}] identities; d_1 and d of lem:layer-angular; the polynomial
   identity; |d| >= 8/3; the d_1 = 0 example.
E. prop:layer-linear: beta_2, H_2 transports, H_3 data and transports, nu, d nu/d rho, second derivative, limit,
   p(1.80), p(1.81), root bracket.
F. prop:eq-horizon (c) identity; lem:eq-seed r_q' and the margin derivative.
Every check asserts; the script prints PASS lines and exits nonzero on the first failure.
"""
import sympy as sp

def ok(name, cond):
    if not cond:
        raise SystemExit("FAIL: " + name)
    print("PASS:", name)

v, r, th, p1, p2 = sp.symbols('v r theta phi1 phi2', real=True)
mu0 = sp.symbols('mu0', positive=True)
X = [v, r, th, p1, p2]
F = 1 - mu0 / r**2
c, s = sp.cos(th), sp.sin(th)
g = sp.zeros(5, 5)
g[0, 0] = -F; g[0, 1] = g[1, 0] = 1
g[2, 2] = r**2; g[3, 3] = r**2 * c**2; g[4, 4] = r**2 * s**2
gi = sp.simplify(g.inv())
ok("A: g^vv = 0, g^vr = 1, g^rr = F", gi[0, 0] == 0 and sp.simplify(gi[0, 1] - 1) == 0
   and sp.simplify(gi[1, 1] - F) == 0)

Gam = [[[sp.simplify(sum(gi[a, d] * (sp.diff(g[d, b], X[cc]) + sp.diff(g[d, cc], X[b]) - sp.diff(g[b, cc], X[d]))
                         for d in range(5)) / 2) for cc in range(5)] for b in range(5)] for a in range(5)]
# symbols with a lower index r (index 1)
for a in range(5):
    for b in range(5):
        val = Gam[a][b][1]
        if a == 1 and b == 0:
            ok("A: Gamma^r_rv = -mu0/r^3", sp.simplify(val + mu0 / r**3) == 0)
        elif a >= 2 and b == a:
            ok(f"A: Gamma^{a}_r{b} = 1/r", sp.simplify(val - 1 / r) == 0)
        else:
            if sp.simplify(val) != 0:
                raise SystemExit(f"FAIL: unexpected Gamma^{a}_{b} r = {val}")
print("PASS: A: no other symbol with a lower index r")

# Box v = g^{ab}(d_a d_b v - Gamma^c_ab d_c v)
boxv = sp.simplify(-sum(gi[a, b] * Gam[0][a][b] for a in range(5) for b in range(5)))
ok("A: Box v = 3/r", sp.simplify(boxv - 3 / r) == 0)
# l = g0^{-1} dv = d_r
ell = [sp.simplify(gi[a, 0]) for a in range(5)]
ok("A: l = g0^{-1} dv = d_r", ell == [0, 1, 0, 0, 0])

# (nabla_l H)_ab + (3/(2r)) H_ab for H depending on r with components in the vr / theta block, T^2 invariant
Hn = {}
names = ['v', 'r', 't', 'p', 'q']
H = sp.zeros(5, 5)
for a in range(5):
    for b in range(a, 5):
        f = sp.Function('H' + names[a] + names[b])(v, r, th)
        H[a, b] = H[b, a] = f
nabH = sp.zeros(5, 5)
for a in range(5):
    for b in range(5):
        nabH[a, b] = sp.diff(H[a, b], r) - sum(Gam[cc][1][a] * H[cc, b] + Gam[cc][1][b] * H[a, cc] for cc in range(5))
Lam = sp.Rational(3, 2) / r
Tl = nabH + Lam * H   # T H = -i (this)
chk = {
    (0, 0): sp.diff(H[0, 0], r) + Lam * H[0, 0] + 2 * mu0 * H[0, 1] / r**3,
    (0, 1): sp.diff(H[0, 1], r) + Lam * H[0, 1] + mu0 * H[1, 1] / r**3,
    (1, 1): sp.diff(H[1, 1], r) + Lam * H[1, 1],
    (0, 2): sp.diff(H[0, 2], r) + H[0, 2] / (2 * r) + mu0 * H[1, 2] / r**3,
    (1, 2): sp.diff(H[1, 2], r) + H[1, 2] / (2 * r),
    (2, 2): sp.diff(H[2, 2], r) - H[2, 2] / (2 * r),
    (3, 3): sp.diff(H[3, 3], r) - H[3, 3] / (2 * r),
    (2, 3): sp.diff(H[2, 3], r) - H[2, 3] / (2 * r),
}
for k, e in chk.items():
    ok(f"A: eq:layer-components T-component {k}", sp.simplify(Tl[k] - e) == 0)
# Pol(H) = H(l, .) - (1/2) dv trH ; trH = 2 H_vr + F H_rr + r^-2 gamma^AB H_AB
trH = sp.simplify(sum(gi[a, b] * H[a, b] for a in range(5) for b in range(5)))
ok("A: tr H = 2H_vr + F H_rr + r^-2 gamma^AB H_AB",
   sp.simplify(trH - (2 * H[0, 1] + F * H[1, 1] + H[2, 2] / r**2 + H[3, 3] / (r**2 * c**2) + H[4, 4] / (r**2 * s**2))) == 0)
Pol = [H[1, b] - sp.Rational(1, 2) * (1 if b == 0 else 0) * trH for b in range(5)]
ok("A: Pol_v = -(1/2)(F H_rr + r^-2 gamma^AB H_AB)",
   sp.simplify(Pol[0] + sp.Rational(1, 2) * (F * H[1, 1] + H[2, 2] / r**2 + H[3, 3] / (r**2 * c**2)
                                              + H[4, 4] / (r**2 * s**2))) == 0)

# ---------------- B. Pol+ at a point -----------------------------------------------------------------
m = sp.symbols('m', real=True)
Vv, Vr, Vt = sp.symbols('V_v V_r V_t')
rr = sp.symbols('r', positive=True)
eta_inv = sp.diag(-1, 1, 1, 1, 1)
L0 = sp.Matrix([1, -1, 0, 0, 0])
ginv = eta_inv - m * L0 * L0.T
ellc = sp.Matrix([-1, 1, 0, 0, 0])
dv = sp.Matrix([1, 1, 0, 0, 0])
# basis of symmetric arrays, Frobenius pairing sum_ab Y_ab Z_ab over all 25 entries
idx = [(a, b) for a in range(5) for b in range(a, 5)]
def arr(vec):
    Y = sp.zeros(5, 5)
    for (a, b), x in zip(idx, vec):
        Y[a, b] = Y[b, a] = x
    return Y
def polc(Y):
    tr = sum(ginv[a, b] * Y[a, b] for a in range(5) for b in range(5))
    return sp.Matrix([sum(ellc[a] * Y[a, bb] for a in range(5)) - sp.Rational(1, 2) * dv[bb] * tr for bb in range(5)])
# matrix of Pol in the coordinates y_(ab) (a<=b); Frobenius metric G on these coordinates: weight 1 diag, 2 off-diag
P = sp.zeros(5, len(idx))
for j in range(len(idx)):
    e = [0] * len(idx); e[j] = 1
    P[:, j] = polc(arr(e))
Gw = sp.diag(*[1 if a == b else 2 for (a, b) in idx])
PT = Gw.inv() * P.T          # adjoint w.r.t. Frobenius pairing
# covector V in Cartesian: dv = dtau + dx1, dr = dx1 (at x = e1), dtheta = dx2 / r
Vcart = Vv * dv + Vr * sp.Matrix([0, 1, 0, 0, 0]) + Vt * sp.Matrix([0, 0, 1, 0, 0]) / rr
yplus = sp.simplify(PT * (P * PT).inv() * Vcart)
Y = arr(list(yplus))
expect = sp.zeros(5, 5)
expect[0, 0] = Vr / 4; expect[0, 1] = expect[1, 0] = -Vr / 4; expect[1, 1] = Vr / 4
expect[0, 2] = expect[2, 0] = -Vt / (2 * rr); expect[1, 2] = expect[2, 1] = Vt / (2 * rr)
for j in (2, 3, 4):
    expect[j, j] = ((m - 1) * Vr - 2 * Vv) / 3
ok("B: Cartesian components of Pol+ V", sp.simplify(Y - expect) == sp.zeros(5, 5))
# back to (v, r, theta): d_v = d_tau, d_r = -d_tau + d_1, d_theta = r d_2 (phi directions r d_3, r d_4 up to c, s)
J = sp.Matrix([[1, 0, 0], [-1, 1, 0], [0, 0, rr]])   # rows: d_v, d_r, d_theta in Cartesian (tau, x1, x2)
Ysub = Y[:3, :3]
Yvr = sp.simplify(J * Ysub * J.T)
F_pt = 1 - m
ok("B: Y_vv = V_r/4", sp.simplify(Yvr[0, 0] - Vr / 4) == 0)
ok("B: Y_vr = -V_r/2", sp.simplify(Yvr[0, 1] + Vr / 2) == 0)
ok("B: Y_rr = V_r", sp.simplify(Yvr[1, 1] - Vr) == 0)
ok("B: Y_vtheta = -V_theta/2", sp.simplify(Yvr[0, 2] + Vt / 2) == 0)
ok("B: Y_rtheta = V_theta", sp.simplify(Yvr[1, 2] - Vt) == 0)
ok("B: Y_thth = (1/3)(-F V_r - 2V_v) r^2", sp.simplify(Yvr[2, 2] - (-F_pt * Vr - 2 * Vv) * rr**2 / 3) == 0)
trY = sp.simplify(sum(ginv[a, b] * Y[a, b] for a in range(5) for b in range(5)))
ok("B: tr Y = -V_r - 2V_v", sp.simplify(trY - (-Vr - 2 * Vv)) == 0)
ok("B: Pol Y = V", sp.simplify(polc(Y) - Vcart) == sp.zeros(5, 1))

# ---------------- C. div_gamma T on S^3 ---------------------------------------------------------------
a_f = sp.Function('a')(th); b_f = sp.Function('b')(th)
gam = sp.diag(1, c**2, s**2)
gami = gam.inv()
Y3 = [th, p1, p2]
G3 = [[[sp.simplify(sum(gami[A, D] * (sp.diff(gam[D, B], Y3[C]) + sp.diff(gam[D, C], Y3[B]) - sp.diff(gam[B, C], Y3[D]))
                        for D in range(3)) / 2) for C in range(3)] for B in range(3)] for A in range(3)]
T = sp.diag(-(a_f + b_f), c**2 * a_f, s**2 * b_f)
def covT(i, j, k):  # nabla_i T_jk
    return sp.diff(T[j, k], Y3[i]) - sum(G3[l][i][j] * T[l, k] + G3[l][i][k] * T[j, l] for l in range(3))
divT = [sp.simplify(sum(gami[i, j] * covT(i, j, k) for i in range(3) for j in range(3))) for k in range(3)]
d1_stated = ((a_f - b_f) - 3 * (a_f + b_f) * sp.cos(2 * th)) / sp.sin(2 * th) - sp.diff(a_f + b_f, th)
ok("C: (div_gamma T)_theta = ((a-b) - 3(a+b)cos2th)/sin2th - (a+b)'", sp.simplify(sp.expand_trig(divT[0] - d1_stated)) == 0)
ok("C: phi-components of div T vanish", sp.simplify(divT[1]) == 0 and sp.simplify(divT[2]) == 0)
ok("C: T is gamma-traceless", sp.simplify(sum(gami[i, i] * T[i, i] for i in range(3))) == 0)
# divergence of the covector d_1 dtheta: (cs)^-1 (cs d_1)'
w = sp.Function('w')(th)
divw = sp.simplify(sum(gami[i, j] * (sp.diff([w, 0, 0][j], Y3[i]) - sum(G3[l][i][j] * [w, 0, 0][l] for l in range(3)))
                       for i in range(3) for j in range(3)))
ok("C: div_gamma(w dtheta) = (cs)^-1 (cs w)'", sp.simplify(divw - sp.diff(c * s * w, th) / (c * s)) == 0)

# ---------------- D. waves, d_1, d ---------------------------------------------------------------------
zeta = sp.symbols('zeta', real=True)
TH = sp.symbols('Theta', real=True)
hz = sp.sqrt(2) / sp.sqrt(1 + zeta**2)
c2 = (1 + zeta) / 2; s2 = (1 - zeta) / 2
aa = (2 * hz / 3) * (2 * c2 + sp.I * s2)
bb = -(2 * hz / 3) * (c2 + 2 * sp.I * s2)
ok("D: Re[a e^{i Th}] = (2h/3)(2c^2 cos Th - s^2 sin Th)",
   sp.simplify(sp.re(sp.expand(aa * sp.exp(sp.I * TH), complex=True)) - (2 * hz / 3) * (2 * c2 * sp.cos(TH) - s2 * sp.sin(TH))) == 0)
ok("D: Re[b e^{i Th}] = (2h/3)(2s^2 sin Th - c^2 cos Th)",
   sp.simplify(sp.re(sp.expand(bb * sp.exp(sp.I * TH), complex=True)) - (2 * hz / 3) * (2 * s2 * sp.sin(TH) - c2 * sp.cos(TH))) == 0)
ok("D: a + b", sp.simplify(aa + bb - sp.sqrt(2) * (zeta + 1 + sp.I * (zeta - 1)) / (3 * sp.sqrt(1 + zeta**2))) == 0)
ok("D: a - b", sp.simplify(aa - bb - sp.sqrt(2) * (1 + zeta + sp.I * (1 - zeta)) / sp.sqrt(1 + zeta**2)) == 0)
# d_1 = sin2th * q(zeta), with d/dth = -2 sin2th d/dzeta, sin2th = sqrt(1-zeta^2) (0 < th < pi/2)
sin2 = sp.sqrt(1 - zeta**2)
d1_z = ((aa - bb) - 3 * zeta * (aa + bb)) / sin2 + 2 * sin2 * sp.diff(aa + bb, zeta)
q_stated = sp.sqrt(2) * ((3 * zeta**2 - 2 * zeta + 5) + sp.I * (3 * zeta**2 + 2 * zeta + 5)) / (3 * (1 + zeta**2)**sp.Rational(3, 2))
ok("D: d_1 = sin2th * q(zeta) (eq:layer-d first line)", sp.simplify(d1_z - sin2 * q_stated) == 0)
d_z = -2 * sp.diff((1 - zeta**2) * q_stated, zeta)
d_stated = (2 * sp.sqrt(2) / 3) * ((3 * zeta**5 + 10 * zeta**3 - 10 * zeta**2 + 19 * zeta + 2)
                                  + sp.I * (3 * zeta**5 + 10 * zeta**3 + 10 * zeta**2 + 19 * zeta - 2)) / (1 + zeta**2)**sp.Rational(5, 2)
ok("D: d = -2 d/dzeta((1-zeta^2) q) equals the stated d", sp.simplify(d_z - d_stated) == 0)
# cross-check d via the theta-form (cs)^-1 (cs d_1)' directly in theta
d1_th = d1_z.subs(zeta, sp.cos(2 * th)) if False else None
u = sp.symbols('u', nonnegative=True)
o = 3 * zeta**5 + 10 * zeta**3 + 19 * zeta; e = 2 - 10 * zeta**2
ok("D: |d|^2 = (16/9)(o^2+e^2)/(1+zeta^2)^5",
   sp.simplify(sp.expand(d_stated * sp.conjugate(d_stated)) - sp.Rational(16, 9) * (o**2 + e**2) / (1 + zeta**2)**5) == 0)
lhs = sp.expand((o**2 + e**2).subs(zeta, sp.sqrt(u)) - 4 * (1 + u)**5)
ok("D: o^2 + e^2 - 4(1+u)^5 = 5u^5 + 40u^4 + 174u^3 + 440u^2 + 301u",
   sp.expand(lhs - (5 * u**5 + 40 * u**4 + 174 * u**3 + 440 * u**2 + 301 * u)) == 0)
ok("D: |d| = 8/3 at zeta = 0", sp.simplify(sp.Abs(d_stated.subs(zeta, 0)) - sp.Rational(8, 3)) == 0)
# the d_1 = 0 example (a, b) = ((1+3cos2th)/2, (1-3cos2th)/2) in the theta form of C
a_ex = (1 + 3 * sp.cos(2 * th)) / 2; b_ex = (1 - 3 * sp.cos(2 * th)) / 2
d1_ex = ((a_ex - b_ex) - 3 * (a_ex + b_ex) * sp.cos(2 * th)) / sp.sin(2 * th) - sp.diff(a_ex + b_ex, th)
ok("D: (a,b) = ((1+3cos2th)/2,(1-3cos2th)/2) gives d_1 = 0", sp.simplify(d1_ex) == 0)
# theta-form of d_1 with the waves' a, b agrees with the zeta-form (spot values)
a_th = aa.subs(zeta, sp.cos(2 * th)); b_th = bb.subs(zeta, sp.cos(2 * th))
d1_thf = ((a_th - b_th) - 3 * (a_th + b_th) * sp.cos(2 * th)) / sp.sin(2 * th) - sp.diff(a_th + b_th, th)
for tv in (sp.Rational(1, 7), sp.Rational(3, 5), sp.Rational(11, 10)):
    val1 = complex(sp.N(d1_thf.subs(th, tv), 30)); val2 = complex(sp.N((sin2 * q_stated).subs(zeta, sp.cos(2 * tv)), 30))
    ok(f"D: theta-form d_1 = zeta-form at th = {tv}", abs(val1 - val2) < 1e-25)

# ---------------- E. prop:layer-linear -----------------------------------------------------------------
r0 = sp.symbols('r0', positive=True)
A1 = sp.symbols('a1'); A2 = sp.symbols('a2')
beta2 = -1 / (2 * r0) + (mu0 / 3) * (r**-3 - r0**-3)
ok("E: beta_2(r0) = -1/(2r0)", sp.simplify(beta2.subs(r, r0) + 1 / (2 * r0)) == 0)
ok("E: beta_2' = -mu0 r^-4", sp.simplify(sp.diff(beta2, r) + mu0 / r**4) == 0)
H2rt = sp.I * A1 * r**sp.Rational(-3, 2)
H2vt = sp.I * A1 * r**sp.Rational(-1, 2) * beta2
ok("E: (d_r + 1/(2r)) H2_rth = -i a1 r^-5/2 (= -(R_X H1)_rth)", sp.simplify(sp.diff(H2rt, r) + H2rt / (2 * r) + sp.I * A1 * r**sp.Rational(-5, 2)) == 0)
ok("E: vth transport: (d_r + 1/(2r)) H2_vth + mu0 H2_rth/r^3 = 0 ((R_X H1)_vth = 0)",
   sp.simplify(sp.diff(H2vt, r) + H2vt / (2 * r) + mu0 * H2rt / r**3) == 0)
# data at r0: H2 = i Pol+ V, V = a1 r0^-3/2 dth: rth = i a1 r0^-3/2, vth = -(i/2) a1 r0^-3/2
ok("E: H2 data vth", sp.simplify(H2vt.subs(r, r0) - (-sp.I / 2) * A1 * r0**sp.Rational(-3, 2)) == 0)
ok("E: H2 data rth", sp.simplify(H2rt.subs(r, r0) - sp.I * A1 * r0**sp.Rational(-3, 2)) == 0)
# H3 data from Pol+ with V_v = i a2 r0^-5/2 beta2(r0), V_r = i a2 r0^-7/2
VvH = sp.I * A2 * r0**sp.Rational(-5, 2) * beta2.subs(r, r0); VrH = sp.I * A2 * r0**sp.Rational(-7, 2)
ok("E: H3 data vv = i V_r/4 = -a2 r0^-7/2/4", sp.simplify(sp.I * VrH / 4 + A2 * r0**sp.Rational(-7, 2) / 4) == 0)
ok("E: H3 data trace i(-V_r - 2V_v) = 0", sp.simplify(sp.I * (-VrH - 2 * VvH)) == 0)
H3rr = -A2 * r**sp.Rational(-7, 2); H3vr = -A2 * r**sp.Rational(-5, 2) * beta2
H3vv = -A2 * r**sp.Rational(-3, 2) * beta2**2
ok("E: vv transport d_r H3vv + 3/(2r) H3vv + 2mu0 H3vr/r^3 = 0",
   sp.simplify(sp.diff(H3vv, r) + Lam.subs(r, r) * H3vv + 2 * mu0 * H3vr / r**3) == 0)
# H3_rr and H3_vr come from i Pol(H3) = -D_X H2 (lem:layer-bianchi (b)), with D_X H2 = div H2 for h in S:
fv = sp.Function('fv')(r, th); fr = sp.Function('fr')(r, th)
al = sp.Function('al')(r, th); be = sp.Function('be')(r, th)
hS = sp.zeros(5, 5)
hS[0, 2] = hS[2, 0] = fv; hS[1, 2] = hS[2, 1] = fr
hS[2, 2] = -(al + be); hS[3, 3] = c**2 * al; hS[4, 4] = s**2 * be
def divh(n):
    return sp.simplify(sum(gi[a, b] * (sp.diff(hS[b, n], X[a]) - sum(Gam[d][a][b] * hS[d, n] + Gam[d][a][n] * hS[b, d]
                                                                   for d in range(5))) for a in range(5) for b in range(5)))
divgam = lambda w: sp.diff(c * s * w, th) / (c * s)
ok("E: for h in S, (div h)_v = r^-2 div_gamma(h_v.)", sp.simplify(divh(0) - divgam(fv) / r**2) == 0)
ok("E: for h in S, (div h)_r = r^-2 div_gamma(h_r.)", sp.simplify(divh(1) - divgam(fr) / r**2) == 0)
# so D_X H2 = i a2 (r^-5/2 beta2 dv + r^-7/2 dr) + (dtheta term), and i Pol(H3) = -D_X H2 gives
ok("E: H3_rr = i (D_X H2)_r = -a2 r^-7/2", sp.simplify(H3rr - sp.I * (sp.I * A2 * r**sp.Rational(-7, 2))) == 0)
ok("E: H3_vr - tr/2 = i (D_X H2)_v = -a2 r^-5/2 beta2",
   sp.simplify(H3vr - sp.I * (sp.I * A2 * r**sp.Rational(-5, 2) * beta2)) == 0)
ok("E: H3vv(r0) equals the data -a2 r0^-7/2/4", sp.simplify(H3vv.subs(r, r0) + A2 * r0**sp.Rational(-7, 2) / 4) == 0)
ok("E: H3vr(r0) data: Y_vr = -V_r/2 times i", sp.simplify(H3vr.subs(r, r0) - sp.I * (-VrH / 2)) == 0)
ok("E: H3rr(r0) data: Y_rr = V_r times i", sp.simplify(H3rr.subs(r, r0) - sp.I * VrH) == 0)
rho = sp.symbols('rho', positive=True)
nu = (H3vv / A2).subs(r, sp.sqrt(mu0)).subs(r0, rho * sp.sqrt(mu0))
p = 2 * rho**3 - 3 * rho**2 - 2
nu_stated = -mu0**sp.Rational(-7, 4) * p**2 / (36 * rho**6)
ok("E: nu(r0) formula", sp.simplify(nu - nu_stated) == 0)
ok("E: beta_2(sqrt mu0) = mu0^-1/2 p/(6 rho^3)",
   sp.simplify(beta2.subs(r, sp.sqrt(mu0)).subs(r0, rho * sp.sqrt(mu0)) - p / (6 * rho**3 * sp.sqrt(mu0))) == 0)
dnu = sp.diff(nu_stated, rho)
ok("E: dnu/drho = -mu0^-7/4 (rho^2+2) p/(6 rho^7)",
   sp.simplify(dnu - (-mu0**sp.Rational(-7, 4) * (rho**2 + 2) * p / (6 * rho**7))) == 0)
ok("E: rho p' - 3p = 3(rho^2 + 2)", sp.expand(rho * sp.diff(p, rho) - 3 * p - 3 * (rho**2 + 2)) == 0)
ok("E: nu -> -mu0^-7/4/9", sp.simplify(sp.limit(nu_stated, rho, sp.oo) + mu0**sp.Rational(-7, 4) / 9) == 0)
ok("E: p(1.80) = -0.056", p.subs(rho, sp.Rational(180, 100)) == sp.Rational(-56, 1000))
ok("E: p(1.81) = 0.031182", p.subs(rho, sp.Rational(181, 100)) == sp.Rational(31182, 1000000))
roots = [x for x in sp.Poly(p, rho).nroots(n=30) if abs(sp.im(x)) < 1e-25]
ok("E: one real root, in (1.80, 1.81)", len(roots) == 1 and 1.80 < float(sp.re(roots[0])) < 1.81)
rs = sp.re(roots[0])
d2 = sp.diff(nu_stated, rho, 2).subs(mu0, 1)
ok("E: d2nu/drho2 at rho* = -p'^2/(18 rho^6) != 0",
   abs(sp.N(d2.subs(rho, rs) - (-(sp.diff(p, rho).subs(rho, rs))**2 / (18 * rs**6)), 25)) < 1e-20
   and abs(sp.N(d2.subs(rho, rs))) > 1e-3)
print("   rho* =", sp.N(rs, 15))

# ---------------- E'. lem:layer-profiles-past (b), (c) ---------------------------------------------------
binf = (mu0 / 3) * r**-3
ok("E': beta_inf' = -mu0 r^-4", sp.simplify(sp.diff(binf, r) + mu0 / r**4) == 0)
H2vt_inf = sp.I * A1 * r**sp.Rational(-1, 2) * binf
ok("E': H2_vth^inf solves the vth equation", sp.simplify(sp.diff(H2vt_inf, r) + H2vt_inf / (2 * r) + mu0 * H2rt / r**3) == 0)
H3vr_inf = -A2 * r**sp.Rational(-5, 2) * binf; H3vv_inf = -A2 * r**sp.Rational(-3, 2) * binf**2
ok("E': vv transport for H3^inf", sp.simplify(sp.diff(H3vv_inf, r) + Lam * H3vv_inf + 2 * mu0 * H3vr_inf / r**3) == 0)
ok("E': H3_vr^inf = -(mu0/3) a2 r^-11/2", sp.simplify(H3vr_inf + (mu0 / 3) * A2 * r**sp.Rational(-11, 2)) == 0)
ok("E': H3_vv^inf = -(mu0^2/9) a2 r^-15/2", sp.simplify(H3vv_inf + (mu0**2 / 9) * A2 * r**sp.Rational(-15, 2)) == 0)
ok("E': nu_inf = -mu0^-7/4/9", sp.simplify((H3vv_inf / A2).subs(r, sp.sqrt(mu0)) + mu0**sp.Rational(-7, 4) / 9) == 0)
ok("E': r^(3/2) H3^inf -> 0 (decay)", sp.limit(r**sp.Rational(3, 2) * H3vv_inf / A2, r, sp.oo) == 0)

# ---------------- F. prop:eq-horizon (c), lem:eq-seed ----------------------------------------------------
mu, rq = sp.symbols('mu r_q', positive=True)
dh = sp.sqrt(mu) - rq
thplus = lambda R: 3 * (R**2 - mu) / (R * (R**2 + mu))
ok("F: -theta+_0(r_q) - 3 d_h/mu = 3 d_h^2 (mu + sqrt(mu) r_q + r_q^2)/(mu r_q (mu + r_q^2))",
   sp.simplify(-thplus(rq) - 3 * dh / mu - 3 * dh**2 * (mu + sp.sqrt(mu) * rq + rq**2) / (mu * rq * (mu + rq**2))) == 0)
ok("F: d_r theta+_0 = 3/mu at r = sqrt(mu)", sp.simplify(sp.diff(thplus(r), r).subs(r, sp.sqrt(mu)) - 3 / mu) == 0)
vv = sp.symbols('v')
muf = sp.Function('mu')(vv)
rqf = (mu0 * muf)**sp.Rational(1, 4)
ok("F: r_q' = r_q mu'/(4 mu)", sp.simplify(sp.diff(rqf, vv) - rqf * sp.diff(muf, vv) / (4 * muf)) == 0)
print("ALL PASS")
