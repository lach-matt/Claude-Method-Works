#!/usr/bin/env python3
"""lit_750.py -- the small sums behind lit_750.md (literature: where a tension along a corridor could come from).

COMPUTED here: S1..S9 below, by exact algebra (sympy) or plain numbers.
READ (not computed): the formulas taken from print, each named where it is used.
ASSUMED: Einstein's law, five dimensions counted with time, a round still face, natural units hbar = c = k_B = 1,
G5 = l5^3; the mouth E = 1.54e19 J, r_h = 8.5e-18 m (the other reading 6.1e17 J, 2.1e-16 m), as in the record's
lemmas/cold_748.py; r_h/l5 = 1.5e9.  "All of a face's entropy is sharing" is a hypothesis wherever it is used.

  python3 lit_750.py             print the results
  python3 lit_750.py --selftest  all checks must pass, every mutant must fail
"""
import math
import random
import sys

import sympy as sp

HC = 3.16152677e-26                     # hbar c, J m
E1, R1, E2, R2 = 1.54e19, 8.5e-18, 6.1e17, 2.1e-16
X = 1.5e9                               # r_h / l5
r, G, N, T, L, n, a = sp.symbols("r G N T L n a", positive=True)


def s1(bad=False):
    """Cold by a cloud of strings, READ 1408.4611 eqs 27, 33: 2a = n(n-1) r^(n-2), n = D-2, T^t_t = a/r^n, 8 pi G = 1."""
    m = sp.symbols("m", real=True)
    f = 1 - 2 * m / ((n - 1) * r**(n - 1)) - 2 * a / (n * r**(n - 2))
    slope = sp.diff(f, r).subs(m, sp.solve(sp.Eq(f, 0), m)[0])
    acold = n * (n - 1) * r**(n - 2) / 2
    ok = sp.simplify(slope.subs(a, acold)) == 0
    rho5 = (acold / r**n).subs(n, 3) / (8 * sp.pi * G)
    ok = ok and sp.simplify(rho5 - (2 if bad else 3) / (8 * sp.pi * G * r**2)) == 0
    F = sp.simplify(rho5 * 2 * sp.pi**2 * r**3)
    ok = ok and sp.simplify(F - 3 * sp.pi * r / (4 * G)) == 0
    f4 = f.subs({n: 2, a: 1})
    ok = ok and sp.simplify(f4 + 2 * m / r) == 0         # four dimensions: a = 1 leaves f = -2m/r, no still outside
    return ok, "5D cold: density 3/(8 pi G r^2), whole pull 3 pi r/(4 G); in 4D no cloud of strings makes a cold face"


def s2(bad=False):
    """Pull per shared bit if the face's entropy A/4G is all sharing: F = 3 S/(2 pi r^2)."""
    S = 2 * sp.pi**2 * r**3 / (4 * G)
    F = 3 * sp.pi * r / (4 * G)
    c = sp.simplify(F * r**2 / S)
    ok = sp.simplify(c - (1 if bad else sp.Rational(3, 2)) / sp.pi) == 0
    Tempty = 1 / (2 * sp.pi * r)
    ok = ok and sp.simplify(F - Tempty * sp.diff(S, r)) == 0          # F = (heat of the EMPTY mouth) dS/dr
    out = []
    for E, R in ((E1, R1), (E2, R2)):
        bits = 4 * math.pi / 3 * E * R / HC / math.log(2)
        force = 2 * E / R
        out.append((bits, force, force / bits, float(c) * math.log(2) * HC / R**2))
    ok = ok and all(abs(o[2] / o[3] - 1) < 1e-9 for o in out)
    return ok, "F r^2/S = 3/(2 pi) = %.4f; per bit %.3f hbar c/r^2 = %.2e N and %.2e N (bits %.2e, %.2e)" % (
        float(c), float(c) * math.log(2), out[0][2], out[1][2], out[0][0], out[1][0])


