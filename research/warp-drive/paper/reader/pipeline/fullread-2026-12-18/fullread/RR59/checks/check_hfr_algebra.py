#!/usr/bin/env python3
"""RR59 checks: the algebra of sec:tl5-hfr (lem:tl5-hfr-rec, lem:tl5-hfr-low, rem:tl5-hfr-what)
and rem:tl5-hfk-what, lem:tl5-hfn-low's constants.  sympy for identities, mpmath (50 digits) for the
infimum of lem:tl5-hfr-rec (a).  Run: python3 check_hfr_algebra.py ; exits 1 on a failure."""
import sys
import random
import sympy as sp
import mpmath as mp

fails = []


def ok(name, cond):
    print(("PASS " if cond else "FAIL ") + name)
    if not cond:
        fails.append(name)


h, ups, A, B, XT, XR, X, S = sp.symbols('h upsilon A B X_T X_R X S', positive=True)
s2, s3 = sp.sqrt(2), sp.sqrt(3)

ksh2 = 1 + (2 + s2 * h) ** 2 / (1 - h) ** 2          # k_sharp(h)^2, lem:tl5-hfz-rec
ktr2 = (1 + h / s2) / (1 - h) ** 2                    # k_tr^2, lem:tl5-hfr-rec
kT2 = ksh2 - 3 * (1 - ups) * ktr2
kR2 = ksh2 + (1 / ups - 1) * ktr2

# (a) identity k#^2 = 1 + 2h(h+sqrt2)/(1-h)^2 + 4 k_tr^2
ok("hfr-rec(a): k#^2 = 1 + 2h(h+sqrt2)/(1-h)^2 + 4 ktr^2",
   sp.simplify(ksh2 - (1 + 2 * h * (h + s2) / (1 - h) ** 2 + 4 * ktr2)) == 0)
# k#^2 - 4 ktr^2 >= 1, so k#^2 - 3 ktr^2 > 0 and k#^2 - ktr^2 > 0
ok("hfr-rec(a): k#^2 - 4ktr^2 - 1 = 2h(h+sqrt2)/(1-h)^2",
   sp.simplify(ksh2 - 4 * ktr2 - 1 - 2 * h * (h + s2) / (1 - h) ** 2) == 0)
ok("hfr-rec(a): kT(1)=kR(1)=k#", sp.simplify(kT2.subs(ups, 1) - ksh2) == 0
   and sp.simplify(kR2.subs(ups, 1) - ksh2) == 0)

# (b) the AM-GM step: (h/sqrt2) S^2 + 2 sqrt2 h X - 2 sqrt2 h sqrt(X) S = (h/sqrt2)(S - 2 sqrt X)^2
ok("hfr-rec(b): AM-GM step is a square",
   sp.expand((h / s2) * S ** 2 + 2 * s2 * h * X - 2 * s2 * h * sp.sqrt(X) * S
             - (h / s2) * (S - 2 * sp.sqrt(X)) ** 2) == 0)
# (S + sqrt2 h sqrt X)^2 <= (1+h/sqrt2) S^2 + 2h(h+sqrt2) X : difference is (h/sqrt2)(S-2sqrtX)^2
lhs = (S + s2 * h * sp.sqrt(X)) ** 2
rhs = (1 + h / s2) * S ** 2 + 2 * h * (h + s2) * X
ok("hfr-rec(b): rhs - lhs = (h/sqrt2)(S-2sqrtX)^2",
   sp.expand(rhs - lhs - (h / s2) * (S - 2 * sp.sqrt(X)) ** 2) == 0)
# 2 sqrt3 sqrt(XT XR) <= 3 ups XT + XR/ups
ok("hfr-rec(b): 2sqrt3 sqrt(XT XR) <= 3u XT + XR/u (square)",
   sp.expand(3 * ups * XT + XR / ups - 2 * s3 * sp.sqrt(XT * XR)
             - (sp.sqrt(3 * ups * XT) - sp.sqrt(XR / ups)) ** 2) == 0)
# final collection: (k#^2-4ktr^2) X + ktr^2((1+3u)XT + (3+1/u)XR) = kT^2 XT + kR^2 XR
G = (ksh2 - 4 * ktr2) * (XT + XR) + ktr2 * ((1 + 3 * ups) * XT + (3 + 1 / ups) * XR)
ok("hfr-rec(b): G bound collects to kT^2 XT + kR^2 XR", sp.simplify(G - (kT2 * XT + kR2 * XR)) == 0)

