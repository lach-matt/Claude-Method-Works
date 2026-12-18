#!/usr/bin/env python3
"""R2-AB, unit RR58, finding RR58m1: the step 'n_Phi <= t s (k3(mu) a_Phi E + k3(nu) r_Phi R)' of the proof of
lem:tl5-hfq-theta, modelled exactly with rationals.

Model (read from the text, not tested by this script): Phi = D^2 Psi_B, order |B|+2, a_Phi = mu^(-(|B|+4)/2),
r_Phi = nu^(-(|B|+4)/2). Its nonlinear part is N_B + sum_{J != B} Q_BJ (N_J + H D^2 Psi_J), the couplings Q_BJ nonzero
only for |J| < |B|. A monomial of N_J has b background letters, q >= 2 solution factors, orders adding up to at most
|J| - b + 2, each factor a low quantity (order <= N - 2). Every factor other than the one of largest order is <= s.

What is tested (exact arithmetic; mu = m^2, nu = n^2 with m, n rational, so half-integer powers are rational):
 (1) over every order profile the largest factor Phi' satisfies a_Phi' <= mu^((b+|B|-|J|)/2) a_Phi, with equality
     attained for each (B, J, b): the repaired bound is true and sharp;
 (2) the text's bound a_Phi' <= mu^(b/2) a_Phi holds but is not sharp for |J| < |B|;
 (3) summing with the repaired bounds and a stand-in for eq:tl5-hfs-sum gives exactly the B-term of k3(mu), k3(nu);
     summing with only the text's bounds gives a strictly larger constant whenever mu < 1 and some ||Q_BJ|| > 0;
 (4) negative controls: a bound one half-power stronger than the repaired one fails (1); a coupling with
     |J| > |B| would make its weight decrease in the argument of k3, which the proof's first sentence uses.
 (3) is bookkeeping (distributivity) and illustrates the gap; (1) and (2) are the substantive part.
"""
from fractions import Fraction as F
from itertools import combinations_with_replacement
import random

random.seed(58)

def pw(s, k):            # s^k, k integer (s = sqrt(mu))
    return s ** k

def profiles(J, b, N):
    """order tuples (sorted) of q = 2 or 3 solution factors, orders adding to at most J - b + 2, each <= N - 2"""
    out = []
    top = J - b + 2
    for q in (2, 3):
        for t in combinations_with_replacement(range(0, min(top, N - 2) + 1), q):
            if sum(t) <= top:
                out.append(t)
    return out

def check_bounds(N, m, weight):
    """weight(B, J, b) -> exponent k with the claimed bound a_Phi' <= m^k a_Phi; returns (all hold, all sharp)"""
    ok, sharp = True, True
    for B in range(0, N - 3):                      # |B| <= N - 4
        aPhi = pw(1 / m, B + 4)                    # mu^(-(|B|+4)/2) = m^-(|B|+4)
        for J in range(0, B + 1):
            for b in range(0, J + 1):
                worst = F(0)
                for prof in profiles(J, b, N):
                    o = max(prof)
                    worst = max(worst, pw(1 / m, o + 2))
                bound = pw(m, weight(B, J, b)) * aPhi
                if worst > bound:
                    ok = False
                if worst != bound:
                    sharp = False
    return ok, sharp

m = F(1, 3)          # mu = 1/9
for N in (4, 5, 6, 7):
    ok, sharp = check_bounds(N, m, lambda B, J, b: b + B - J)
    assert ok and sharp, (N, 'repaired bound')
    ok2, sharp2 = check_bounds(N, m, lambda B, J, b: b)
    assert ok2, (N, 'text bound must hold')
    if N >= 5:                                     # some |J| < |B| exists
        assert not sharp2, (N, 'text bound should not be sharp')
    # negative control: a bound one half-power stronger than the repaired one must fail somewhere
    okd, _ = check_bounds(N, m, lambda B, J, b: B - J + b + 1)
    assert not okd, (N, 'over-strong control must fail')
print('(1)-(2) bounds: repaired sharp, text bound true and not sharp, over-strong control fails')

# (3) the constants. c(n, s) stands for the left side of eq:tl5-hfs-sum: sum over monomials of nu_m s^(b/2) s0^(q-2)
#     with random nonnegative background norms nu_m; ||Q_BJ|| random, nonzero only for |J| < |B|.
def k3_B(B, s, cvals, Q):
    """(5/8) of the |C| = B term of k3^natural(s^2): c_B(s) + sum_{J<B} s^(B-J) ||Q_BJ|| (c_J(s) + 1)"""
    return cvals[B](s) + sum(pw(s, B - J) * Q[(B, J)] * (cvals[J](s) + 1) for J in range(B))

def make_c(n):
    mons = [(F(random.randint(0, 9), 7), random.randint(0, n), random.randint(2, 3)) for _ in range(6)]
    s0 = F(1, 16)
    return (lambda s, mons=mons: sum(nu * pw(s, b) * s0 ** (q - 2) for nu, b, q in mons)), mons

for trial in range(200):
    Bmax = random.randint(1, 4)
    cvals, monsets = {}, {}
    for n in range(Bmax + 1):
        cvals[n], monsets[n] = make_c(n)
    Q = {(B, J): F(random.randint(0, 5), 3) for B in range(Bmax + 1) for J in range(B)}
    mu_s, nu_s = F(random.randint(1, 9), 10), None
    nu_s = mu_s + (1 - mu_s) * F(random.randint(0, 10), 10)       # mu <= nu <= 1
    B = Bmax
    # the bound of n_Phi / (t s) on the E part, term by term, with the repaired factors
    rep = sum(nu * pw(mu_s, b) * F(1, 16) ** (q - 2) for nu, b, q in monsets[B])
    for J in range(B):
        inner = sum(nu * pw(mu_s, b + B - J) * F(1, 16) ** (q - 2) for nu, b, q in monsets[J]) + pw(mu_s, B - J)
        rep += Q[(B, J)] * inner
    assert rep == k3_B(B, mu_s, cvals, Q)
    # with only the text's factors
    txt = sum(nu * pw(mu_s, b) * F(1, 16) ** (q - 2) for nu, b, q in monsets[B])
    for J in range(B):
        txt += Q[(B, J)] * (sum(nu * pw(mu_s, b) * F(1, 16) ** (q - 2) for nu, b, q in monsets[J]) + 1)
    assert txt >= rep
    if mu_s < 1 and any(Q[(B, J)] > 0 for J in range(B)):
        assert txt > rep
    # monotonicity of the B-term of k3 in its argument (used: mu <= nu gives k3(mu) <= k3(nu))
    assert k3_B(B, mu_s, cvals, Q) <= k3_B(B, nu_s, cvals, Q)
print('(3) repaired sum equals the k3 term; text-only sum strictly larger for mu < 1 with a coupling; k3 monotone')

# (4) a coupling with |J| > |B| (absent by the definition of the couplings) would make the weight decrease in s
s1, s2 = F(1, 4), F(1, 2)
assert pw(s1, 1 - 2) > pw(s2, 1 - 2)            # s^(|B|-|J|) with |B| - |J| = -1 decreases: monotonicity would fail
print('(4) controls behave as expected')
print('rr58_c6_coupling_weights: all assertions passed')
