#!/usr/bin/env python3
"""throat_width.py -- item 735: how long the wormhole lasts, by how wide its throat is.

M, 735: "please consider how wormhole lasts considering that in our model the white hole is just a mouth of a wormhole".
The page is WORMHOLE-LASTS-735.md.

The object (exact, ONE-SURFACE-5D-726.md): ds2 = -f dt2 + d rho2/f + R2 dOmega, R2 = rho2 + a2, f = 1 - 1/R2.  Units: the
mouth's size r_h = 1; a clock is r_h/c.  a is the throat's least size.  a < 1: two surfaces, k = sqrt(1 - a2) the pull at
either.  a = 1: one surface, k = 0.  a > 1: open both ways.  A second family, TF, is that page's section 1.  *Stirred* by
B: one quantum in gives 1 + B out at the far mouth.  E is the hole's energy, 4.1e27 hbar c/r_h (a body).
  W1 (exact) Light on our plane obeys psi'' + (w2 - l(l+1) f/R2) psi = 0 in x, dx = d rho/f.  If a >= 1 then f is
     never negative, light keeps the sign of its energy from end to end, and nothing is stirred: B = 0.  This takes a
     shape that has stood still for all time and an empty start (check_735.py, A4).
  W2 (exact) As a goes to 1 the inside becomes w2 + l(l+1) k2/cosh2(k x).  For whole l that hill sends nothing back.  So
     what is stirred goes faster than the inside closes.
  W3 (computed) At w = k, B goes as k^4.
  W4 (computed) Energy that empty space brings out at the far mouth in a clock, in light on our plane, and how long E
     lasts, for throats from 0.2 to 0.99; with the hill outside counted.  Both families.
  W5 (computed) The same for a spinless wave of the bulk, times five.
  W6 (computed) How wide the throat must be for that to leave E alone through a write (4e25 to 9e28 clocks).
  W7 (estimate; the record's own rule, one_surface_5d.py) How long the far mouth stays white in empty space, by a.
  W8 (exact; estimate) One-way asks a <= 1.  A far mouth that lasts asks k below 7e-28 to 2e-24.  Together: a = 1.
  W9 (computed) A throat held at one size while light goes in: the mouth settles where its glow makes good what comes in,
     and there k is no less than some tenths, however slow the write.  So the far mouth lasts some hundreds of clocks.
  W10 (exact) What holds the throat open: null energy -pi a2 E on the README's ray, over the throat's area.
  W11 (exact states; computed) The bond as a budget, if a hole is N bits and no more (734's picture A).  g bits of glow
     leave for each shared bit that falls in.  Then what our mouth and the far side share (half their mutual
     information) falls as N (1 - (g - 1) s/2), s the share of the README written.  With ROOM-734.md's g it lasts
     2/(g - 1) writes.  As pairs that are sure it runs out in half that (check_735.py, D).
ASSUMED: waves on a shape that holds still; an empty start; the two families stand for any one-way wormhole.
What this does not claim: that anything holds the throat at that size.  HOLD-8D-727.md found nothing that does.
Run: python3 throat_width.py [--selftest | --mutants]                                  (about 15 s; numpy, sympy)
"""
import math
import sys

import numpy as np
import sympy as sp

E = 1.5 * 2.5e28 * math.log(2) / (2 * math.pi)
WRITE = (4e25, 9e28)                                                                # clocks: a body, CROSSING-725.md


def slabs(a, fam, side, n=1500):
    """the way through the inside ('in') or from the mouth outwards ('out'): k, lengths in x, -g_tt/R2, R"""
    k0 = math.sqrt((1 - a) * (1 + a))
    s = np.linspace(-20, 20, 2 * n + 1) if side == "in" else \
        np.concatenate([np.linspace(18, .02, 2 * n), 1 / np.linspace(50, 4000, n)[1:]])
    m, ds = (s[1:] + s[:-1]) / 2, np.abs(np.diff(s))
    y = np.tanh(m) if side == "in" else 1 / np.tanh(m)
    R2 = a * a + (k0 * y) ** 2
    up = -(k0 / np.cosh(m)) ** 2 if side == "in" else (k0 / np.sinh(m)) ** 2        # R2 - 1
    j = 1.0 if fam == "BB" else np.sqrt(1 - 2 / (3 * R2))
    return k0 * (1 if fam == "BB" else math.sqrt(3)), R2 * j * ds / k0, up / R2 ** 2, np.sqrt(R2)


