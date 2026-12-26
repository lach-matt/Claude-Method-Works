#!/usr/bin/env python3
"""check_752.py -- a skeptic's own sums on BOTH-752.md and LAW-752.md.

Read from the record: E = 4.14e27 hbar c/r_h, N = 2.5e28 bits, r_h = 1.52e9 l5, writes of 3.7e25 to 9.3e28 clocks, 0.39
quanta of glow a clock at an empty mouth.  Units: r_h = c = hbar = 1.
  D1  One quantum in the corridor, position n's sky empty: where does a quantum FOUND outside come from?
  D2  How long light of weight E with N bits is, for the lanes there are, and how many lanes it takes to be out in 20 or
      180 clocks.  So how long PART of it is out and part isn't.
  D3  The clocks.  a: one shape for the mean, the whole goes as sin^2: 64 e-folds.  b: heat, a mouth of weight E against
      one of 2 E: overlap of the two glows.  c: cold, then warm with half a pull.  d: one quantum at a face with a pull.
      e: one quantum at a cold face, by when the light behind it is late by a clock, or by 1e-5 of one.
  D4  The way through with gravity's sign turned: my own tensors, the field equations of F R with F = 1 - p^2 in five
      dimensions, at points picked by hand; and F at the throat.
  D5  The cone in eight dimensions: a wave along the depth of an empty hole drawn out through three flat directions.  The
      cubic term gives each second slope 3 b times Gauss and Bonnet's sum over the directions that are left.
  D6  A share s of E more on a cold mouth with lines: pull 2 sqrt(s).  Gauss and Bonnet's pull r^2/(r^2 + 4a).
  D7  The quantum shares by the heat-kernel count.
  D8  F(p) R - h (dp)^2: in stretched lengths light is only ever closed further if h F + (4/3) F'^2 > 0.
  D9  One still state of the whole, two pictures of gravity: a still superposition can be had with a shape for each
      branch, and also with ONE shape made by the mean.  So stillness alone doesn't tell them apart.
Usage: python3 -B check_752.py [--selftest] [--mutants]
"""
import argparse
import math
import sys

import mpmath as mp
import numpy as np
import sympy as sp

E, N, Q = 4.14e27, 2.5e28, 1.52034e9
WRITES = (3.7e25, 2.2e28, 9.3e28)
MUT = None


def d1():
    out = []
    for G in (0.12, 0.58, 0.97):
        #  outside mode = sqrt(G) corridor + sqrt(1 - G) sky; state: one quantum in the corridor, none in the sky
        amp_corr, amp_sky = 1.0, 0.0 if MUT != "sky" else 1.0
        found = G * amp_corr**2 + (1 - G) * amp_sky**2
        out.append((G, found, G * amp_corr**2 / found))
    ok = all(abs(f - G) < 1e-12 and abs(s - 1) < 1e-12 for G, f, s in out)
    return ok, "found outside with odds %s, and then it came out of the corridor with odds %s" % (
        ", ".join("%.2f" % f for _, f, _ in out), ", ".join("%.0f" % s for *_, s in out))


def d2():
    need = lambda n, W: 3 / math.pi * (N * math.log(2))**2 / (n * W * E)
    rows = [("some 3 lanes of light", 3.0), ("15,800 lines", 15800.0), ("3.6e9 strings", 1.08e10)]
    T = [(s, need(n, 1.0)) for s, n in rows]
    lanes = [3 / math.pi * (N * math.log(2))**2 / (t * E) for t in (20.0, 180.0)]
    if MUT == "short":
        T = [(s, t * 1e-28) for s, t in T]
    ok = min(t for _, t in T) > 1e18
    return ok, "light of E with N bits is at least " + ", ".join("%.0e clocks long (%s)" % (t, s) for s, t in T) + \
        "; out in 20 or 180 clocks takes %.0e or %.0e lanes; the mouth has %.0e cells of size l5" % (*lanes, Q**3)


def d3():
    a = [64 * math.pi / 2 / c for c in (1.0, 0.53)]                   # int sin(pi t/2T) dt = 2T/pi
    #  glow of an empty mouth: spectrum of quanta like x^3/(e^x - 1); weight 2 E: heat and pace down by sqrt 2
    x = [0.01 * (i + .5) for i in range(4000)]
    s = lambda y: y**3 / math.expm1(y) if y < 600 else 0.0
    norm = sum(s(y) for y in x) * .01
    lam = math.sqrt(2)
    bc = sum(math.sqrt(s(y) * lam * s(lam * y)) for y in x) * .01 / norm
    n1, n2 = 0.39, 0.39 / lam
    rate = n1 + n2 - 2 * math.sqrt(n1 * n2) * bc                      # of the odds, not of the amplitude
    b = 1 / rate if MUT != "blind" else 1e9
    c = 1 / (0.39 * 0.5**4)                                           # power as k^7 or so, heat as k
    d = math.log(E)
    e = [(12 * E * u)**(1 / 3) for u in (1e-5, 1.0)]
    ok = 95 < a[0] < 105 and 170 < a[1] < 200 and 12 < b < 45 and 30 < c < 60 and 58 < d < 67 and 5e7 < e[0] < 5e9
    return ok, "one shape: %.0f to %.0f; heat %.0f; cold then warm %.0f; one quantum at a pull %.0f; at a cold" \
        " face %.0e to %.0e" % (*a, b, c, d, *e)


