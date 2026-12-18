#!/usr/bin/env python3
"""RR05 check c05: sec. i-b-8-6 (ch. 21 lines 1914-1946), regularity in the spectral parameter.

(1) For P(s) = A + s T + s^2 G (noncommuting), (s d/ds)^j P^-1 is a sum with integer coefficients of products
    P^-1 T_(i1) P^-1 ... T_(il) P^-1, T_i := (s d/ds)^i P = s T + 2^i s^2 G, i1+...+il = j, 1 <= l <= j
    (eq. i-b-8-4). Checked combinatorially and against numerical derivatives of a random 3x3 family (mpmath).
(2) The order bookkeeping of the product estimate: starting from (s-1; k+j), l+1 inverses at regularity
    s, ..., s+l, l factors T_i, then j-l uses of (c), reaching (s+j; k); the power of |sigma| is
    (l+1)(-1+delta) + l <= -1 + (j+1) delta.
(3) The norm equivalence after eq. i-b-5-9: h^-k ||u||_(o;k) ~ ||u||_((s;k),+).
(4) Proof of (5): 1/2 |sigma| <= h^-1 <= |sigma| needs nu' <= sqrt3/2 (see c06).
Run: python3 c05_sigma_regularity.py
"""
import sys
from collections import defaultdict
import sympy as sp
import mpmath as mp

fails = 0
def check(name, ok):
    global fails
    print(("PASS " if ok else "FAIL ") + name)
    if not ok:
        fails += 1

# --- (1) combinatorial expansion: a term is a tuple (i1, ..., il) meaning R T_i1 R ... T_il R ------------------
def D(expansion):
    out = defaultdict(int)
    for word, c in expansion.items():
        l = len(word)
        # derivative of each R (there are l+1 of them): R -> -R T_1 R, inserting a T_1 at position p
        for p in range(l + 1):
            out[word[:p] + (1,) + word[p:]] += -c
        # derivative of each T_i: T_i -> T_(i+1)
        for p in range(l):
            out[word[:p] + (word[p] + 1,) + word[p + 1:]] += c
    return {w: c for w, c in out.items() if c != 0}

exps = [{(): 1}]
for j in range(1, 6):
    exps.append(D(exps[-1]))
ok1 = all(all(isinstance(c, int) and 1 <= len(w) <= j and sum(w) == j for w, c in exps[j].items())
          for j in range(1, 6))
check("(1) every term of (s d/ds)^j R has integer coefficient, 1 <= l <= j, i1+...+il = j (j <= 5)", ok1)

s = sp.symbols('s')
Tm, Gm, Am = sp.symbols('T G A', commutative=False)
P = Am + s * Tm + s**2 * Gm
Ti = [P]
for i in range(1, 6):
    Ti.append(sp.expand(s * sp.diff(Ti[-1], s)))
check("(1) T_i = (s d/ds)^i P = s T + 2^i s^2 G for i = 1..5",
      all(sp.expand(Ti[i] - (s * Tm + 2**i * s**2 * Gm)) == 0 for i in range(1, 6)))

# numerical check with matrices
mp.mp.dps = 40
import random
random.seed(7)
def rm():
    return mp.matrix([[mp.mpf(random.uniform(-1, 1)) + 1j * mp.mpf(random.uniform(-1, 1)) for _ in range(3)]
                      for _ in range(3)])
A0, T0, G0 = rm(), rm(), rm()
def Pm(sv):
    return A0 + sv * T0 + sv**2 * G0
def Tm_i(i, sv):
    return sv * T0 + (2**i) * sv**2 * G0
def from_expansion(j, sv):
    R = mp.inverse(Pm(sv))
    tot = mp.zeros(3, 3)
    for w, c in exps[j].items():
        M = R
        for i in w:
            M = M * Tm_i(i, sv) * R
        tot += c * M
    return tot
def numeric(j, sv):
    # (s d/ds)^j via the substitution s = e^t: (d/dt)^j of R(e^t) at t = log s, entrywise mp.diff
    t0 = mp.log(sv)
    out = mp.zeros(3, 3)
    for a in range(3):
        for b in range(3):
            out[a, b] = mp.diff(lambda t: mp.inverse(Pm(mp.exp(t)))[a, b], t0, j)
    return out
sv = mp.mpc('0.7', '0.3')
ok_num = True
for j in (1, 2, 3):
    err = mp.mnorm(from_expansion(j, sv) - numeric(j, sv), 1)
    ok_num &= err < mp.mpf(10)**-15
    print(f"INFO j={j}: |expansion - numerical derivative| = {mp.nstr(err, 3)}")
check("(1) expansion matches numerical (s d/ds)^j P^-1 for j = 1, 2, 3 (random 3x3, complex s)", ok_num)

# --- (2) bookkeeping of the product estimate ----------------------------------------------------------------------
ok2 = True
for j in range(0, 7):
    for l in range(0, j + 1) if j == 0 else range(1, j + 1):
        reg, mod = -1, j      # start (s-1; k+j): track regularity offset from s and module order offset from k
        used_b_at = []
        # rightmost inverse first
        used_b_at.append(reg + 1); reg += 1                 # (b): (s'-1; k') -> (s'; k') with s' = s + reg
        for _ in range(l):
            mod -= 1                                        # (a): T_i lowers the module order by one
            used_b_at.append(reg + 1); reg += 1             # (b) at the next regularity
        nc = 0
        while mod > 0 and reg < j:
            mod -= 1; reg += 1; nc += 1                     # (c): (s'; k'+1) -> (s'+1; k')
        ok2 &= (reg == j and mod == 0 and nc == j - l and used_b_at == list(range(0, l + 1)))
        dl = sp.symbols('delta', nonnegative=True)
        power = (l + 1) * (-1 + dl) + l
        ok2 &= sp.simplify(power - (-1 + (l + 1) * dl)) == 0 and (j - l) >= 0
check("(2) path (s-1;k+j) -> (s+j;k): (b) at s,...,s+l, (a) l times, (c) j-l times; power -1+(l+1)delta "
      "<= -1+(j+1)delta", ok2)
# (a): the h-powers: ||T u||_((s';k'),r'+1;+) <= h^-k' h^-2 h^(k'+1) ||u||_((s';k'+1),r';+) = h^-1
k_, = sp.symbols('kp', integer=True),
check("(a) h^(-k') h^(-2) h^(k'+1) = h^(-1)", sp.simplify(-k_ - 2 + (k_ + 1) - (-1)) == 0)
# (b): P^-1 = h^2 P_(h,z)^-1, loss h^(-1-delta): h^(-k') h^2 h^(-1-delta) h^(k') = h^(1-delta) ~ |sigma|^(-1+delta)
dl = sp.symbols('delta')
check("(b) h^(-k') * h^2 * h^(-1-delta) * h^(k') = h^(1-delta)", sp.simplify(-k_ + 2 - 1 - dl + k_ - (1 - dl)) == 0)

# --- (3) norm equivalence after eq. i-b-5-9: sum_(j+|alpha|<=k) h^(-j-|alpha|) ||(hV)^alpha u|| -----------------
ok3 = True
for k in range(0, 6):
    # each term with |alpha| = m appears with h^(-j-m), j = 0..k-m; the largest power is h^(-k) at j = k - m
    for m in range(0, k + 1):
        pw = [-(jj + m) for jj in range(0, k - m + 1)]
        ok3 &= min(pw) == -k and all(p >= -k for p in pw)
check("(3) every term of eq. i-b-1-5 is at most h^-k ||(hV)^alpha u||, with equality at j = k - |alpha|", ok3)

print("DONE, failures:", fails)
sys.exit(1 if fails else 0)
