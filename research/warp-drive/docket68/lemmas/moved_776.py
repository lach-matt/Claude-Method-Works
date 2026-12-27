#!/usr/bin/env python3
"""moved_776.py -- light here, light there, tied by gravity in a magnetic field (item 776).

Two planes a distance D apart in flat bulk (the strip of LACK-769: half a lone plane's push s each, 8 pi G5 s = 3/l).
Magnetic lines of 676's law (Born and Infeld's) lie on both, across the light's way, of strength b, in units of the most
that the plane's own law lets a field count for. Light runs along z. All first order in the light and in gravity's answer.

Units: hbar = c = 1, the README's radius r_h = 1, so 8 G5 E = 3 pi, and w is a colour (the README's own: 1.03).
Own code. READ from the record: l and r_h at the two ends, the push, E in units of colour. READ from the thread: its G law.

  M1  the thread's number: B* l = 6.026e18 T m for a lone plane, and light turns into gravity by the root of 3 per l
  M2  676's law: both swings of light run at 1/sqrt(1 + b^2) across the lines; how the one with its magnetic side along
      the lines pulls on gravity, for any b (kept energy and push as a check)
  M3  the two still patterns, alike and unlike on the two planes, and the length that carries light over whole
  M4  followed along the way: how much arrives, and how much is ever in the bulk between
  M5  why it doesn't leak: slowed light can't shed gravity's waves; the same light unslowed does
  M6  what the lines weigh, how long and how wide, at both ends of l
  M7  sure for every one of 1e28 quanta: the lines tapered, so that the exact length doesn't matter
  M8  it runs both ways alike, and lines that read the other way over there turn the sign of what arrives
  M9  weak lines: any gap under l will do, and what those lines weigh
  M10 the thread's own answer of the gap (8124303548), solved again, and at a slowed light's pace: it is M3's tie
  M11 the thread's question: a magnet that varies along the sheet as the light does still drives gravity straight across

  Second reader (CHECK-776.md, lemmas/check_776.py): M9 holds only in a space without charges, and the weights in M6
  are for a street of endless width. The page carries the corrected numbers.

  python3 moved_776.py --selftest | --mutants
"""
import math
import sys

import numpy as np
import sympy as sp
from scipy.optimize import brentq

MUT = {}
G, C, MU0 = 6.67430e-11, 299792458.0, 1.25663706212e-6
ELL, RH = (0.667e-9, 10.607e-6), (8.5e-18, 2.1e-16)              # metres (the record)
W0 = 1.03                                                        # the README's own colour (the record)


def m1():
    k = 4 * math.pi * G / (MU0 * C ** 4)                         # light into gravity: angle^2 = k B^2 L^2
    if MUT.get("M1"):
        k *= 2
    bl = math.sqrt(3 * MU0 * C ** 4 / (4 * math.pi * G))         # push = B*^2/mu0 = 3 c^4/(4 pi G l^2)
    return bl, math.sqrt(k) * bl


def m2():
    """from L = -sqrt(-det(eta + h + F)), lines b along x, light along z"""
    b, e, m, s = sp.symbols("b e m s", positive=True)
    h = sp.symbols("tt xx yy zz tz")
    eta = sp.diag(-1, 1, 1, 1)

    def lag(hh, ey, bx, ex=0, by=0):
        f = sp.zeros(4)
        f[2, 0], f[1, 0], f[2, 3], f[3, 1] = ey, ex, bx, by
        return -sp.sqrt(-(eta + hh + f - f.T).det())
    ratio = []
    for q in (lag(sp.zeros(4), s * e, b + s * m), lag(sp.zeros(4), 0, b, s * e, s * m)):
        c = sp.expand(sp.simplify(sp.diff(q, s, 2).subs(s, 0) / 2))
        ratio.append(sp.simplify(-c.coeff(e, 2) / c.coeff(m, 2)))
    hh = sp.zeros(4)
    hh[0, 0], hh[1, 1], hh[2, 2], hh[3, 3], hh[0, 3], hh[3, 0] = s * h[0], s * h[1], s * h[2], s * h[3], s * h[4], s * h[4]
    first = sp.diff(lag(hh, e, b + m), s).subs(s, 0)
    lin = sp.diff(first, e).subs({e: 0, m: 0}) * e + sp.diff(first, m).subs({e: 0, m: 0}) * m
    t = {n: sp.simplify(sp.diff(lin, x) * (1 if n == "tz" else 2)) for n, x in zip(("tt", "xx", "yy", "zz", "tz"), h)}
    u = 1 + b ** 2
    if MUT.get("M2"):
        t["xx"] = -t["xx"]
    k, w = sp.symbols("k w", positive=True)                      # m = k A, e = w A up to one sign, k^2 = u w^2
    on = {m: k, e: -w}
    T = {n: v.subs(on) for n, v in t.items()}
    kept = [sp.simplify((w * T["tt"] - k * T["tz"]).subs(k, sp.sqrt(u) * w)),
            sp.simplify((w * T["tz"] - k * T["zz"]).subs(k, sp.sqrt(u) * w))]
    tr = -T["tt"] + T["xx"] + T["yy"] + T["zz"]
    x = T["tt"] ** 2 + T["xx"] ** 2 + T["yy"] ** 2 + T["zz"] ** 2 - 2 * T["tz"] ** 2 - tr ** 2 / 3
    x = sp.simplify(x.subs(w, k / sp.sqrt(u)) * u ** 3 / (b ** 2 * k ** 2))
    return ratio, kept, sp.simplify(x - sp.Rational(2, 3) * (u ** 2 + u + 1))