def s3(bad=False):
    """The last string added brings 2 pi T r^2; the mean one a third.  Maxwell: dS/dN at rest = T dr/dT_H at fixed N."""
    rN = 4 * G * N * T / (3 * sp.pi)
    S = sp.pi**2 * r**3 / (2 * G)
    last = sp.simplify(sp.diff(S.subs(r, rN), N).subs(N, 3 * sp.pi * r / (4 * G * T)))
    r0 = sp.symbols("r0", positive=True)
    TH = (1 - r0 / r) / r / (2 * sp.pi)                 # k = (1/r)(1 - rho/rho_c), rho/rho_c = r0/r at fixed N
    probe = sp.simplify(T / sp.diff(TH, r).subs(r, r0))
    ok = sp.simplify(last - 2 * sp.pi * T * r**2) == 0 and sp.simplify(probe - 2 * sp.pi * T * r0**2) == 0
    mean = sp.simplify((S / N).subs(N, 3 * sp.pi * r / (4 * G * T)))
    ok = ok and sp.simplify(mean - (sp.pi if bad else 2 * sp.pi / 3) * T * r**2) == 0
    return ok, "last string: 2 pi T r^2 nats; on average (2 pi/3) T r^2"


def s4(bad=False):
    """READ 1312.5682 eq 2.11: a string through a horizon of size R, AdS_(d+1): S = R^2/(alpha'(d-1)) = 2 pi R^2 T/(d-1).
    A cold face in D dimensions: (D-2)(D-3) S = 4 pi F r^2.  The two factors agree in one dimension only."""
    D = sp.symbols("D", positive=True)
    one = 2 * sp.pi / (D - 2)                           # d - 1 = D - 2
    cold = 4 * sp.pi / ((D - 2) * (D - 3))
    sol = sp.solve(sp.Eq(one, cold), D)
    ok = sol == [4 if bad else 5]
    return ok, "2 pi/(d-1) and the mean 4 pi/((D-2)(D-3)) agree only for D = %s; no reason known: taken as chance" % sol


def s5(bad=False):
    """Static pair at strong coupling, READ hep-th/9803002, 1105.5144: V = -4 pi^2 sqrt(lam)/(Gamma(1/4)^4 L);
    sharing sqrt(lam)/3 (1307.1132 eq 6).  Pull times L^2 for a shared nat.  Weak: lam/(4 pi) -> 0, S -> ln N."""
    c = 3 * 4 * math.pi**2 / math.gamma(0.25)**4
    ok = abs(c - (0.5 if bad else 0.6854)) < 1e-3
    return ok, "F L^2/S = %.4f (needed at a cold mouth: %.4f, with r for L)" % (c, 1.5 / math.pi)


def s6(bad=False):
    """A tube of horizon of length L in flat 5D: READ hep-th/0309190 eqs 56, 58: dm = T dS + tau dL, 2m = 3TS + tau L."""
    r0 = sp.symbols("r0", positive=True)
    S = sp.symbols("S", positive=True)
    rs = sp.sqrt(G * S / (sp.pi * L))                   # S = pi r0^2 L/G
    m = rs * L / (2 * G)
    tau = sp.diff(m, L)
    TH = 1 / (4 * sp.pi * rs)
    ok = sp.simplify(tau * L - TH * S * (2 if bad else 1)) == 0
    ok = ok and sp.simplify(2 * m - 3 * TH * S - tau * L) == 0
    ratio = sp.simplify((tau.subs(S, sp.pi * r0**2 * L / G)) / (3 * sp.pi * r0 / (4 * G)))
    ok = ok and sp.simplify(ratio - 1 / (3 * sp.pi)) == 0
    return ok, "tau L = T S exactly; tau = r0/(4G), %.3f of what a cold mouth of the same radius needs" % float(ratio)


def s7(bad=False):
    """How many strings fit side by side, thickness T^(-1/2) (READ hep-th/0012260 eq 21, there in 4D)."""
    # N (4 pi/3) T^(-3/2) < 2 pi^2 r^3 with N T = (3 pi/4) r / l5^3 : T > (2 r^2)^(-2/5) in units of l5
    Tmin = (2 * X**2)**(-0.4)
    Nmax = 0.75 * math.pi * X / Tmin
    lhs = Nmax * 4 * math.pi / 3 * Tmin**-1.5
    ok = abs(lhs / (2 * math.pi**2 * X**3) - 1) < 1e-9
    Nmin = 0.75 * math.pi * X                           # tension 1/l5^2
    t1 = 1.5 * math.log(2) / math.pi                    # T r^2 if every string stands for one bit
    thick = t1**-0.5
    ok = ok and abs(Nmin - 3.53e9) < 2e7 and abs(math.log10(Nmax) - (15 if bad else 17)) < .1 and 1.7 < thick < 1.8
    return ok, "from %.1e strings of tension 1/l5^2 to %.1e of %.1e/l5^2; one a bit would be %.2f r_h thick" % (
        Nmin, Nmax, Tmin, thick)


