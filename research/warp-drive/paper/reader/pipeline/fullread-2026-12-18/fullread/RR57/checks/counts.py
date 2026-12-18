#!/usr/bin/env python3
"""RR57 checks: integer and rational constants of the high-frequency sections
(87-ten-l5.md, lines 3650-5601).  Exact arithmetic only (fractions, sympy).
Run:  python3 counts.py      (prints each check and exits 1 on a failure)"""
import math, itertools, random
from fractions import Fraction as Fr
import sympy as sp

fails = 0
def ok(name, cond, extra=""):
    global fails
    print(("OK   " if cond else "FAIL ") + name + ("  " + str(extra) if extra else ""))
    if not cond:
        fails += 1

# --- words in Gamma (7 fields) and in the six rotations -------------------
ok("43 rotation words of length <= 2", 1 + 6 + 36 == 43)
M = lambda m: sum(7**j for j in range(m + 2))          # frak M^(m) = sum_{j<=m+1} 7^j
ok("M^(1) = 57 (N>=5), M^(0) = 8 (N=4)", (M(1), M(0)) == (57, 8))
ok("2801 words of length <= 4", sum(7**j for j in range(5)) == 2801)
ok("137257 words of length <= 6", sum(7**j for j in range(7)) == 137257)

# --- C_{S^3}^2 = 1/12 -------------------------------------------------------
n = sp.symbols('n', integer=True, nonnegative=True)
CS = sp.summation((n + 1)**2 / (2*sp.pi**2*(1 + n*(n + 2))**2), (n, 0, sp.oo))
ok("C_{S^3}^2 = 1/12", sp.simplify(CS - sp.Rational(1, 12)) == 0, CS)

# --- p_r of the face Sobolev inequality (lem:tl5-hf-sobolev) ---------------
# |K(B_e)| <= |L_K B| + r|B|,  |K'K(B_e)| <= |L_K'L_K B| + r|L_K B| + r|L_K' B| + r^2|B|.
# Tally the coefficient of each |.|^2 after squaring and summing over 6 K and 36 pairs.
def tally(r, rule1):
    c = {"B": Fr(1), "LK": Fr(0), "LLK": Fr(0)}       # the f^2 term contributes |B|^2
    # first-order term: (x+y)^2 <= rule1*(x^2+y^2), summed over 6 K
    c["B"] += 6 * rule1 * r**2
    c["LK"] += rule1                                  # per K
    # second-order term: (x+y+z+w)^2 <= 4(...), summed over 36 ordered pairs
    c["B"] += 36 * 4 * r**4
    c["LLK"] += 4
    c["LK"] += 4 * r**2 * 12                          # each L_K B occurs in 12 of the pairs
    return c
for r in (2, 3, 4):
    c = tally(r, 2)
    ok(f"p_{r} = 1+12r^2+144r^4 = {1+12*r*r+144*r**4} is the largest coefficient (2-term rule)",
       max(c.values()) == 1 + 12*r*r + 144*r**4, c)
c4 = tally(2, 4)
ok("with the 4-term rule also on the first-order term the |B|^2 coefficient would be 2401, not 2353",
   c4["B"] == 2401 and tally(2, 2)["B"] == 2353)

# --- monomial counts m'_k, m_k --------------------------------------------
mp = [0]; m = [0]
for k in range(1, 9):
    mp.append(2 * mp[-1] + 2)
    m.append(4 * m[-1] + 7)
ok("m'_k = 2^(k+1)-2", all(mp[k] == 2**(k + 1) - 2 for k in range(9)), mp[:4])
ok("m_k = (7/3)(4^k-1)", all(Fr(m[k]) == Fr(7, 3) * (4**k - 1) for k in range(9)), m[:4])
ok("1320 = 6*2^2 + 36*6^2", 6 * mp[1]**2 + 36 * mp[2]**2 == 1320)
ok("64680 = 49*1320", 49 * 1320 == 64680)
ok("44394 = 6*7^2 + 36*35^2", 6 * m[1]**2 + 36 * m[2]**2 == 44394)
ok("602 = 2*7*43", 2 * 7 * 43 == 602)
ok("621516 = 2*7*44394", 2 * 7 * 44394 == 621516)
ok("sqrt(621516) < 789", 789**2 > 621516 and math.isqrt(621516) == 788, math.sqrt(621516))
ok("98 = 2*49, 686 = 2*343, 258 = 6*43, 86 = 2*43, 516 = 12*43",
   (2*49, 2*343, 6*43, 2*43, 12*43) == (98, 686, 258, 86, 516))