# (a) closed form of K_rec^r: larger root, checked against the infimum over u computed numerically
mp.mp.dps = 50


def krr2_closed(hh, a, b):
    k2 = 1 + (2 + mp.sqrt(2) * hh) ** 2 / (1 - hh) ** 2
    t = (1 + hh / mp.sqrt(2)) / (1 - hh) ** 2
    a0, b0 = k2 - 3 * t, k2 - t
    return (a0 * a + b0 * b) / 2 + mp.sqrt((a0 * a - b0 * b) ** 2 / 4 + 3 * t ** 2 * a * b)


def krr2_inf(hh, a, b):
    k2 = 1 + (2 + mp.sqrt(2) * hh) ** 2 / (1 - hh) ** 2
    t = (1 + hh / mp.sqrt(2)) / (1 - hh) ** 2
    f = lambda u: (k2 - 3 * (1 - u) * t) * a - (k2 + (1 / u - 1) * t) * b   # increasing in u
    lo, hi = mp.mpf('1e-30'), mp.mpf('1e30')
    for _ in range(400):
        mid = mp.sqrt(lo * hi)
        if f(mid) > 0:
            hi = mid
        else:
            lo = mid
    u0 = mp.sqrt(lo * hi)
    return max((k2 - 3 * (1 - u0) * t) * a, (k2 + (1 / u0 - 1) * t) * b), k2 * max(a, b)


random.seed(59)
worst = mp.mpf(0)
ok_le = True
for _ in range(300):
    hh = mp.mpf(random.random()) * mp.mpf('0.95')
    a = mp.mpf(10) ** random.uniform(-4, 4)
    b = mp.mpf(10) ** random.uniform(-4, 4)
    c = krr2_closed(hh, a, b)
    inf, ksK2 = krr2_inf(hh, a, b)
    worst = max(worst, abs(c - inf) / inf)
    ok_le = ok_le and c <= ksK2 * (1 + mp.mpf('1e-40'))
ok("hfr-rec(a): closed form = inf over u of max (rel err %s)" % mp.nstr(worst, 3), worst < mp.mpf('1e-30'))
ok("hfr-rec(a): K_rec^r <= k# K_rec on all samples", ok_le)

# rem:tl5-hfr-what at h = 0
kT20, kR20, ksh20 = [sp.simplify(e.subs(h, 0)) for e in (kT2, kR2, ksh2)]
ok("rem-hfr-what: h=0 gives kT^2=2+3u, kR^2=4+1/u, k#^2=5",
   sp.simplify(kT20 - (2 + 3 * ups)) == 0 and sp.simplify(kR20 - (4 + 1 / ups)) == 0 and ksh20 == 5)
a0, b0, t0 = sp.Integer(3) * 0 + 2, sp.Integer(4), sp.Integer(1)
K0 = (a0 * A + b0 * B) / 2 + sp.sqrt((a0 * A - b0 * B) ** 2 / 4 + 3 * t0 ** 2 * A * B)
ok("rem-hfr-what: K^2 = A + 2B + sqrt(A^2 - AB + 4B^2) at h=0",
   sp.simplify(K0 - (A + 2 * B + sp.sqrt(A ** 2 - A * B + 4 * B ** 2))) == 0)
ok("rem-hfr-what: equals 5K_rec^2 at A=B", sp.simplify(K0.subs(B, A) - 5 * A) == 0)
Q = A ** 2 - A * B + 4 * B ** 2
ok("rem-hfr-what: Q - (A-2B)^2 = 3AB >= 0", sp.expand(Q - (A - 2 * B) ** 2 - 3 * A * B) == 0)
ok("rem-hfr-what: (4A-2B)^2 - Q = 15A(A-B)", sp.expand((4 * A - 2 * B) ** 2 - Q - 15 * A * (A - B)) == 0)
ok("rem-hfr-what: (3B-A)^2 - Q = 5B(B-A)", sp.expand((3 * B - A) ** 2 - Q - 5 * B * (B - A)) == 0)
# so for A>=B: 2A <= K^2 <= 5A ; for B>=A: 4B <= K^2 <= 5B ; limit 2A as B/A -> 0
x = sp.symbols('x', positive=True)
ok("rem-hfr-what: K^2/A -> 2 as B/A -> 0",
   sp.limit(sp.simplify(K0.subs(B, x * A) / A), x, 0) == 2)