def pattern(b, w, l, D, sign):
    """the wave number along z of the alike (+1) or unlike (-1) pattern: k^2 = w^2 + q^2, gravity dying off as e^(-q y)"""
    u = 1 + b * b
    g = (u * u + u + 1) / (u ** 1.5 * l)
    if MUT.get("M3"):
        g *= 2
    q = brentq(lambda q: b * b * w * w - q * q + b * b * (w * w + q * q) * g / q * (1 + sign * math.exp(-q * D)),
               1e-9 * b * w, 3 * b * w + 9 / l, xtol=1e-15, rtol=1e-15)
    return math.sqrt(w * w + q * q)


def law(b, w, D):
    """the length for a whole passage, in l"""
    u = 1 + b * b
    return math.pi * u * math.exp(b * w * D) / (b * (u * u + u + 1))


def m3():
    worst = 0.0
    for l in (1e6, 1e8):
        for b in (0.05, 0.25, 1.0):
            for D in (0.0, 1.0, 3.8):
                for w in (W0, 4 * W0):
                    if b * w * D > 5:                            # the two roots then differ by less than the arithmetic
                        continue
                    L = math.pi / (pattern(b, w, l, D, 1) - pattern(b, w, l, D, -1)) / l
                    worst = max(worst, abs(L / law(b, w, D) - 1))
    return worst, [law(0.25, w, 0.0) for w in (0.3, 1.03, 4.0)]


def matrix(b1, b2, w, l, D, slowed=True, box=24.0, dy=0.05):
    """light on two planes and gravity in the bulk between and beside them, along z: i d/dz (A1, A2, h) = -M (A1, A2, h)"""
    y = np.arange(-box, box + dy / 2, dy)
    n = len(y)
    i1, i2 = int(np.argmin(abs(y + D / 2))), int(np.argmin(abs(y - D / 2)))
    M = np.zeros((n + 2, n + 2))
    idx = np.arange(n)
    M[idx + 2, idx + 2] = -2 / dy ** 2 / (2 * w)
    M[idx[:-1] + 2, idx[1:] + 2] = M[idx[1:] + 2, idx[:-1] + 2] = 1 / dy ** 2 / (2 * w)
    for a, (b, i) in enumerate(((b1, i1), (b2, i2))):
        M[a, a] = b * b * w / 2 if slowed else 0.0
        M[a, i + 2] = M[i + 2, a] = b * math.sqrt(1.5 / l) / math.sqrt(dy)
    return M, y


def run(M, start, zs):
    v, U = np.linalg.eigh(M)
    c = U.T @ start
    return np.array([U @ (np.exp(1j * v * z) * c) for z in zs])


def m4():
    b, w, l, D = 0.5, 1.0, 400.0, 1.0
    M, y = matrix(b, b, w, l, D)
    s = np.zeros(len(M))
    s[0] = 1
    if MUT.get("M4"):
        M[1, :] = M[:, 1] = 0
    L0 = math.pi * l * math.exp(b * w * D) / (3 * b)             # first order in b: this matrix is
    zs = np.linspace(0, 1.4 * L0, 1500)
    psi = run(M, s, zs)
    there, bulk = abs(psi[:, 1]) ** 2, (abs(psi[:, 2:]) ** 2).sum(1)
    i = int(np.argmax(there))
    return there[i], zs[i] / L0, bulk.max(), 1.5 / (b * w * l)


def m5():
    """the same light and lines, once slowed by the lines and once not: what is still light after a while"""
    b, w, l, D, out = 0.5, 1.0, 300.0, 0.2, []
    for slowed in (True, bool(MUT.get("M5"))):
        M, y = matrix(b, b, w, l, D, slowed, box=80.0, dy=0.1)
        s = np.zeros(len(M))
        s[0] = 1
        psi = run(M, s, [150.0])[0]
        out.append(float((abs(psi[:2]) ** 2).sum()))
    return out