def tensors(diag, xs):
    """Einstein's tensor (all indices down), the bend and the connection of a diagonal metric"""
    n = len(xs)
    G = [[[0] * n for _ in range(n)] for _ in range(n)]
    for i in range(n):
        for j in range(n):
            G[i][i][j] = G[i][j][i] = sp.diff(diag[i], xs[j]) / (2 * diag[i])
        for j in range(n):
            if j != i:
                G[i][j][j] = -sp.diff(diag[j], xs[i]) / (2 * diag[i])
    R = []
    for b in range(n):
        s = 0
        for a in range(n):
            s += sp.diff(G[a][b][b], xs[a]) - sp.diff(G[a][b][a], xs[b])
            s += sum(G[a][a][d] * G[d][b][b] - G[a][b][d] * G[d][b][a] for d in range(n))
        R.append(s)
    scal = sum(R[i] / diag[i] for i in range(n))
    return [R[i] - diag[i] * scal / 2 for i in range(n)], scal, G


def d4():
    t, x, a, b, c = xs = sp.symbols("t x a b c", real=True)
    be = sp.Rational(2, 5)
    X = x / sp.sqrt(x**2 + 1)
    W = (1 + be * X)**sp.Rational(4, 3)
    p = (1 - be * X) / (1 + be * X) if MUT != "field" else (1 - be * X)
    r2 = W * (x**2 + 1)
    g = [-W, W, r2, r2 * sp.sin(a)**2, r2 * sp.sin(a)**2 * sp.sin(b)**2]
    Ein, scal, G = tensors(g, xs)
    F = 1 - p**2
    dp = sp.diff(p, x)
    hess = lambda f: [(sp.diff(f, x, 2) if i == 1 else 0) - G[1][i][i] * sp.diff(f, x) for i in range(5)]
    HF, Hp = hess(F), hess(p)
    boxF, boxp = (sum(H[i] / g[i] for i in range(5)) for H in (HF, Hp))
    kin = sp.Rational(16, 3)
    eqs = [F * Ein[i] - kin * ((dp**2 if i == 1 else 0) - g[i] * dp**2 / g[1] / 2) - HF[i] + g[i] * boxF
           for i in range(3)] + [kin * boxp - p * scal]
    mp.mp.dps = 30
    worst = 0
    for v in ("-1.7", "-0.2", "0.45", "3.1"):
        for q in eqs:
            worst = max(worst, abs(sp.lambdify((x, a, b), q, "mpmath")(mp.mpf(v), mp.mpf("0.7"), mp.mpf("1.1"))))
    F0 = sp.simplify(F.subs(x, 0))
    return worst < 1e-20 and F0 == 0, "left over in the field equations: %s; F at the throat: %s, so there gravity's " \
        "waves have no slope of their own" % (mp.nstr(worst, 2), F0)


def d5():
    m, r, b = sp.symbols("m r b", positive=True)
    f = 1 - m / r**2
    dirs, K = ["t", "r", "1", "2", "3"], {}
    for i in range(5):
        for j in range(i):
            A = {dirs[i], dirs[j]}
            K[frozenset(A)] = (-sp.diff(f, r, 2) / 2 if A == {"t", "r"} else
                               -sp.diff(f, r) / (2 * r) if A & {"t", "r"} else (1 - f) / r**2)

    def gb(left):
        pairs = [frozenset((left[i], left[j])) for i in range(len(left)) for j in range(i)]
        return sp.simplify(8 * sum(K[p] * K[q] for n, p in enumerate(pairs) for q in pairs[:n] if not p & q))
    along, clock = 1 + 3 * b * gb(dirs), 1 + 3 * b * gb(dirs[1:] if MUT != "same" else dirs)
    want = (1 + 216 * b * m**2 / r**8) / (1 - 72 * b * m**2 / r**8)
    return sp.simplify(along / clock - want) == 0, "speed squared along the depth: %s" % sp.simplify(along / clock)


