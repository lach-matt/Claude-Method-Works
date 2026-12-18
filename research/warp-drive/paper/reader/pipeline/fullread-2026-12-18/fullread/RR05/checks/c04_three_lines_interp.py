#!/usr/bin/env python3
"""RR05 check c04: Lemma i-b-6-6 (three lines) and Prop i-b-6-7 (interpolation and its consequence), ch. 21
lines 1558-1601.

(a) k(w) = cosh((pi/2)(x-a)) cos((pi/2)(y-1/2))/cos(pi/4) is harmonic, k >= 1 on the rectangle,
    k >= cosh((pi/2)L) on the vertical sides, and for |x-a| <= L/2:
    k/cosh((pi/2)L) <= sqrt2 cosh(pi L/4)/cosh(pi L/2) <= 2 sqrt2 e^(-pi L/4) <= 3 e^(-pi L/4).
(b) a numerical instance of the lemma for a scalar holomorphic F.
(c) Prop 6-7 (c): the rectangle map, A, A_0, A_1, Lambda = log sigma_0, and the exponent
    -2 + (Im sigma - beta)/(beta' - beta) = -1 - (beta' - Im sigma)/(beta' - beta).
(d) The consequence: with beta = gamma_- + eps, beta' = gamma_+ + eps,
    (beta' - eta)/(beta' - beta) = delta_Gamma(eta - eps) on [beta, beta'], and the hypothesis beta < gamma_+ of the
    proposition holds iff eps < gamma_+ - gamma_-.
Run: python3 c04_three_lines_interp.py
"""
import sys
import sympy as sp
import mpmath as mp

fails = 0
def check(name, ok):
    global fails
    print(("PASS " if ok else "FAIL ") + name)
    if not ok:
        fails += 1

x, y, a, L = sp.symbols('x y a L', real=True)
k = sp.cosh(sp.pi / 2 * (x - a)) * sp.cos(sp.pi / 2 * (y - sp.Rational(1, 2))) / sp.cos(sp.pi / 4)
check("(a) k harmonic", sp.simplify(sp.diff(k, x, 2) + sp.diff(k, y, 2)) == 0)

mp.mp.dps = 30
ok_k = True
for Lv in [mp.mpf(t) / 4 for t in range(1, 81)]:
    for yv in mp.linspace(0, 1, 21):
        cy = mp.cos(mp.pi / 2 * (yv - 0.5)) / mp.cos(mp.pi / 4)
        ok_k &= cy >= 1 - mp.mpf(10)**-25                                 # k >= cosh(...) >= 1
        ok_k &= mp.cosh(mp.pi / 2 * Lv) * cy >= mp.cosh(mp.pi / 2 * Lv) * (1 - mp.mpf(10)**-25)
    r1 = mp.sqrt(2) * mp.cosh(mp.pi * Lv / 4) / mp.cosh(mp.pi * Lv / 2)
    ok_k &= r1 <= 2 * mp.sqrt(2) * mp.exp(-mp.pi * Lv / 4) <= 3 * mp.exp(-mp.pi * Lv / 4)
    # sup over |x-a| <= L/2, y of k / cosh(pi L/2) equals r1 (attained at |x-a| = L/2, y = 1/2)
    kk = max(mp.cosh(mp.pi / 2 * xv) * mp.cos(mp.pi / 2 * (yv - 0.5)) / mp.cos(mp.pi / 4)
             for xv in mp.linspace(-Lv / 2, Lv / 2, 11) for yv in mp.linspace(0, 1, 11))
    ok_k &= kk / mp.cosh(mp.pi / 2 * Lv) <= r1 * (1 + mp.mpf(10)**-20)
check("(a) k >= 1, k >= cosh(pi L/2) on vertical sides, and the chain of bounds, L in (0, 20]", ok_k)

# (b) instance: F(w) = exp(c w^2 + d w) with real c<0? Use F(w) = exp(-i*alpha*w) * exp(beta w^2) on [a-L,a+L]+i[0,1].
def F(w):
    return mp.exp(mp.mpf('0.3') * w * w - mp.mpc(0, 1.7) * w)
ok_b = True
for Lv in (1, 3, 6):
    aa = mp.mpf(0)
    xs = mp.linspace(aa - Lv, aa + Lv, 121)
    ys = mp.linspace(0, 1, 41)
    A = max(abs(F(mp.mpc(xv, yv))) for xv in xs for yv in ys)
    A0 = max(abs(F(mp.mpc(xv, 0))) for xv in xs)
    A1 = max(abs(F(mp.mpc(xv, 1))) for xv in xs)
    # the lemma's A0, A1 bound F on the whole lines; on the rectangle's sides that suffices for the proof's
    # boundary comparison, which is what we test here (maxima over the sides)
    Lam = mp.log(A / min(A0, A1))
    for xv in mp.linspace(aa - Lv / 2, aa + Lv / 2, 11):
        for yv in mp.linspace(0, 1, 11):
            bound = A0**(1 - yv) * A1**yv * mp.exp(3 * Lam * mp.exp(-mp.pi * Lv / 4))
            ok_b &= abs(F(mp.mpc(xv, yv))) <= bound * (1 + mp.mpf(10)**-20)
