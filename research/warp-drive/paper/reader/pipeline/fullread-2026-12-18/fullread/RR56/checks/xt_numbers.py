#!/usr/bin/env python3
"""RR56: rigorous (arb ball) check of every printed number in lem:tl5-xt-rx, lem:tl5-xt-k1,
thm:tl5-xt and prop:tl5-xt-seed of chapter 87-ten-l5.md (lines 3035-3239).

Each check either verifies a printed upper bound  X <= c  (the whole ball of X lies below c),
a printed lower bound  X >= c,  or a sign change of v(r) - v0 at the printed bracket ends.
The chain is followed as the text writes it: where the text rounds an intermediate value and
carries the rounded value on, the script does the same, and also reports the unrounded value.
Run:  python3 xt_numbers.py      (python-flint >= 0.5)
"""
from fractions import Fraction as Fr
from flint import arb, ctx

ctx.prec = 200
FAIL = []


def A(s):
    return arb(s)


def le(name, x, c):
    c = A(c) if isinstance(c, str) else c
    ok = (x - c).upper() <= 0
    print(f"{'ok ' if ok else 'BAD'} {name}: {x.mid().str(12)} <= {c.mid().str(12)}")
    if not ok:
        FAIL.append(name)


def ge(name, x, c):
    c = A(c) if isinstance(c, str) else c
    ok = (x - c).lower() >= 0
    print(f"{'ok ' if ok else 'BAD'} {name}: {x.mid().str(12)} >= {c.mid().str(12)}")
    if not ok:
        FAIL.append(name)


def exact(name, x, c):
    """an identity between decimals, checked in exact rational arithmetic"""
    ok = x <= c
    print(f"{'ok ' if ok else 'BAD'} {name} (exact rationals): {float(x)!r} <= {float(c)!r}")
    if not ok:
        FAIL.append(name)


def v(r):  # eq:cone-v
    return 2 * (r - 10) + (A(11) * (r - 1) / (A(9) * (r + 1))).log()


def f(r):
    return 1 - 1 / (r * r)


def bracket(name, lo, hi, v0):
    a, b = v(A(lo)) - v0, v(A(hi)) - v0
    ok = a.upper() < 0 and b.lower() > 0
    print(f"{'ok ' if ok else 'BAD'} {name}: v({lo}) - {v0} = {a.mid().str(8)}, v({hi}) - {v0} = {b.mid().str(8)}")
    if not ok:
        FAIL.append(name)


half, seven2 = A(1) / 2, A(7) / 2
print("== lem:tl5-xt-k1 preamble: r_s, r_e, f, e-, e+")
bracket("r_s bracket", "10.24756039", "10.24756040", half)
bracket("r_e bracket", "11.73508635", "11.73508636", seven2)
rs_lo, rs_hi = A("10.24756039"), A("10.24756040")
re_lo, re_hi = A("11.73508635"), A("11.73508636")
ge("f(r_s) >= 0.9904773", f(rs_lo), "0.9904773")
le("f(r_e) <= 0.992739", f(re_hi), "0.992739")
f10 = f(A(10))
em2 = f(rs_lo) / (2 * f10)
ep2 = f(re_hi) / (2 * f10)
ge("e-^2 >= 0.500241", em2, "0.500241")
le("e+^2 <= 0.501384", ep2, "0.501384")
ge("e- >= 0.707277", em2.sqrt(), "0.707277")
le("e+/e- <= 1.001142 (exact)", (ep2 / em2).sqrt(), "1.001142")
le("e+/e- <= 1.001142 (from printed 0.501384/0.500241)", (A("0.501384") / A("0.500241")).sqrt(), "1.001142")
le("1/(2 r_s^3) <= 4.6464e-4", 1 / (2 * rs_lo ** 3), "4.6464e-4")
le("3 f(r_e)/(4 r_s) <= 0.072657", 3 * A("0.992739") / (4 * rs_lo), "0.072657")