ok("98 = 2*49 in m_t (49 = sqrt(7^4))", 7**4 == 49**2)
ok("8/5 = (6/5)(4/3)", Fr(6, 5) * Fr(4, 3) == Fr(8, 5))

# --- ordered Bell numbers --------------------------------------------------
F = [sum(math.factorial(r) * sp.functions.combinatorial.numbers.stirling(k, r) for r in range(k + 1))
     for k in range(6)]
ok("F_k = 1,1,3,13,75,541", F == [1, 1, 3, 13, 75, 541], F)

# --- L^K g^{-1}: r!S(k,r) terms with r+1 factors g^{-1} and r factors L^B g --
# Lie derivatives of the inverse matrix: L_Z(g^{-1}) = -g^{-1} (L_Z g) g^{-1}.  A term is the ordered
# tuple of letter-blocks of its factors L^B g; L_Z either acts on a g^{-1} (inserting a new block {Z})
# or on a factor L^B g (adding Z to that block).
def expand(k):
    terms = [()]
    for z in range(k):
        new = []
        for t in terms:
            for pos in range(len(t) + 1):            # on one of the len(t)+1 factors g^{-1}
                new.append(t[:pos] + (frozenset([z]),) + t[pos:])
            for i in range(len(t)):                  # on one of the factors L^B g
                new.append(t[:i] + (t[i] | {z},) + t[i + 1:])
        terms = new
    return terms
for k in range(1, 6):
    T = expand(k)
    byr = {}
    for t in T:
        byr[len(t)] = byr.get(len(t), 0) + 1
    good = all(byr[r] == math.factorial(r) * sp.functions.combinatorial.numbers.stirling(k, r) for r in byr)
    ok(f"L^K g^-1, |K|={k}: r!S(k,r) terms with r blocks, total F_k = {len(T)}",
       good and len(T) == F[k], byr)

# --- graded coefficients (eq:tl5-hfg-cn) ------------------------------------
def comps(n, m):
    if m == 1:
        yield (n,); return
    for a in range(n + 1):
        for rest in comps(n - a, m - 1):
            yield (a,) + rest
def Sig(n, m, f):
    s = 0
    for k in comps(n, m):
        s += Fr(math.factorial(n), math.prod(math.factorial(x) for x in k)) * f(k)
    return s
g0 = sp.sqrt(5) + sp.Rational(1, 4)

def c_ungraded(n, L):
    b1 = lambda k: 1 + (2**(k + 1) - 2) * L
    b2 = lambda k: 1 + sp.Rational(7, 3) * (4**k - 1) * L**2
    bg = lambda k: g0 if k == 0 else F[k] * g0**(k + 1) * (L + 1)**k
    bH = lambda k: 1 if k == 0 else (2*k + 1) * F[k] * g0**(k + 1) * (L + 1)**k
    return (b2(n) - 1 + sum(sp.binomial(n, k) * bH(k) * b2(n - k) for k in range(1, n + 1))
            + 5 * L * sum(sp.binomial(n, k) * 2**(n - k) * bH(k) for k in range(n + 1))
            + 16 * Sig(n, 4, lambda k: bg(k[0]) * bg(k[1]) * b1(k[2]) * b1(k[3])))

def c_graded(n, Lk, LR):
    Lb = lambda k: max(Lk[k], Lk[k]**2)
    b1 = lambda k: 1 if k == 0 else 1 + (2**(k + 1) - 2) * Lk[k]
    b2 = lambda k: 1 if k == 0 else 1 + sp.Rational(7, 3) * (4**k - 1) * Lb(k)
    bg = lambda k: g0 if k == 0 else F[k] * g0**(k + 1) * (Lk[k] + 1)**k
    bH = lambda k: 1 if k == 0 else (2*k + 1) * bg(k)
    return (Sig(n, 2, lambda k: bH(k[0]) * b2(k[1])) - 1
            + 5 * Sig(n, 3, lambda k: bH(k[0]) * LR[k[1]])
            + 16 * Sig(n, 4, lambda k: bg(k[0]) * bg(k[1]) * b1(k[2]) * b1(k[3])))

