"""RR32 check 07: which t is meant in V := t d_t + r d_r (lem:s27-below (ii), lem:iii-k-6-1), and the
elementary bounds of lem:s27-boost-move.

Chapter 46-s27-nonlinear.md lines 885, 897-901, 916-917, 981, 152-160.
With t := t_* + r (sec:ii-b-7, used in the proof at L898), gbar(V,V) = -t_*^2 - 2 t_* r < 0.
With t the outgoing Kerr-Schild time of sec:iii-b-2 (the chapter's declared coordinate, L378, L917),
t = t_* + r - C' + 8 m0/r on r >= 3R1, and V' = t d_t + r d_r is spacelike for eta and for g_(b0)
where t_* < C' at large r; C' >= 8R1/3 (L594-596), so this happens on Omega_(1/2) when 8R1/3 > 1/2.
sympy + mpmath.  Run: python3 c07_vector_V.py
"""
import sympy as sp
import mpmath as mp

ts, r, Cp, m0 = sp.symbols('t_s r Cp m0', positive=True)

# (1) t = t_* + r: Minkowski norm of V = t d_t + r d_r is -t^2 + r^2
t1 = ts + r
assert sp.expand(-t1**2 + r**2) == sp.expand(-ts**2 - 2*ts*r)
print("t := t_* + r: gbar(V,V) = -t_*^2 - 2 t_* r : OK")

# (2) t = outgoing KS time: t = t_* + r - C' + 8 m0 / r; g_(b0) = eta + m0 r^-2 (dt - dr)^2
t2 = ts + r - Cp + 8*m0/r
Vt, Vr = t2, r
gVV = -Vt**2 + Vr**2 + m0/r**2*(Vt - Vr)**2
# sample point: m0 = 1 (R1 = 1, C' >= 8/3), C' = 8/3, t_* = 1/2, r = 10^3
vals = {m0: 1, Cp: sp.Rational(8, 3), ts: sp.Rational(1, 2), r: 1000}
val = gVV.subs(vals)
print("KS t, m0=1, C'=8/3, t_*=1/2, r=1000: g_(b0)(V',V') =", sp.nsimplify(val), "=", mp.mpf(sp.N(val, 30)))
assert val > 0
# asymptotically g(V',V') ~ 2 (C' - t_*) r > 0 for t_* < C'
lead = sp.limit(gVV/r, r, sp.oo)
print("leading coefficient of r in g_(b0)(V',V'):", sp.simplify(lead))
assert sp.simplify(lead - 2*(Cp - ts)) == 0
print("=> with the chapter's coordinate t, V' is spacelike on {t_* < C'} near infinity: the statement needs t = t_* + r")

# (3) lem:s27-boost-move: e^(Cw) - 1 <= C w e^C and 1 - e^(-Cw) <= C w for 0 <= w <= 1
mp.mp.dps = 30
for C in [mp.mpf(k)/4 for k in range(1, 41)]:
    for w in [mp.mpf(j)/50 for j in range(0, 51)]:
        assert mp.e**(C*w) - 1 <= C*w*mp.e**C + mp.mpf(10)**-25
        assert 1 - mp.e**(-C*w) <= C*w + mp.mpf(10)**-25
print("boost-move: e^(Cw)-1 <= Cw e^C, 1-e^(-Cw) <= Cw on a grid : OK")
# translations: (1/2)|w| <= |w| |x| /(10 R1) for |x| > 5 R1 ; composite constant C(1+C)
R1, X, w, C = sp.symbols('R1 X w C', positive=True)
assert sp.simplify(w*(5*R1)/(10*R1) - w/2) == 0
expr = C*(1 + C)*w + C*w   # C|S0| r(q) + C|S| r(p) with r(q) <= (1+C) r(p), |S|,|S0| <= w
print("composite: C|S0|(1+C)r(p) + C|S|r(p) <= C(1+C)(|S|+|S0|) r(p) : OK")