def m6(D=3.8, blue=1.0):
    """b chosen so that the lines weigh least, 1/(w D); a bundle 3/(b w) across (assumed)"""
    w = W0 * blue
    b = min(1.0, 1 / (w * D))
    out = []
    for l, r in zip(ELL, RH):
        L, wide = law(b, w, D) * l, 3 / (b * w)
        push = 3 / (l / r) / (8 * math.pi)                       # half push times G5, per r_h
        e = (math.sqrt(1 + b * b) - 1) * push * (L / r) * wide ** 2 / (3 * math.pi / 8)
        if MUT.get("M6"):
            e *= 10
        field = b * math.sqrt(3 * MU0 * C ** 4 / (8 * math.pi * G)) / l
        out.append((b, L, wide * r, 2 * e, field, L / C))
    return out


def m7():
    """one strength falls through the other's: failure e^(-2 pi J^2/rate). Checked by steps, then the length for 1e-30"""
    J, rate = 1.0, 2.2
    if MUT.get("M7"):
        J = 1.3
    T, n = 400.0, 400001
    t = np.linspace(-T, T, n)
    dt = t[1] - t[0]
    v = np.array([1, 0], complex)
    for x in t[:-1] + dt / 2:
        d = rate * x / 2
        o = math.hypot(d, J)
        c, s = math.cos(o * dt), math.sin(o * dt) / o
        v = np.array([(c - 1j * s * d) * v[0] - 1j * s * J * v[1], -1j * s * J * v[0] + (c + 1j * s * d) * v[1]])
    got, want = abs(v[0]) ** 2, math.exp(-math.pi * 2 * 1.0 / rate)
    need = 30 * math.log(10) / (2 * math.pi)                     # J^2/rate
    return got, want, 2 * 10 * need / (math.pi / 2)              # swept over ten J each way, in lengths of M3


def m8():
    b, w, l, D = 0.5, 1.0, 400.0, 1.0
    L = math.pi * l * math.exp(b * w * D) / (3 * b)
    amp = {}
    for name, bb in (("alike", b), ("turned", -b)):
        M, _y = matrix(b, bb, w, l, D)
        if MUT.get("M8") and name == "turned":
            M, _y = matrix(b, b, w, l, D)
        for a, z in ((0, 1), (1, 0)):
            s = np.zeros(len(M))
            s[a] = 1
            amp[name, a] = run(M, s, [0.6 * L])[0][z]
    return amp


def m9():
    """lines so weak that light isn't slowed out of step: a whole turn through gravity, here to there"""
    out = []
    for l, r in zip(ELL, RH):
        lam = r / W0
        b = 0.5 * lam / l * (100 if MUT.get("M9") else 1)
        L = math.pi * l / (math.sqrt(3) * b)
        out_of_step = b * b / 2 * L / lam
        wide = 3 * math.sqrt(lam * L)
        e = 2 * (b * b / 2) * 3 / (l / r) / (8 * math.pi) * (L / r) * (wide / r) ** 2 / (3 * math.pi / 8)
        out.append((b, L, wide, e, out_of_step))
    return out


def m10():
    """h(D)/J for a wave of depth number p, with the bulk's reach l outside: the thread's formula, and my own solving"""
    import mpmath as mp
    out = []
    for p, l in ((mp.mpc(0.7), 10), (mp.mpc(0, 0.26), 10), (mp.mpc(0, 0.26), mp.mpf(1e8))):
        q, D = mp.im(p), mp.mpf(3.8)
        if q:
            x = q * l
            y = -q * (1 - 3 / (2 * x) if x > 1e4 else mp.besselk(1, x) / mp.besselk(2, x))
        else:
            y = p * mp.hankel1(1, p * l) / mp.hankel1(2, p * l)
        theirs = 1 / ((p - y ** 2 / p) * mp.sin(p * D) + 2 * y * mp.cos(p * D))
        c, s = mp.cos(p * D), mp.sin(p * D)
        r = -y if MUT.get("M10") else y
        v = mp.lu_solve(mp.matrix([[r, p], [r * c + p * s, r * s - p * c]]), mp.matrix([1, 0]))
        out.append((abs(v[0] * c + v[1] * s - theirs), abs(theirs * 2 * q * mp.e ** (q * D)) if q else None))
    return float(max(v[0] for v in out)), float(out[2][1])