print("== lem:tl5-xt-rx")
ell = (re_hi - rs_lo) / 2
le("2 l^2 <= 1.1064", 2 * ell ** 2, "1.1064")
le("2 l <= 1.4876", 2 * ell, "1.4876")
le("r_e <= 11.7351", re_hi, "11.7351")
for seed, Wb, t1, Xn, Xd, Xb, Xp1, Xp2, Xpb in [
    ("first", "1.99e-3", "2.20174e-3", "0.0258377", "0.997798", "0.025895", "2.96033e-3", "11.76100", "0.034817"),
    ("second", "8.55e-4", "9.4598e-4", "0.0111012", "0.999054", "0.011112", "1.271898e-3", "11.746212", "0.014940"),
]:
    W = A(Wb)
    le(f"{seed}: 2l^2 Wbar <= {t1}", A("1.1064") * W, t1)
    le(f"{seed}: 2l^2 Wbar r_e <= {Xn}", A(t1) * A("11.7351"), Xn)
    ge(f"{seed}: 1 - 2l^2 Wbar >= {Xd}", 1 - A(t1), Xd)
    le(f"{seed}: Xbar <= {Xb}", A(Xn) / A(Xd), Xb)
    exact(f"{seed}: 2l Wbar <= {Xp1}", Fr("1.4876") * Fr(Wb), Fr(Xp1))
    exact(f"{seed}: r_e + Xbar <= {Xp2}", Fr("11.7351") + Fr(Xb), Fr(Xp2))
    le(f"{seed}: Xbar' <= {Xpb}", A(Xp1) * A(Xp2), Xpb)
    # the unrounded values, from the exact r_s, r_e enclosures
    tw = 2 * ell ** 2 * W
    Xex = tw * re_hi / (1 - tw)
    le(f"{seed}: Xbar (unrounded chain) <= {Xb}", Xex, Xb)
    le(f"{seed}: Xbar' (unrounded chain) <= {Xpb}", 2 * ell * W * (re_hi + Xex), Xpb)

print("== lem:tl5-xt-k1 numbers")
le("r_s^(-3/2) <= 0.0304839", 1 / (rs_lo * rs_lo.sqrt()), "0.0304839")
sq2 = A(2).sqrt()
le("sqrt2 + 2(2/3)^(3/2) <= 2.502876", sq2 + 2 * (A(2) / 3) ** A("1.5"), "2.502876")
le("1/(2 sqrt10) <= 0.1581139", 1 / (2 * A(10).sqrt()), "0.1581139")
rows = [
    # seed, lambda factor, Wbar, Xbar, Xbar', phibar, pbar, Thetabar, Xp/rs, X/rs^2, X/rs, Th(1+..), sum, fbar,
    # e^(2phi/3), zeta, final, K
    ("first", A(1) / 2, "1.99e-3", "0.025895", "0.034817",
     "0.0152420", "0.0381489", "0.0473155", "0.0033976", "0.00024659", "0.0025270", "0.0492402", "0.0528844",
     "0.05251", "1.010214", "0.03106", "0.03111", "0.1038"),
    ("second", A("0.1581139"), "8.55e-4", "0.011112", "0.014940",
     "0.00481993", "0.0120637", "0.0310142", "0.0014580", "0.00010582", "0.0010844", "0.0314220", "0.0329859",
     "0.03275", "1.003219", "0.01924", "0.01928", "0.09194"),
]
for (seed, lam2, Wb, Xb, Xpb, phib, pb, Thb, a1, a2, a3, a4, sm, fb, ex, zb, fin, K) in rows:
    le(f"{seed}: phibar <= {phib}", lam2 * A("0.0304839"), phib)
    le(f"{seed}: pbar <= {pb}", A("2.502876") * A(phib), pb)
    le(f"{seed}: Thetabar <= {Thb}", (A(9) / 8 * A(Wb)).sqrt(), Thb)
    le(f"{seed}: Xbar'/r_s <= {a1}", A(Xpb) / rs_lo, a1)
    le(f"{seed}: Xbar/r_s^2 <= {a2}", A(Xb) / rs_lo ** 2, a2)
    le(f"{seed}: Xbar/r_s <= {a3}", A(Xb) / rs_lo, a3)
    le(f"{seed}: Theta(1+X/rs+p) <= {a4}", A(Thb) * (1 + A(a3) + A(pb)), a4)
    le(f"{seed}: bracket sum <= {sm}", A(a1) + A(a2) + A(a4), sm)
    le(f"{seed}: fbar <= {fb}", A("0.992739") * A(sm), fb)
    le(f"{seed}: e^(2 phibar/3) <= {ex}", (2 * A(phib) / 3).exp(), ex)
    le(f"{seed}: zetabar <= {zb}", 2 * A(ex) * 3 * A(fb) / rs_lo, zb)
    le(f"{seed}: sqrt2((dvW)^2 + e+^2 zeta^2)^(1/2) <= {fin}",
       sq2 * (A("4.6464e-4") ** 2 + A("0.501384") * A(zb) ** 2).sqrt(), fin)
    le(f"{seed}: K1 <= {K}", A("0.072657") + A(fin), K)