def wave(a, fam, side, lam, w, power=0, n=1500, flip=1.0):
    """'in': B and the unit check |alpha|2 - |beta|2 - 1.  'out': the share that gets away over the hill outside"""
    _, dx, V, R = slabs(a, fam, side, n)
    W, L = np.meshgrid(np.atleast_1d(np.asarray(w, float)), np.atleast_1d(np.asarray(lam, float)))
    Z = R ** power; u = np.ones_like(W, dtype=complex)
    if side == "in":
        p = 1j * W * u * Z[0]
        for d, v, z in zip(dx, flip * V, Z):
            q = np.sqrt((W * W - L * v).astype(complex)); C, S = np.cos(q * d), np.sin(q * d)
            u, p = C * u + S / (q * z) * p, -q * z * S * u + C * p
        N = Z[0] / z; al, be = (u - 1j * p / (W * z)) / 2, (u + 1j * p / (W * z)) / 2
        return abs(be) ** 2 / N, float(np.max(np.abs((abs(al) ** 2 - abs(be) ** 2) / N - 1) / (abs(al) ** 2 / N)))
    p = 1j * W * u * Z[-1]
    for d, v, z in zip(dx[::-1], V[::-1], Z[::-1]):
        q = np.sqrt((W * W - L * v).astype(complex)); C, S = np.cos(q * d), np.sin(q * d)
        u, p = C * u - S / (q * z) * p, q * z * S * u + C * p
    return Z[-1] / z / abs((u - 1j * p / (W * z)) / 2) ** 2


def out(a, fam="BB", kind="light", nw=60, n=1500):
    """energy in a clock at the far mouth: what gets away of what is stirred, and the glow that goes with k"""
    w = np.geomspace(0.02, 6 / a ** 3 + 8, nw); ls = np.arange(1 if kind == "light" else 0, int(5 / a) + 4.0)
    lam, deg, pw = (ls * (ls + 1), 2 * (2 * ls + 1), 0) if kind == "light" else (ls * (ls + 2), 5 * (ls + 1) ** 2, 3)
    B, bad = wave(a, fam, "in", lam, w, pw, n); g = wave(a, fam, "out", lam, w, pw, n)
    tot = lambda y: float((deg * np.trapezoid(w * w * y, np.log(w), axis=1)).sum() / (2 * math.pi))
    T = slabs(a, fam, "in", 10)[0] / (2 * math.pi)
    return tot(B * g), tot(g / np.expm1(np.minimum(w / T, 500))), bad


def glow(a, n=700):
    """light's glow at the far mouth for its pull k, in a clock: l up to 6"""
    w = np.geomspace(0.02, 9, 60); ls = np.arange(1, 7.0); g = wave(a, "BB", "out", ls * (ls + 1), w, n=n)
    T = math.sqrt((1 - a) * (1 + a)) / (2 * math.pi)
    y = np.trapezoid(w * w * g / np.expm1(np.minimum(w / T, 500)), np.log(w), axis=1)
    return float((2 * (2 * ls + 1) * y).sum() / (2 * math.pi))


def lasts(k):
    """one_surface_5d.py last_clocks: 2 asinh(sqrt(24 pi E r_h/hbar c))/k"""
    return 2 * math.asinh(math.sqrt(24 * math.pi * E)) / k


def w1(mut=False):
    r, a, w, l = sp.symbols("rho a w l", positive=True); R2 = r ** 2 + a ** 2; f = 1 - 1 / R2
    t, th = sp.symbols("t theta"); P = sp.Function("P")(th); u = sp.Function("u")(r)
    # Maxwell's angular part on g = diag(-f, 1/f, R2, R2 sin2): A_phi = u(rho) e^{-iwt} sin(theta) P'(theta)
    lead = f * sp.diff(f * sp.diff(u, r), r) + w ** 2 * u - f / (R2 if not mut else R2 ** 2) * l * (l + 1) * u
    ph = sp.sin(th) * sp.diff(P, th); g = [-f, 1 / f, R2, R2 * sp.sin(th) ** 2]; root = R2 * sp.sin(th)
    A = u * ph * sp.exp(-sp.I * w * t); eq = 0
    for i, x in enumerate((t, r, th)):
        eq += sp.diff(root / g[i] / g[3] * sp.diff(A, x), x)
    P2 = -sp.cos(th) / sp.sin(th) * sp.diff(P, th) - l * (l + 1) * P
    P3 = sp.diff(P2, th).subs(sp.diff(P, th, 2), P2)
    eq = eq.doit().subs(sp.diff(P, th, 3), P3).subs(sp.diff(P, th, 2), P2)
    same = sp.simplify(eq * sp.exp(sp.I * w * t) * f * sp.sin(th) - lead.doit() * ph) == 0
    never = sp.simplify(f.subs(a, 1) - r ** 2 / (r ** 2 + 1)) == 0
    return same and never, "light's law on the family holds; at a = 1, f = rho2/(rho2 + 1), never negative"


