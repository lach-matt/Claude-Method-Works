#!/usr/bin/env python3
"""light_775.py -- "light never crossed" (item 775 (1)): what the sums say with it and against it.

Units: r_h = 1, the radius of a hole of the README's energy E in five dimensions, so 8 pi G5 E = 3 pi^2.
Exact unless a line says otherwise. Own code; the laws are the textbook ones (Tangherlini's hole in Kruskal's form,
the bending of a sphere of light, linear quantum mechanics).

  Q1  the bridge that never opens is empty space everywhere, its middle too: nothing below nought, and nothing at all
  Q2  no light, and nothing slower, gets from one side of it to the other
  Q3  a one-surface bridge that light does run through asks 4 E below nought, with nothing in it
  Q4  the bill belongs to the way and not to what runs on it: a sphere of rays must turn, whatever the rays carry
  Q5  sharing alone shows nothing at the other side: random states and random doings on one half
  Q6  a quantum that came over and one made there in the same state are the same state: no measurement tells them apart
  Q7  what position n would have to pay, for the README of a person's body (figures READ from the record)

  python3 light_775.py --selftest | --mutants
"""
import sys

import numpy as np
import sympy as sp

MUT = {}


def q1():
    """the vacuum law for ds^2 = -F dU dV + r^2 dOmega_3, U V = -exp(2r)(r-1)/(r+1), F = (r+1)^2 exp(-2r)/r^2"""
    r, U, V = sp.symbols("r U V", real=True)
    P = -sp.exp(2 * r) * (r - 1) / (r + 1)                       # U V as a function of r
    F = (r + 1) ** 2 * sp.exp(-2 * r) / r ** 2
    if MUT.get("Q1"):
        F = F * r
    rp = 1 / sp.diff(P, r)                                       # dr/d(UV)
    n = 3

    def d(g, other):
        """derivative of g(r) * powers handled by hand: d/dU g(r) = g' rp V"""
        return sp.diff(g, r) * rp * other
    rU, rV = rp * V, rp * U
    rUU = d(rp, V) * V                                           # d/dU (rp V)
    rUV = d(rp, U) * V + rp                                      # d/dV (rp V)
    FU, FV = d(F, V), d(F, U)
    lnF_UV = sp.diff(sp.diff(sp.log(F), r) * rp, r) * rp * U * V + sp.diff(sp.log(F), r) * rp
    ruu = -n / r * (rUU - FU / F * rU)
    ruv = -lnF_UV - n / r * rUV
    rth = 2 + 4 / F * ((n - 1) * rU * rV + r * rUV)              # R on the sphere, times its unit metric
    out = []
    for e in (ruu / V ** 2, ruv, rth):
        e = e.subs(U * V, P).subs(U, P / V)
        out.append([abs(sp.N(e.subs({r: x, V: sp.Rational(7, 5)}), 30)) for x in (sp.Rational(3, 10), sp.Rational(11, 10),
                                                                                 sp.Rational(5, 2))])
    return max(float(x) for row in out for x in row), float(F.subs(r, 1))


def q2(tries=400, seed=3):
    """V never falls along anything that keeps to light's pace or under; the far side has V < 0. Largest drop of V met"""
    rng = np.random.default_rng(seed)
    worst, crossed = 0.0, 0
    for _ in range(tries):
        U, V = -rng.uniform(0.2, 3), rng.uniform(0.05, 2)
        for _ in range(300):
            a, b = rng.uniform(0, 0.05, 2)                       # any future step inside the cone: dU >= 0, dV >= 0
            if MUT.get("Q2"):
                b = -b
            U, V2 = U + a, V + b
            worst, V = max(worst, V - V2), V2
            if U * V >= 1:                                       # the crushing middle, r = 0
                break
            crossed += U > 0 and V < 0
    return worst, crossed


def turn(profile, width):
    """-(3/(8 pi G5)) * integral of (r''/r) * area along a ray of unit stretch, in E, for r(x) even about the turn"""
    x = np.linspace(-width, width, 400001)
    r = profile(x)
    rpp = np.gradient(np.gradient(r, x), x)
    f = 3 * rpp / r * 2 * np.pi ** 2 * r ** 3
    return -float(np.sum((f[1:] + f[:-1]) / 2) * (x[1] - x[0])) / (3 * np.pi ** 2)


def q3():
    """the kick: r = 1 + |x|, r'' = 2 delta(x): -(3 * 2 / 1) * 2 pi^2 / (3 pi^2)"""
    jump = sp.Integer(1 if MUT.get("Q3") else 2)
    return float(-(3 * jump) * 2 * sp.pi ** 2 / (3 * sp.pi ** 2))


