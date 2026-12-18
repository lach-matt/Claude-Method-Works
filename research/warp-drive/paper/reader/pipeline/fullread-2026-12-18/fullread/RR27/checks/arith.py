"""Exact checks of the parameter arithmetic of the unit (40-s21-parameters.md).

Symbolic identities with sympy; inequalities over the stated ranges by exact rational
sampling (fractions.Fraction) plus the extreme corners. Exit 1 on any failure.
"""
import random
from fractions import Fraction as F
import sympy as sp

fails = 0
seen = set()
def ok(cond, msg):
    global fails
    if not cond:
        fails += 1
        if msg not in seen:
            seen.add(msg)
            print("FAIL", msg)

# --- identities ------------------------------------------------------------------
e, g, lam, d, eps, epsp = sp.symbols('e_Y gamma_Y lambda d_tau eps epsp', real=True)
dsh = (1 - e) * g                       # delta_sharp
lsh = sp.Rational(3, 2) + dsh           # lambda_sharp
ok(sp.simplify(2 * lsh + 2 - (5 + 2 * dsh)) == 0, "2 lambda# + 2 = 5 + 2 delta#")
ok(sp.simplify(lsh + 3 - (sp.Rational(9, 2) + dsh)) == 0, "lambda# + 3 = 9/2 + delta#")
ok(sp.simplify(lsh + 4 - (sp.Rational(11, 2) + dsh)) == 0, "lambda# + 4 = 11/2 + delta#")

# --- inequalities on random exact rationals in the stated ranges -------------------
def rq(lo, hi, den=10**6):
    """random rational strictly inside (lo, hi)"""
    while True:
        x = lo + (hi - lo) * F(random.randint(1, den - 1), den)
        if lo < x < hi:
            return x