def w2(mut=False):
    x, w, k = sp.symbols("x w k", positive=True); ok = True
    for l in (1, 2, 3):
        psi = sp.exp(sp.I * w * x)                                                  # the ladder, one step for each j
        for j in range(1, l + 1):
            psi = sp.diff(psi, x) - j * k * sp.tanh(k * x) * psi
        lam = l * (l + 1) if not mut else l * (l + 1) + sp.Rational(1, 2)
        r = (sp.diff(psi, x, 2) + (w ** 2 + lam * k ** 2 / sp.cosh(k * x) ** 2) * psi) / sp.exp(sp.I * w * x)
        ok = ok and all(abs(complex(r.subs({w: 0.7, k: 1.3, x: v}).evalf())) < 1e-9 for v in (-1.1, 0.2, 0.9))
    return ok, "for l = 1, 2, 3 a wave that is e^{iwx} at one end is a pure e^{iwx} at the other: nothing sent back"


def w3(mut=False):
    b = []
    for a in (0.999, 0.9999):
        k = math.sqrt(1 - a * a); B, bad = wave(a, "BB", "in", [2, 6, 12], [k], n=4000)
        b.append(B[:, 0] / k ** (4 if not mut else 2))
    return bool(np.all(abs(b[0] / b[1] - 1) < 0.1)), "B/k^4 at w = k: %.3f, %.4f, %.4f for l = 1, 2, 3" % tuple(b[1])


def table(kind, al, fam="BB"):
    return [(a,) + out(a, fam, kind) for a in al]


def w4(mut=False):
    al = (0.2, 0.5, 0.75, 0.9, 0.99); T = table("light", al); fine = out(0.5, n=3000, nw=120)[0]
    if mut:
        T = [(a, o * 1e9, g, b) for a, o, g, b in T]
    tf = table("light", (0.9, 0.99), "TF")
    ok = all(t[3] < 1e-8 for t in T + tf) and abs(fine / T[1][1] - 1) < 0.03
    ok = ok and E / T[3][1] > 1e30 and E / tf[1][1] > 1e32
    return ok, "E gone in %s clocks at a = 0.2, 0.5, 0.75, 0.9, 0.99; TF %s at 0.9, 0.99" % (
        ", ".join("%.0e" % (E / t[1]) for t in T), ", ".join("%.0e" % (E / t[1]) for t in tf))


def w5(mut=False):
    al = (0.2, 0.5, 0.75, 0.9, 0.99); T = table("bulk" if not mut else "light", al); L = table("light", al)
    return all(b[1] > l[1] for b, l in zip(T, L)) and E / T[3][1] > 1e29 and all(t[3] < 1e-8 for t in T), \
        "bulk's: %s clocks" % ", ".join("%.0e" % (E / t[1]) for t in T)


def w6(mut=False):
    need = []
    for t in WRITE:
        for kind in ("light", "bulk"):
            lo, hi = 0.15, 0.97
            for _ in range(7):
                m = (lo + hi) / 2
                spent = out(m, "BB", kind, nw=40, n=700)[0] * (t if not mut else 1e-9 * t)
                lo, hi = (m, hi) if spent > E / 10 else (lo, m)
            need.append(hi)
    return 0.4 < need[0] < need[1] < 0.6 and 0.75 < need[2] < need[3] < 0.95, \
        "at most E/10 in a write from a = %.2f (light), %.2f (bulk) for 4e25 clocks; %.2f, %.2f for 9e28" % tuple(need)


def w7(mut=False):
    f = lambda a: lasts(math.sqrt((1 - a) * (1 + a)))
    v = [f(a) for a in (4.3e-5, 0.5, 0.9, 0.99, 0.9999)] if not mut else [f(0.0)] * 5
    return 60 < v[0] < 75 and v[4] / v[0] > 60, "white for %s clocks at a = 4e-5, 0.5, 0.9, 0.99, 0.9999" % \
        ", ".join("%.0f" % x for x in v)


def w8(mut=False):
    k = [lasts(1.0) / t for t in WRITE]; short = [x * x / 2 for x in k]
    far = 1.01 if not mut else 0.99                                                 # a > 1: light can go either way
    both = 1 - 1 / far ** 2 > 0
    return both and k[1] < 1e-26 and short[0] < 1e-47, \
        "k below %.0e and %.0e: a short of 1 by less than %.0e and %.0e; past 1 it is open both ways" % (*k, *short)