random.seed(57)
okall = True
for trial in range(30):
    N = 5
    L = sp.Rational(random.randint(4, 40), 4)                      # Lambda >= 1
    Lk = [0] + sorted(sp.Rational(random.randint(0, int(4 * L)), 4) for _ in range(N))
    LR = [sp.Rational(random.randint(0, int(4 * L)), 4) for _ in range(N + 1)]
    for nn in range(N + 1):
        if sp.N(c_graded(nn, Lk, LR) - c_ungraded(nn, L), 30) > 1e-20:
            okall = False
ok("c^g_n <= c_n for Lambda >= 1, Lambda_k, Lambda^R_k <= Lambda (30 random cases, n <= 5)", okall)
# with every Lambda_k = Lambda^R_k = Lambda the graded first part equals the ungraded one up to the
# 5-term, which becomes 5 Lambda sum C(n,k) 2^(n-k) b_H(k):
L = sp.Integer(3)
# (with Lambda_bar = Lambda^2 and Lambda_k = Lambda, the two are equal:)
eqs = [sp.simplify(c_graded(nn, [0] + [L] * 5, [L] * 6) - c_ungraded(nn, L)) for nn in range(6)]
ok("c^g_n = c_n when every Lambda_k = Lambda^R_k = Lambda (Lambda = 3)", all(e == 0 for e in eqs), eqs)

# --- the seed value of c^Q_n (rem:tl5-hfg-powers) ---------------------------
R = sp.symbols('R', nonnegative=True)
def cQ_seed(n):
    lam = lambda k: 1 if k == 0 else 0
    lamh = lambda k: sp.sqrt(5) if k == 0 else 0
    LRs = lambda k: R if k == 0 else 0
    b1 = lambda k: 1                       # Lambda_k = 0
    b2 = lambda k: 1
    return (Sig(n, 4, lambda k: lam(k[0]) * lam(k[2]) * b2(k[3])) - 1
            + 5 * Sig(n, 5, lambda k: lam(k[0]) * lam(k[2]) * LRs(k[3]))
            + 16 * Sig(n, 4, lambda k: lamh(k[0]) * lamh(k[1]) * b1(k[2]) * b1(k[3])))
ok("seed: c^Q_n = (81 + 5|R|) 2^n - 1 for n <= 7",
   all(sp.expand(cQ_seed(nn) - ((81 + 5*R) * 2**nn - 1)) == 0 for nn in range(8)))

# --- the closing algebra of the bootstraps ---------------------------------
# (1-th) Y^2 <= d^2 + e Y + r Y^2 + S Y^3, th, r <= 1/4  ==>  Y <= sqrt2 d + 2e + 2S Y^2.
random.seed(5)
good = True
for _ in range(20000):
    d, e, S, Y = (random.uniform(0, 2) for _ in range(4))
    th, r = random.uniform(0, .25), random.uniform(0, .25)
    if (1 - th) * Y*Y <= d*d + e*Y + r*Y*Y + S*Y**3:
        if Y > math.sqrt(2)*d + 2*e + 2*S*Y*Y + 1e-12:
            good = False
ok("Y^2 <= 2d^2 + 2eY + 2SY^3 implies Y <= sqrt2 d + 2e + 2S Y^2 (random)", good)
ok("4 A_g B_g = 8 (sqrt2 d + 2e) S_F for N >= 6 (S_M = e_M = 0)",
   sp.expand(4 * (sp.sqrt(2)*sp.Symbol('d') + 2*sp.Symbol('e')) * 2*sp.Symbol('S')
             - 8 * (sp.sqrt(2)*sp.Symbol('d') + 2*sp.Symbol('e')) * sp.Symbol('S')) == 0)

print("failures:", fails)
raise SystemExit(1 if fails else 0)
