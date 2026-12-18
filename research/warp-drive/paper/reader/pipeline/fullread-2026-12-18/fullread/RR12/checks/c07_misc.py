"""RR12 check 07: the parameter families (eq:ii-f-3-2 and the covering of sigma), the scaling
P_(h,z) = z^2 P_(h/z,1), lem:ii-f-4-1 (a) commutators and (c) at k = 1, the symbols of L in lem:ii-f-4-2,
and the constants of lem:ii-f-1-4 (b) taken from lem:ii-c-3-2.  sympy exact + exact rationals."""
import sympy as sp
from fractions import Fraction as Fr
import random
ok = True
def check(name, cond):
    global ok
    good = bool(cond)
    ok &= good
    print(("PASS " if good else "FAIL ") + name)

# covering: sigma with Im >= -g_+ and |sigma| >= sqrt2/h0 is z/h with z in a family
random.seed(1)
gp = Fr(3, 2); h0 = Fr(1, 10)
bad = 0; eq_cases = 0
for _ in range(20000):
    re = Fr(random.randint(-4000, 4000), 97); im = Fr(random.randint(-150, 4000), 97)
    if im < -gp or re*re + im*im < 2/h0**2:
        continue
    if abs(re) >= im:
        hh = 1/abs(re); zre = 1 if re > 0 else -1; zim = hh*im
        good = (0 < hh <= h0) and (-hh*gp <= zim <= 1)
        if hh == h0: eq_cases += 1
    else:
        hh = 1/im; zre = hh*re; zim = 1
        good = (0 < hh < h0) and abs(zre) <= 1
    bad += (not good)
check(f"covering of sigma by the families (h0 = 1/10 <= 1/gamma_+, sampled, {bad} failures)", bad == 0)
# boundary case: |sigma| = sqrt2/h0 with Re = Im gives h = h0 exactly (not in (0, h0))
print("  boundary: sigma = (1+i)/h0 gives h = h0; the open interval (0, h0) needs |sigma| > sqrt2/h0 (immaterial)")
# scaling P_(h,z) = h^2 N0(z/h) = z^2 (h/z)^2 N0((h/z)^-1)
h, z = sp.symbols('h z', positive=True)
N0 = sp.Function('N0')
check("P_(h,z) = z^2 P_(h/z,1)", sp.simplify(h**2*N0(z/h) - z**2*(h/z)**2*N0(1/(h/z))) == 0)

# lem:ii-f-4-1 (a): W_1 = R d_R; P = -2R^-1 B + h^2 R^-2 P0, B = (iz + h R d_R)(h R d_R + h(c+S)), P0 a polynomial in R d_R
R = sp.symbols('R', positive=True)
c, s, a0, a1, a2 = sp.symbols('c s a0 a1 a2')
zz = sp.symbols('zz')
f = sp.Function('f')(R)
D = lambda w: R*sp.diff(w, R)
B = lambda w: sp.I*zz*(h*D(w) + h*(c + s)*w) + h*D(h*D(w) + h*(c + s)*w)
P0 = lambda w: a2*D(D(w)) + a1*D(w) + a0*w              # P0(0, w, -R d_R, .) frozen in omega
P = lambda w: -2/R*B(w) + h**2/R**2*P0(w)
L = lambda w: 2*h/R*(sp.I*zz*w + h*D(w))
check("[W_1, P] = -2P - L(W_1 + c + S_0)", sp.simplify(D(P(f)) - P(D(f)) - (-2*P(f) - L(D(f) + (c + s)*f))) == 0)
check("[W_1, L] = -L", sp.simplify(D(L(f)) - L(D(f)) + L(f)) == 0)
check("(c) k=1: P(W_1 u) = (W_1 + 2) P u + L W_1 u + L(c + S_0) u",
      sp.simplify(P(D(f)) - (D(P(f)) + 2*P(f) + L(D(f)) + L((c + s)*f))) == 0)
check("L = 2iz h R^-1 + 2 h^2 R^-1 W_1", sp.simplify(L(f) - (2*sp.I*zz*h/R*f + 2*h**2/R*D(f))) == 0)
# lem:ii-f-4-2: symbols of L. Near F_K, h R d_R -> i R (1+hhat) xi; near F_I, h R d_R -> -(i/2) xi
hh, xi, x, ZR, ZI = sp.symbols('hhat xi x Zr Zi', real=True)
Zc = ZR + sp.I*ZI
sK = 2*hh*(sp.I*Zc + sp.I*R*(1 + hh)*xi)
check("sigma(L) near F_K = 2i hhat (z + R(1+hhat) xi)", sp.simplify(sK - 2*sp.I*hh*(Zc + R*(1 + hh)*xi)) == 0)
check("Im sigma(L) at R = 0 is 2 hhat Re z", sp.simplify(sp.im(sp.expand(sK.subs(R, 0))) - 2*hh*ZR) == 0)
sKt = sp.simplify(sK/Zc)
check("Im sigma(z^-1 L) at R = 0 is 2 hhat", sp.simplify(sp.im(sp.expand(sKt.subs(R, 0))) - 2*hh) == 0)
sI = 2*h*x**2*(sp.I*Zc + (-sp.I/2)*xi)          # R^-1 = x^2
check("sigma(L) near F_I = i h x^2 (2z - xi)", sp.simplify(sI - sp.I*h*x**2*(2*Zc - xi)) == 0)
check("Im sigma(L) near F_I at xi = 2, Re z = 1 is 0", sp.simplify(sp.im(sp.expand(sI)).subs({xi: 2, ZR: 1})) == 0)
check("Im sigma(z^-1 L) near F_I at xi = 0 is 2 h x^2", sp.simplify(sp.im(sp.expand(sp.simplify(sI/Zc))).subs(xi, 0) - 2*h*x**2) == 0)

# lem:ii-f-1-4 (b) with lem:ii-c-3-2: C' = (1 - C^-l)/(1 + C); C'(1 + C/2) <= 1; C >= 4 => {r >= C t/2} in {R >= 2}
for Cv in [4, 5, 10, 100, 10**4]:
    for lv in [Fr(1, 100), Fr(1, 4), Fr(1, 2)]:
        Cp = (1 - Cv**(-float(lv)))/(1 + Cv)
        assert Cp*(1 + Cv/2) <= 1 and 0 < Cp < 1
check("C'(1 + C/2) <= 1 and C' in (0,1) (sampled C >= 4, l in (0,1/2])", True)
check("C >= 4 gives r >= C t_*/2 => R = r/t_* >= 2", Fr(4, 2) >= 2)
print("ALL PASS" if ok else "SOME FAIL")