def w9(mut=False):
    al = np.array([0.05, 0.5, 0.8, 0.9, 0.95, 0.98]); g = np.array([glow(a) for a in al]); k = np.sqrt(1 - al ** 2)
    slow = (1, 1e2, 1e4, 1e6); at = [float(np.interp(math.log(g[0] / s), np.log(g[::-1]), k[::-1])) for s in slow]
    if mut:
        at = [x * 1e-9 for x in at]
    return at[3] > 0.1 and lasts(at[3]) < 1000, "a write 1, 100, 1e4, 1e6 times slower: k = %s, far mouth white " \
        "for %s clocks" % (", ".join("%.2f" % x for x in at), ", ".join("%.0f" % lasts(x) for x in at))


def w10(mut=False):
    r, a = sp.symbols("rho a", positive=True); R2 = r ** 2 + a ** 2
    line = sp.integrate(-3 * a ** 2 / R2 ** 2, (r, -sp.oo, sp.oo)) / (8 * sp.pi)     # G5 = 1; T_kk of one_surface_5d T6
    tot = sp.simplify(line * 2 * sp.pi ** 2 * a ** (3 if not mut else 2) / (3 * sp.pi / 8))
    return sp.simplify(tot + sp.pi * a ** 2) == 0, "-pi a2 E: %s at a = 0.5, 0.9, 1" % \
        ", ".join("%.2f E" % (-math.pi * x * x) for x in (0.5, 0.9, 1))


def pairs(n, g, steps, rng):
    """full pairs between a stirring hole of n bits and its partners, after each step: one shared bit in, g bits out"""
    def stir(x):
        d = x.shape[0]; q, t = np.linalg.qr(rng.normal(size=(d, d)) + 1j * rng.normal(size=(d, d)))
        return np.tensordot(q * (np.diag(t) / abs(np.diag(t))), x, 1)

    def ent(m):
        v = np.linalg.svd(m, compute_uv=False) ** 2; v = v[v > 1e-14]
        return float(-(v * np.log2(v)).sum())
    x = np.eye(2 ** n, dtype=complex)[:, :, None] / 2 ** (n / 2); got = []          # hole, partners, glow
    for s in range(steps):
        x = np.einsum("hfg,ab->hafbg", x, np.eye(2) / math.sqrt(2)).reshape(2 ** (n + 1), 2 ** (n + s + 1), -1)
        for j in range(g):  # the first out makes room
            x = stir(x); h, f = x.shape[0] // 2, x.shape[1]
            x = x.reshape(h, 2, f, -1).transpose(0, 2, 1, 3).reshape(h, f, -1)
            if j:
                y = np.zeros((2 * h,) + x.shape[1:], dtype=complex); y[::2] = x; x = y
        got.append((ent(x.reshape(x.shape[0], -1)) + ent(x.transpose(1, 0, 2).reshape(f, -1))
                    - ent(x.transpose(2, 0, 1).reshape(x.shape[2], -1))) / 2)
    return got


def w11(mut=False):
    rng = np.random.default_rng(3); ok = True; seen = []
    for n, g, steps in ((3, 1, 3), (3, 2, 4), (4, 3, 3)):
        b = pairs(n, g, steps, rng); room = n if g == 1 else n - 1                  # a fresh blank bit holds nothing yet
        law = [(room + n + s - (g if not mut else 1) * s) / 2 for s in range(1, steps + 1)]
        ok = ok and max(abs(x - y) for x, y in zip(b, law)) < 0.25; seen.append(b[-1])
    last = [2 / (g - 1) for g in (1.9, 4.0, 17, 40)]
    return ok, "pairs left %.2f of 3, %.2f of 3, %.2f of 4; they last %.1f to %.2f writes with light alone, " \
        "%.2f to %.2f with charges" % (*seen, *last)


CHECKS = [("W%d" % i, fn) for i, fn in enumerate((w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11), 1)]


def selftest():
    return all(fn()[0] for _, fn in CHECKS)


def main():
    if "--mutants" in sys.argv:
        got = [(n, not fn(True)[0]) for n, fn in CHECKS]
        for n, c in got:
            print(n, "caught" if c else "NOT CAUGHT")
        print("mutants: %d of %d caught" % (sum(c for _, c in got), len(got)))
        return 0 if all(c for _, c in got) else 1
    bad = 0
    for n, fn in CHECKS:
        ok, note = fn(); bad += not ok
        print("%-3s %s  %s" % (n, "ok " if ok else "BAD", note))
    print("%s: %d of %d" % ("selftest" if "--selftest" in sys.argv else "checks", len(CHECKS) - bad, len(CHECKS)))
    return 1 if bad else 0


if __name__ == "__main__":
    sys.exit(main())