print("== thm:tl5-xt")
exact("3 x 0.1038 = 0.3114", 3 * Fr("0.1038"), Fr("0.3114"))
exact("3 x 0.09194 = 0.27582", 3 * Fr("0.09194"), Fr("0.27582"))
le("e^0.3114 <= 1.3654", A("0.3114").exp(), "1.3654")
le("e^0.27582 <= 1.3177", A("0.27582").exp(), "1.3177")
le("c_R first <= 1.2006", 9 * A("1.001142") * A("1.3654") / rs_lo, "1.2006")
le("c_R second <= 1.1587", 9 * A("1.001142") * A("1.3177") / rs_lo, "1.1587")
le("0.8329 x 1.2006 < 1", A("0.8329") * A("1.2006"), "0.99999")
le("0.8630 x 1.1587 < 1", A("0.8630") * A("1.1587"), "0.99999")
le("sqrt2 (8/7)^(1/2) <= 1.511858", sq2 * (A(8) / 7).sqrt(), "1.511858")
le("sqrt5 + 1/4 <= 2.486068", A(5).sqrt() + A(1) / 4, "2.486068")
le("constant <= 4.996", A("1.511858") * A("1.875") * A("2.486068") * A("0.501384") / A("0.707277"), "4.996")
le("e^0.33 <= 1.39097", A("0.33").exp(), "1.39097")
le("3 x 4.996 x 1.39097 <= 20.9", A("14.988") * A("1.39097"), "20.9")

print("== prop:tl5-xt-seed")
bracket("v = 9/4 bracket", "11.1148", "11.1149", A(9) / 4)
bracket("v = 2 bracket", "10.9909", "10.9910", A(2))
r1 = A("11.1149")
ge("r^(-3/2) >= 0.0269861 (r <= 11.1149)", 1 / (r1 * r1.sqrt()), "0.0269861")
pi = arb.pi()
env94 = (7 * pi / 12).sin() ** 4
ge("env(9/4) = sin^4(7pi/12) >= 0.870512", env94, "0.870512")
le("|sin^4(7pi/12) - (7+4sqrt3)/16| = 0", abs(env94 - (7 + 4 * A(3).sqrt()) / 16), "1e-50")
le("cos(9/4) <= -0.628173", (A(9) / 4).cos(), "-0.628173")
ge("(4/3) 0.0269861 0.870512 0.628173 >= 0.01967", A(4) / 3 * A("0.0269861") * A("0.870512") * A("0.628173"),
   "0.01967")
ge("cos(2 sqrt10) >= 0.999144", (2 * A(10).sqrt()).cos(), "0.999144")
r2 = A("10.9910")
ge("phi = r^(-3/2)/(2 sqrt10) >= 0.0043392 (r <= 10.9910)", 1 / (r2 * r2.sqrt()) / (2 * A(10).sqrt()), "0.0043392")
ge("P >= 0.00578", A(4) / 3 * A("0.0043392") * A("0.999144"), "0.00578")
le("e^(-0.01156) <= 0.988507", A("-0.01156").exp(), "0.988507")
le("r - r_s <= 0.74344", r2 - rs_lo, "0.74344")
le("r - R <= 0.0025970", A("8.55e-4") * A("10.991") * A("0.74344") ** 2 / 2, "0.0025970")
le("r/R <= 1.000246", A("10.9910") / A("10.988303"), "1.000246")
exact("R >= 10.988303", Fr("10.988303"), Fr("10.9909") - Fr("0.0025970"))
le("r^2/R^2 <= 1.000493", A("1.000246") ** 2, "1.000493")
le("0.988507 x 1.000493 - 1 <= -0.01100", A("0.988507") * A("1.000493") - 1, "-0.01100")

print()
print("FAILURES:", FAIL if FAIL else "none")