random.seed(27)
N = 20000
for _ in range(N):
    eY = rq(F(0), F(1)); gY = rq(F(0), F(1, 4))          # eq:iii-c-1-1
    ds = (1 - eY) * gY; ls = F(3, 2) + ds
    ok(0 < ds < F(1, 4), "delta# in (0,1/4)")
    ok(F(3, 2) < ls < F(7, 4), "lambda# in (3/2,7/4)")
    eind = rq(F(1, 200), F(1)) if random.random() < .5 else F(1)  # eq:iii-f1-2-2, (0,1]
    eUps = rq(F(1, 200), F(1, 2))                                   # sec:iii-d2-1
    eg = min(eUps, eind)
    ok(0 < eg < F(1, 2), "eps_g in (0,1/2)")
    ep = rq(F(0), min(ds, eind)); eK = rq(F(0), ep)           # eq:iii-i9-1-1
    wp = 5 + ep
    # (H1): m_+ = lambda#, a_+ > lambda#
    ap = rq(ls, ls + 3)
    mp = ls
    # lem:iii-i9-2-6 (a)/(e): a_+ + 2 + Re lam > 2 lambda# + 2 > w_+  (Re lam >= lambda#)
    Rl = rq(ls, F(3)) if random.random() < .9 else ls
    ok(ap + 2 + Rl > 2 * ls + 2 > wp, "a_+ + 2 + Re lam > 2 lambda# + 2 > w_+")
    ok(Rl + 2 + ls > wp, "Re lam + 2 + lambda# > w_+ (E^nu above w_+)")
    ok(ls + 4 > wp, "lambda# + 4 > w_+")
    # kappa_nu > lambda# + 3 and the margin over 4 + eps_K
    dt = rq(F(0), F(3))
    for kap in (Rl + 4, Rl + dt + 3):
        ok(kap > ls + 3, "kappa_nu > lambda# + 3")
        e_ = rq(F(0), min(F(1, 4), F(1, 2) + ds - eK))
        ok(kap - e_ > 4 + eK, "kappa_nu - eps > 4 + eps_K for eps small")
    # (H2) a_K >= 4 + eps_K; alpha <= 4 + eps_K; the remainder asks a_K > alpha + 1 - lambda#
    aK = 4 + eK + rq(F(0), F(2)) * (random.random() < .8)
    al = rq(F(3), 4 + eK)
    ok(aK > al + 1 - ls, "(H2) gives a_K > alpha + 1 - lambda#")
    # Re e_nu + a_K >= lambda# + 3 + eps_K > 4 + eps_K >= alpha  (Re e_nu >= lambda# - 1)
    ok((ls - 1) + aK >= ls + 3 + eK > 4 + eK >= al, "Re e_nu + a_K > alpha")
    # lem:iii-i7-4-1 (a): alpha in (1, min(a_K - 1, 3/2)); K+-weights exceed alpha
    aK1 = rq(F(2), F(7))
    a1 = rq(F(1), min(aK1 - 1, F(3, 2))) if aK1 - 1 > 1 else None
    if a1 is not None:
        e_ = rq(F(0), aK1 - 1 - a1)
        ok(-1 - e_ + aK1 > a1 and a1 - 2 + aK1 > a1, "lem:iii-i7-4-1 (a) K+ weights")
        mpp = rq(F(1), F(3)); lp = rq(F(1), F(2)); bp = rq(F(1), F(3, 2)); app = rq(a1, F(2))
        e2 = rq(F(0), min(lp + mpp - 2, bp + mpp - 2))
        ok(lp + 2 + mpp - e2 > app + 2 and bp + 2 + mpp - e2 > app + 2, "lem:iii-i7-4-1 (a) iota+ weights")
        ok(lp + 2 + mpp - e2 > 4 - e2, "lem:iii-i7-4-1 (b) iota+ weights above 4 - eps")

    # --- Step 3.4' of lem:iii-i8-3-2: the transition-face iteration ----------------
    # alpha in (2,3) (admissible), eps' small, eps < eps_g/2; Re mu roots avoided (not modelled).
    A = rq(F(2), F(3)); epp = rq(F(0), min(F(1, 100), (3 - A) / 2, (A - 2) / 2))
    e3 = rq(F(0), eg / 2)
    tau = 2 + eg - 2 * e3                       # tau_0
    ok(tau <= 2 + eUps - 2 * e3, "tau_0 lower bound for 2 + eps_Y - 2 eps")
    steps = 0; alphas = []
    while tau <= A - epp:
        ai = tau - 1
        ok(1 < ai < 2, "alpha_i in (1,2)")
        lzf = A - 3 - epp
        ok(-1 < lzf < 0, "l_zf in (-1,0)")
        w = lzf - ai + 2
        ok(w == A - epp - tau, "w = alpha - eps' - tau_i")
        ok(0 <= w < 1, "w in [0,1)")
        ok(-eind < w < 2, "w inside (-eps_ind, l_K^max) (l_K^max >= 2)")
        alphas.append(ai)
        tau = tau + eg - e3
        steps += 1
        ok(steps <= (A - epp - (2 + eg - 2 * e3)) / (eg - e3) + 1, "iteration terminates (bound)")
    ok(A - epp < tau < A - epp + 1, "tau_(i0) in (alpha-eps', alpha-eps'+1)")
    btf, bzf = tau - 2, A - 2 - epp
    ok(0 < btf - bzf < 1, "beta_tf - beta_zf in (0,1)")
    for ai in alphas:
        ok(ai >= 1 + eg - 2 * e3 > A - 2, "alpha_i >= 1+eps_g-2eps > alpha-2")
    if steps == 0:
        ok(tau > A - epp, "i_0 = 0 case")

# --- index-set counts used in lem:iii-i7-3-1 (b): E_+ + 4 inside E~_+ + 2 ---------
# E~_+ = G u (E_+ + G), G = (2,0) u (2 + E_ind): (E_+ + 4) = (E_+ + (2,0)) + 2  subset (E_+ + G) + 2.
Ep = {F(3, 2) + k for k in range(4)} | {F(7, 4)}
Eind = {F(1, 3), F(1), F(2)}
G = {F(2)} | {2 + x for x in Eind}
Et = G | {a + b for a in Ep for b in G}
ok(all(x + 4 in {y + 2 for y in Et} for x in Ep), "E_+ + 4 subset E~_+ + 2 (model sets)")

print("cases:", N, "failures:", fails)
raise SystemExit(1 if fails else 0)