# numeric scan of the ranges
mp.mp.dps = 30
rng_ok = True
for i in range(2000):
    aa = mp.mpf(10) ** random.uniform(-3, 3)
    bb = mp.mpf(10) ** random.uniform(-3, 3)
    kk = aa + 2 * bb + mp.sqrt(aa * aa - aa * bb + 4 * bb * bb)
    if aa >= bb:
        rng_ok &= (2 * aa <= kk * (1 + 1e-25)) and (kk <= 5 * aa * (1 + 1e-25))
    else:
        rng_ok &= (4 * bb <= kk * (1 + 1e-25)) and (kk <= 5 * bb * (1 + 1e-25))
ok("rem-hfr-what: ranges 2..5 |T|^-2 and 4..5 lambda_M^-1 on samples", rng_ok)

# lem:tl5-hfr-low: on [1/7, 7], 3u + 6/u <= 45 ; kT^2 + 6kR^2 = 7k#^2 + (3u+6/u-9) ktr^2
ok("hfr-low: kT^2 + 6 kR^2 = 7k#^2 + (3u + 6/u - 9) ktr^2",
   sp.simplify(kT2 + 6 * kR2 - (7 * ksh2 + (3 * ups + 6 / ups - 9) * ktr2)) == 0)
g = 3 * ups + 6 / ups
vals = [g.subs(ups, sp.Rational(1, 7)), g.subs(ups, 7), g.subs(ups, sp.sqrt(2))]
ok("hfr-low: max of 3u+6/u on [1/7,7] is %s <= 45 (convex, endpoints)" % vals[0], max(vals[:2]) <= 45
   and sp.diff(g, ups, 2).subs(ups, 1) > 0)
ok("hfr-low: kR^2 <= k#^2 + 6ktr^2 for u >= 1/7", sp.simplify((kR2 - ksh2 - 6 * ktr2).subs(ups, sp.Rational(1, 7))) == 0)
ok("hfr-low: kT^2 <= k#^2 + 18ktr^2 for u <= 7", sp.simplify((kT2 - ksh2 - 18 * ktr2).subs(ups, 7)) == 0)
# with ktr^2 < k#^2/4: 7k#^2+36ktr^2 < 16k#^2 and k#^2+18ktr^2 <= 8k#^2
hh = sp.symbols('hh', nonnegative=True)
mp.mp.dps = 30
scan = True
for i in range(0, 1000):
    hv = mp.mpf(i) / 1000
    k2 = 1 + (2 + mp.sqrt(2) * hv) ** 2 / (1 - hv) ** 2
    t = (1 + hv / mp.sqrt(2)) / (1 - hv) ** 2
    for uv in [mp.mpf(1) / 7, mp.mpf('0.3'), 1, 2, 7]:
        kt = k2 - 3 * (1 - uv) * t
        kr = k2 + (1 / uv - 1) * t
        scan &= kt + 6 * kr < 16 * k2 and max(kt, kr) <= 8 * k2 and kt > 0 and 4 * t < k2
ok("hfr-low: kT^2+6kR^2 < 16k#^2, max <= 8k#^2 on h in [0,1), u in [1/7,7] (scan)", scan)

# rem:tl5-hfk-what: ratio kGamma/(sqrt7 K_rec)
a_, b_ = sp.symbols('a b', positive=True)     # a=|T|^-2, b=lambda_M^-1
r_ab = (a_ + 6 * b_) / (7 * a_)               # a > b
r_ba = (a_ + 6 * b_) / (7 * b_)               # b > a
ok("rem-hfk-what: a>b ratio^2 in (1/7,1), -> 1/7", sp.limit(r_ab.subs(b_, x * a_), x, 0) == sp.Rational(1, 7)
   and sp.simplify(r_ab.subs(b_, a_)) == 1)
ok("rem-hfk-what: b>a ratio^2 in (6/7,1)", sp.limit(r_ba.subs(a_, x * b_), x, 0) == sp.Rational(6, 7)
   and sp.simplify(r_ba.subs(a_, b_)) == 1)

# lem:tl5-hfn-low: 2M^(m) >= 16, so (2M)^(1/2) >= 4; sqrt7 <= 4, sqrt2 <= 4
M0 = sum(7 ** b for b in range(0, 2))     # m = 0: b <= 1
ok("hfn-low: M^(0) = 8, (2M)^(1/2) = 4", M0 == 8 and sp.sqrt(2 * M0) == 4)

print("\n%d failures" % len(fails))
sys.exit(1 if fails else 0)
