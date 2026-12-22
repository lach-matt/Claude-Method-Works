"""W-RR12 check 02: the field of P-tilde = z^-1 P off o_sf, and the form of the correction r_z (sympy, exact).

Model chart over sf near F_K at h-hat = 0 (eq:ii-f-3-11), with one flat angular variable w and its dual eta standing
in for S^3 (H^S_p = d_eta p d_w - d_w p d_eta):
    H(q; p) = (d_xi p)(R d_R q - eta d_eta q) - (V p) d_xi q + H^S_p q,   V = R d_R - eta d_eta,
    p_t = 2 xi + t sigma(A),   sigma(A) = (1 + 2R) xi^2 + eta^2,   t = Re(1/z).
Checked, for a generic smooth b(R, w, xi, eta):
 (a) t = 1 reproduces eq:ii-f-3-12 (with H_(|eta|^2) = 2 eta d_w);
 (b) H(b; p_t) = H(b; p_1) + (t - 1) H(b; sigma(A)), so with t - 1 = -y l:  H_z b = H_1 b + l r,  r = -y H(b; sigma(A));
 (c) H(b; sigma(A)) vanishes on o_sf = {xi = eta = 0} for every b (sigma(A) vanishes to second order there),
     and its linear part is 2(1 + 2R) xi R d_R b + 2 eta d_w b at o_sf: in general r is of first order, not second;
 (d) Hadamard: r = xi A + eta B with A, B smooth (integral formula), hence r = c_1 M_11 omega_1 + c_2 M_22 omega_2 with
     M = diag(1 + 2R, 1) > 0 and omega = (xi, eta) (the symbols Im sigma(W_k) up to positive factors), c_k = A/M_11, B;
 (e) negative control: r of a function that does not vanish on o_sf (r0 != 0) has no such representation.
Also: the rotation fields Z_ij of S^3 span T S^3 (the identity used in [[sec:ii-f-4-1]]), so over (iota+)deg the
symbols of R d_R and Z_ij span the fibre-linear functions.
"""
import sympy as sp

ok = True


def check(name, cond):
    global ok
    ok &= bool(cond)
    print(("PASS " if cond else "FAIL ") + name)


R, w, xi, eta, t, y, s = sp.symbols('R w xi eta t y s', real=True)
b = sp.Function('b')(R, w, xi, eta)
sA = (1 + 2*R)*xi**2 + eta**2


def H(q, p):
    Vp = R*sp.diff(p, R) - eta*sp.diff(p, eta)
    return sp.expand(sp.diff(p, xi)*(R*sp.diff(q, R) - eta*sp.diff(q, eta)) - Vp*sp.diff(q, xi)
                     + sp.diff(p, eta)*sp.diff(q, w) - sp.diff(p, w)*sp.diff(q, eta))


p = lambda tt: 2*xi + tt*sA
H312 = ((2*(1 + 2*R)*xi + 2)*(R*sp.diff(b, R) - eta*sp.diff(b, eta)) + 2*(eta**2 - R*xi**2)*sp.diff(b, xi)
        + 2*eta*sp.diff(b, w))
check("(a) t = 1 is eq:ii-f-3-12 with H_(|eta|^2) = 2 eta d_w", sp.simplify(H(b, p(1)) - sp.expand(H312)) == 0)
check("(b) H(b; p_t) = H(b; p_1) + (t - 1) H(b; sigma(A))",
      sp.simplify(H(b, p(t)) - H(b, p(1)) - (t - 1)*H(b, sA)) == 0)
HA = H(b, sA)
at0 = HA.subs({xi: 0, eta: 0}).doit()
check("(c) H(b; sigma(A)) = 0 on o_sf for generic b", sp.simplify(at0) == 0)
lin = sp.expand(sp.diff(HA, xi).subs({xi: 0, eta: 0}).doit()*xi + sp.diff(HA, eta).subs({xi: 0, eta: 0}).doit()*eta)
b0 = sp.Function('b')(R, w, 0, 0)
check("(c) linear part at o_sf = 2(1 + 2R) xi R d_R b + 2 eta d_w b (first order in general)",
      sp.simplify(lin - (2*(1 + 2*R)*xi*R*sp.diff(b0, R) + 2*eta*sp.diff(b0, w))) == 0)
check("(c) on o_sf the field of p_t is 2R d_R for every t",
      sp.simplify(H(b, p(t)).subs({xi: 0, eta: 0}).doit() - (2*R*sp.diff(b, R)).subs({xi: 0, eta: 0}).doit()) == 0)

# (d) Hadamard on a generic polynomial b of degree 3 in (xi, eta) with coefficients functions of (R, w)
coef = {}
bp = 0
for i in range(4):
    for j in range(4 - i):
        coef[(i, j)] = sp.Function(f'b{i}{j}')(R, w)
        bp += coef[(i, j)]*xi**i*eta**j
r = sp.expand(-y*H(bp, sA))
check("(d) r = -y H(b; sigma(A)) vanishes on o_sf (polynomial b)", sp.simplify(r.subs({xi: 0, eta: 0})) == 0)
A_ = sp.integrate(sp.diff(r, xi).subs({xi: s*xi, eta: s*eta}), (s, 0, 1))
B_ = sp.integrate(sp.diff(r, eta).subs({xi: s*xi, eta: s*eta}), (s, 0, 1))
check("(d) r = xi A + eta B (Hadamard, A and B smooth)", sp.simplify(sp.expand(r - (xi*A_ + eta*B_))) == 0)
M11, M22 = 1 + 2*R, sp.Integer(1)
c1, c2 = A_/M11, B_/M22
check("(d) r = c_1 M_11 omega_1 + c_2 M_22 omega_2 with M = diag(1 + 2R, 1) > 0, omega = (xi, eta)",
      sp.simplify(sp.expand(r - (c1*M11*xi + c2*M22*eta))) == 0)
check("(d) the coefficients c_k are polynomial in (xi, eta) with smooth coefficients (no division by xi, eta)",
      all(sp.Poly(sp.expand(ck*M), xi, eta) is not None for ck, M in ((c1, M11), (c2, M22))))
# (e) negative control: a function with r0 := r(o_sf) != 0 is not xi A + eta B with A, B bounded
r0 = sp.Symbol('r0', positive=True)
check("(e) negative control: r0 + xi A + eta B at o_sf equals r0 != 0, so it is no combination of xi and eta",
      (r0 + xi*A_ + eta*B_).subs({xi: 0, eta: 0}) == r0)

# rotation fields of S^3 span T S^3: sum_{i<j} (x_i v_j - x_j v_i) Z_ij(x) = v for |x| = 1, x.v = 0
X = sp.symbols('x1:5', real=True)
Vv = sp.symbols('v1:5', real=True)
tot = sp.zeros(4, 1)
for i in range(4):
    for j in range(i + 1, 4):
        Z = sp.zeros(4, 1)
        Z[j] += X[i]
        Z[i] -= X[j]
        tot += (X[i]*Vv[j] - X[j]*Vv[i])*Z
xx = sum(a*a for a in X)
xv = sum(a*b for a, b in zip(X, Vv))
check("Z_ij span T S^3: sum (x_i v_j - x_j v_i) Z_ij = |x|^2 v - (x.v) x",
      sp.simplify(tot - (xx*sp.Matrix(Vv) - xv*sp.Matrix(X))) == sp.zeros(4, 1))
print("ALL PASS" if ok else "SOME FAIL")