def d6():
    s, u, a, r = sp.symbols("s u a r", positive=True)
    f = 1 - (2 + s) * u + u**2
    face = min(sp.solve(f, u), key=lambda q: float(q.subs(s, 0.01)))
    lead = sp.limit((-u * sp.diff(f, u)).subs(u, face) / sp.sqrt(s), s, 0)
    d = sp.symbols("d")
    pull = sp.solve(2 * r - (r**2 + 4 * a) * d, d)[0] * r / 2        # slope of r^2 (1 - f) + 2a (1 - f)^2 = 2m at f = 0
    want = r**2 / (r**2 + 4 * a) if MUT != "gb" else r**2 / (r**2 + 2 * a)
    return lead == 2 and sp.simplify(pull - want) == 0, "pull/sqrt(s) goes to %s; Gauss and Bonnet's pull %s" % (
        lead, sp.simplify(pull))


def d7():
    bend = math.sqrt(72) / Q**2
    c = 16 * math.pi * math.sqrt(math.pi) / (180 * (4 * math.pi)**2.5)
    walls = [bend * c / a for a in (6, 1.5)]
    heavy = [bend * c * 1e4 / (0.19733e-15 / (rh / Q)) for rh in (8.5e-18, 2.1e-16)]
    rows = dict(first=(1 / Q**2, bend), walls=tuple(walls), loop=(Q**-3,), heavy=tuple(heavy), eight=(Q**-6,))
    if MUT == "orders":
        rows["loop"] = (Q**-2,)
    ok = 4e-19 < rows["first"][0] < rows["first"][1] < 4e-18 and 5e-22 < walls[0] < walls[1] < 3e-21
    ok = ok and 1e-28 < rows["loop"][0] < 1e-27 and 5e-28 < heavy[0] < heavy[1] < 3e-26 and 1e-56 < Q**-6 < 1e-54
    return ok, "; ".join("%s %s" % (k, ", ".join("%.0e" % q for q in v)) for k, v in rows.items())


def d8():
    p = sp.symbols("p", real=True)
    F, h = 1 - p**2, sp.Rational(16, 3) * (1 if MUT != "ghost" else -1)
    kin = sp.simplify(h * F + sp.Rational(4, 3) * sp.diff(F, p)**2)
    return kin == sp.Rational(16, 3), "for the way of D4: %s, above nought: where F > 0 light that closes goes on" \
        " closing, in stretched lengths" % kin


def d9():
    #  a thing with two places, moved between them by g; its weight makes a shape, a pull -u where it is
    g, u, still = 0.3, 0.8, []
    H = np.array([[0, -g], [-g, 0]])
    ev, vec = np.linalg.eigh(H - u * np.eye(2))                      # a shape for each branch: the same cost in each
    v = vec[:, 0]
    still.append((np.linalg.norm((H - u * np.eye(2)) @ v - ev[0] * v), abs(v[0] * v[1])))
    v = np.array([1.0, 1.0]) / math.sqrt(2)                          # one shape, made by the mean of the two
    for _ in range(200):
        mean = np.diag(-u * v**2)
        ev, vec = np.linalg.eigh(H + mean)
        v = vec[:, 0]
    still.append((np.linalg.norm((H + np.diag(-u * v**2)) @ v - ev[0] * v), abs(v[0] * v[1])))
    if MUT == "moves":
        still[1] = (1.0, 0.0)
    return all(a < 1e-9 and b > 0.1 for a, b in still), "both still, both in two places at once: left over " + ", ".join(
        "%.0e" % a for a, _ in still)


CHECKS = [("D1", d1), ("D2", d2), ("D3", d3), ("D4", d4), ("D5", d5), ("D6", d6), ("D7", d7), ("D8", d8), ("D9", d9)]
MUTS = [("sky", "D1"), ("short", "D2"), ("blind", "D3"), ("field", "D4"), ("same", "D5"), ("gb", "D6"),
        ("orders", "D7"), ("ghost", "D8"), ("moves", "D9")]


def run():
    good = True
    for n, fn in CHECKS:
        ok, say = fn()
        good &= bool(ok)
        print("%-4s %s  %s" % ("ok" if ok else "FAIL", n, say))
    return good


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("--selftest", action="store_true")
    ap.add_argument("--mutants", action="store_true")
    a = ap.parse_args()
    good = run()
    if a.selftest or a.mutants:
        for MUT, n in MUTS:
            r = dict(CHECKS)[n]()
            print("%s  mutant %s at %s" % ("caught" if not r[0] else "MISSED", MUT, n))
            good &= not r[0]
    print("all well" if good else "SOMETHING FAILS")
    sys.exit(0 if good else 1)