def m11():
    """lines along z varying as cos(Kx), light along x with its magnetic side along z: the stress left with no push
    along the sheet at K = k, its trace taken out, and the push on the magnet's currents"""
    x, t, k, K, B, b = sp.symbols("x t k K B b", positive=True)
    f = B * sp.cos(K * x) * b * sp.cos(k * (x - t))
    push = sp.simplify(-(sp.diff(f, t) + sp.diff(f, x)))
    mean = sp.simplify(sp.integrate(sp.expand_trig(f.subs(K, k)), (x, 0, 2 * sp.pi / k)) * k / (2 * sp.pi))
    one = sp.simplify(mean / (B * b * sp.cos(k * t)))
    s = [one, one, one if MUT.get("M11") else -one]              # lines pull along themselves and push across
    return [sp.simplify(v - sum(s) / 3) for v in s], sp.simplify(push - B * K * b * sp.sin(K * x) * sp.cos(k * (t - x)))


def checks():
    o = []
    bl, a = m1()
    o.append(("M1", "B* l = %.3e T m; angle per l at B*: %.6f" % (bl, a), abs(bl / 6.026e18 - 1) < 1e-4 and abs(a - 3 ** .5) < 1e-9))
    ratio, kept, x = m2()
    b = sp.Symbol("b", positive=True)
    o.append(("M2", "slowness squared %s and %s; energy and push kept: %s; pull on gravity off by %s" % (*ratio, kept, x),
              all(sp.simplify(r - 1 - b ** 2) == 0 for r in ratio) and kept == [0, 0] and x == 0))
    w, c = m3()
    o.append(("M3", "the law against the exact roots: worst %.0e; one length for all colours if near: %s l" % (
        w, ", ".join("%.3f" % v for v in c)), w < 2e-3 and max(c) - min(c) < 1e-12))
    t, z, bulk, own = m4()
    o.append(("M4", "arrives: %.4f, at %.3f of the length; ever in the bulk: at most %.4f (about 1.5 l/(b w): %.4f)" % (
        t, z, bulk, own), t > 0.97 and abs(z - 1) < 0.05 and bulk < 5 * own))
    s, f = m5()
    o.append(("M5", "still light after 150: slowed %.4f, not slowed %.3f" % (s, f), s > 0.97 and f < 0.8))
    m = m6()
    o.append(("M6", "; ".join("b %.2f, %.1e m long, %.1e m wide, %.1f E, %.1e T, %.0e s" % v for v in m),
              8 < m[0][3] < 11 and abs(m[0][3] / m[1][3] - 1) < 1e-9))
    g, want, n = m7()
    o.append(("M7", "missed by a taper: %.4f, by the rule %.4f; for 1 in 1e30 it takes %.0f lengths" % (g, want, n),
              abs(g - want) < 0.003 and 60 < n < 160))
    a = m8()
    one = abs(a["alike", 0] - a["alike", 1])
    flip = abs(a["alike", 0] + a["turned", 0])
    o.append(("M8", "over less back %.0e; with the lines turned over there: sum %.0e" % (one, flip), one < 1e-9 and flip < 1e-9))
    q = m9()
    o.append(("M9", "; ".join("b %.0e, %.1e m long, %.0e m wide, %.0e E" % v[:4] for v in q) + "; out of step by %.2f" % q[0][4],
              q[0][4] < 0.6 and q[0][3] > 1e5))
    d, tie = m10()
    o.append(("M10", "the thread's gap answer against my own: %.0e; at a slowed light's pace it is e^(-qD)/2q to %.0e" % (
        d, abs(tie - 1)), d < 1e-12 and abs(tie - 1) < 1e-6))
    s, push = m11()
    o.append(("M11", "magnet that varies with the light: stress across the sheet without trace %s; push on its currents "
              "as expected: %s" % (s, push == 0), s == [sp.Rational(1, 3), sp.Rational(1, 3), -sp.Rational(2, 3)]
              and push == 0))
    return o


def main(argv):
    if argv[:1] == ["--mutants"]:
        names = [c[0] for c in checks()]
        caught = 0
        for n in names:
            MUT.clear()
            MUT[n] = True
            bad = [k for k, _t, ok in checks() if not ok]
            caught += n in bad
            print("%-3s %s" % (n, "caught" if n in bad else "NOT CAUGHT"))
        MUT.clear()
        print("mutants caught %d of %d" % (caught, len(names)))
        return int(caught != len(names))
    if argv[:1] == ["--table"]:
        for D in (1.0, 3.8, 8.4, 100.0):
            for blue in (1.0, 4.0):
                print(D, blue, ["b %.3f L %.1e wide %.1e %.2f E %.1e T %.0e s" % v for v in m6(D, blue)])
        return 0
    res = checks()
    for n, t, ok in res:
        print("%-4s %-3s %s" % ("ok" if ok else "FAIL", n, t))
    print("%d of %d" % (sum(k for _n, _t, k in res), len(res)))
    return int(not all(k for _n, _t, k in res))


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