check("(b) three-lines bound holds for a test function on three rectangles", ok_b)

# (c) interpolation bookkeeping
s0, beta, betap, wre, wim, Ims = sp.symbols('sigma0 beta betap wre wim Ims', positive=True)
sig = 3 * s0 + sp.I * beta + (betap - beta) * (wre + sp.I * wim)
Lval = 2 * s0 / (betap - beta)
check("(c) Re sigma = 3 sigma0 + (beta'-beta) Re w: in [sigma0, 5 sigma0] for |Re w| <= L, [2,4]sigma0 for <= L/2",
      sp.simplify(sp.re(sig).subs(wre, Lval) - 5 * s0) == 0 and sp.simplify(sp.re(sig).subs(wre, -Lval) - s0) == 0
      and sp.simplify(sp.re(sig).subs(wre, Lval / 2) - 4 * s0) == 0
      and sp.simplify(sp.re(sig).subs(wre, -Lval / 2) - 2 * s0) == 0)
check("(c) Im sigma = beta + (beta'-beta) Im w", sp.simplify(sp.im(sig) - (beta + (betap - beta) * wim)) == 0)
C, f = sp.symbols('C f', positive=True)
check("(c) Lambda = log(A/min(A0,A1)) = log sigma0 for A = A0 = C|f|, A1 = C|f|/sigma0 (sigma0 >= 1)",
      sp.simplify(sp.log((C * f) / (C * f / s0)) - sp.log(s0)) == 0)
yv_ = (Ims - beta) / (betap - beta)
check("(c) exponent: h^-2 * sigma0^-y with sigma0 ~ 1/h gives h^(-2+y) = h^(-1-(beta'-Im sigma)/(beta'-beta))",
      sp.simplify((-2 + yv_) - (-1 - (betap - Ims) / (betap - beta))) == 0)
mp.mp.dps = 20
check("(c) Lambda e^(-pi L/4) = log(s0) exp(-pi s0/(2(beta'-beta))) is bounded (max over s0 >= 1, beta'-beta = 3)",
      max(mp.log(t) * mp.exp(-mp.pi * t / 6) for t in mp.linspace(1, 200, 2000)) < 1)

# (d) the consequence
gm, gp, eps, eta = sp.symbols('gamma_m gamma_p eps eta', real=True)
def deltaG(e):
    return sp.Min(1, sp.Max((gp - e) / (gp - gm), 0))
b_, bp_ = gm + eps, gp + eps
expr = (bp_ - eta) / (bp_ - b_)
ok_d = True
for (gmv, gpv) in ((-1, 2), (-sp.Rational(1, 3), sp.Rational(1, 5))):
    for epsv in (sp.Rational(1, 10), sp.Rational(1, 2), 1):
        for t in range(0, 11):
            etav = (gmv + epsv) + sp.Rational(t, 10) * (gpv - gmv)
            sub = {gm: gmv, gp: gpv, eps: epsv, eta: etav}
            ok_d &= sp.simplify(expr.subs(sub) - deltaG(eta - eps).subs(sub)) == 0
check("(d) (beta'-eta)/(beta'-beta) = delta_Gamma(eta-eps) on [beta, beta'] (exact, sampled)", ok_d)
# hypothesis gamma_- < beta < gamma_+ < beta' of Prop 6-7 with beta = gamma_- + eps:
gmv, gpv = -1, sp.Rational(1, 2)
bad = [epsv for epsv in (sp.Rational(1, 2), 1, sp.Rational(3, 2), 2, 3) if not (gmv < gmv + epsv < gpv)]
print("INFO gamma_- = -1, gamma_+ = 1/2: eps violating beta = gamma_- + eps < gamma_+:", bad,
      "(threshold gamma_+ - gamma_- = 3/2)")
check("(d) beta = gamma_- + eps < gamma_+ fails exactly for eps >= gamma_+ - gamma_-",
      bad == [sp.Rational(3, 2), 2, 3])
# delta_Gamma is non-increasing, so for eps' < eps: delta_Gamma(eta - eps) >= delta_Gamma(eta - eps')
mono = all(deltaG(e1).subs({gm: -1, gp: sp.Rational(1, 2)}) >= deltaG(e2).subs({gm: -1, gp: sp.Rational(1, 2)})
           for e1 in [sp.Rational(t, 4) - 2 for t in range(0, 17)] for e2 in [sp.Rational(t, 4) - 2 for t in range(0, 17)]
           if e1 <= e2)
check("(d) delta_Gamma non-increasing (so the bound for a smaller eps implies the one for a larger eps)", mono)

print("DONE, failures:", fails)
sys.exit(1 if fails else 0)