def q4():
    """rounded turns r = sqrt(w^2 + x^2) + 1 - w out to x = 1: at least 4 E * (what the kick gives) and never above nought.
    And a sphere that comes in and doesn't turn (r falling all the way) asks nothing"""
    bills = []
    for w in (0.3, 0.1, 0.03):
        g = (lambda x, w=w: 1 + (np.sqrt(w * w + x * x) - w) * (-1 if MUT.get("Q4") else 1))
        bills.append(turn(g, 0.9))
    free = turn(lambda x: 2 - x, 0.9)
    return bills, free


def q5(seed=5):
    """the far half's state before and after anything at all done to the near half (a random channel)"""
    rng = np.random.default_rng(seed)
    d, worst = 6, 0.0
    for _ in range(40):
        psi = rng.normal(size=(d, d)) + 1j * rng.normal(size=(d, d))
        psi /= np.linalg.norm(psi)
        k = 4
        g = rng.normal(size=(k * d, d)) + 1j * rng.normal(size=(k * d, d))
        q, _r = np.linalg.qr(g)                                  # Kraus parts of one channel: they add up to one
        ks = [q[i * d:(i + 1) * d] for i in range(k)]
        if MUT.get("Q5"):
            ks = ks[:-1]                                         # not a whole channel: something is thrown away unseen
        before = psi.T @ psi.conj()
        after = sum((m @ psi).T @ (m @ psi).conj() for m in ks)
        worst = max(worst, float(np.abs(after - before).max()))
    return worst


def q6():
    """one quantum moved over by a full swap of tracks, against one made there: overlap of the two far states"""
    d = 5
    a = np.diag(np.sqrt(np.arange(1, d)), 1)
    one = np.zeros(d)
    one[1] = 1
    h = np.kron(a.T, a) + np.kron(a, a.T)
    w, v = np.linalg.eigh(h)
    t = np.pi / 2 * (0.5 if MUT.get("Q6") else 1)
    s = v @ np.diag(np.exp(-1j * t * w)) @ v.conj().T @ np.kron(one, np.eye(d)[0])
    s = s.reshape(d, d)
    rho = s.T @ s.conj()
    return float(np.real(one @ rho @ one))


def q7():
    """a body: E in joules at the two ends (BILL-734.md: 1.8 to 2.3e19, 5 to 7e17), against 70 kg at rest"""
    c = 299792458.0
    rest = (7 if MUT.get("Q7") else 70) * c * c
    return [x / rest for x in (1.8e19, 2.3e19, 5e17, 7e17)]


def checks():
    out = []
    a, f1 = q1()
    out.append(("Q1", "never opened: no matter anywhere (largest part left %.0e), whole at the middle (F = %.3f)" % (a, f1),
                a < 1e-20 and abs(f1 - 4 * np.exp(-2)) < 1e-12))
    w, n = q2()
    out.append(("Q2", "nothing gets across it: steps toward the far side %d, drop of V %.0e" % (n, w), n == 0 and w == 0))
    k = q3()
    out.append(("Q3", "a one-surface way that light runs through: %.3f E" % k, abs(k + 4) < 1e-12))
    b, free = q4()
    out.append(("Q4", "rounded turns %s E, a sphere that needn't turn %.0e" % (", ".join("%.2f" % x for x in b), abs(free)),
                all(x < -3.9 for x in b) and abs(free) < 1e-6))
    s = q5()
    out.append(("Q5", "sharing alone: the far half moves by %.0e" % s, s < 1e-12))
    o = q6()
    out.append(("Q6", "a quantum come over and one made there: overlap %.12f" % o, abs(o - 1) < 1e-10))
    r = q7()
    out.append(("Q7", "a body's bill in rest masses of 70 kg: %.1f to %.1f, or %.2f to %.2f" % tuple(r),
                2.8 < r[0] < 3 and 3.6 < r[1] < 3.7 and 0.07 < r[2] < 0.09 and 0.1 < r[3] < 0.12))
    return out


def main(argv):
    if argv[:1] == ["--mutants"]:
        caught = 0
        names = [c[0] for c in checks()]
        for m in names:
            MUT.clear()
            MUT[m] = True
            bad = [n for n, _t, ok in checks() if not ok]
            caught += m in bad
            print("%-3s %s" % (m, "caught" if m in bad else "NOT CAUGHT"))
        MUT.clear()
        print("mutants caught %d of %d" % (caught, len(names)))
        return 0 if caught == len(names) else 1
    res = checks()
    for n, t, ok in res:
        print("%-4s %-3s %s" % ("ok" if ok else "FAIL", n, t))
    print("%d of %d" % (sum(ok for _n, _t, ok in res), len(res)))
    return 0 if all(ok for _n, _t, ok in res) else 1


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