def s8(bad=False):
    """READ 1611.05821 eq 19: chi <= mean K - sum p S (vacuum taken off).  With mean K = 0 a message is at most the mean
    drop of the words' entropy below the vacuum's.  Checked on 400 random sets of states with a thermal 'vacuum'."""
    import numpy as np
    rng = np.random.default_rng(3)
    d = 5
    K0 = np.sort(rng.uniform(0, 3, d))
    sig = np.exp(-K0) / np.exp(-K0).sum()
    K = np.diag(-np.log(sig))

    def ent(p):
        w = np.linalg.eigvalsh(p)
        w = w[w > 1e-14]
        return float(-(w * np.log(w)).sum())
    S0 = ent(np.diag(sig))
    worst, seen = 1e9, 0
    while seen < 400:
        words, p = [], rng.dirichlet(np.ones(4))
        for _ in range(4):
            v = rng.normal(size=(d, 2)) + 1j * rng.normal(size=(d, 2))
            rho = v @ v.conj().T
            words.append(rho / np.trace(rho).real)
        ke = [np.trace(K @ w).real - np.trace(K @ np.diag(sig)).real for w in words]
        lo = np.diag(np.eye(d)[0 if np.mean(ke) > 0 else d - 1])
        kl = np.trace(K @ lo).real - np.trace(K @ np.diag(sig)).real
        mk = sum(q * k for q, k in zip(p, ke))
        if mk * kl >= 0:
            continue
        t = mk / (mk - kl)
        words = [(1 - t) * w + t * lo for w in words]   # now the mean of K is the vacuum's
        avg = sum(q * w for q, w in zip(p, words))
        chi = ent(avg) - sum(q * ent(w) for q, w in zip(p, words))
        bound = -sum(q * (ent(w) - S0) for q, w in zip(p, words))
        worst = min(worst, bound - chi)
        seen += 1
    ok = worst > (1.0 if bad else -1e-9)
    return ok, "chi <= mean drop of entropy, smallest margin %.3f over %d random sets" % (worst, seen)


def s9(bad=False):
    """A quantity that is never negative and has mean nought gives nought on the state (1703.10656, eq 5.17)."""
    random.seed(1)
    worst = 0.0
    for _ in range(200):
        ev = [0.0] + [random.uniform(.1, 2) for _ in range(5)]
        if bad:
            ev[1] = -1.0
        amp = [random.gauss(0, 1) for _ in ev]
        neg = [i for i, e in enumerate(ev) if e < 0]
        if neg:                                         # one negative value: mean nought, not the vacuum
            pos = sum(e * x * x for e, x in zip(ev, amp) if e > 0)
            amp[neg[0]] = math.sqrt(pos)
        else:
            amp = [amp[0]] + [0.0] * 5                  # the only way to mean nought
        mean = sum(e * x * x for e, x in zip(ev, amp))
        worst = max(worst, abs(mean), math.sqrt(sum((e * x)**2 for e, x in zip(ev, amp))))
    return worst < 1e-9, "mean nought forces the state itself to be one that has none (largest leftover %.1e)" % worst


CHECKS = [s1, s2, s3, s4, s5, s6, s7, s8, s9]


def main():
    test = "--selftest" in sys.argv
    good = True
    for f in CHECKS:
        ok, say = f()
        good = good and ok
        print("%s %-3s %s" % ("PASS" if ok else "FAIL", f.__name__.upper(), say))
        if test:
            caught = not f(bad=True)[0]
            good = good and caught
            print("     mutant of %s: %s" % (f.__name__.upper(), "caught" if caught else "NOT CAUGHT"))
    print("all good" if good else "SOMETHING FAILED")
    return 0 if good else 1


if __name__ == "__main__":
    sys.exit(main())
