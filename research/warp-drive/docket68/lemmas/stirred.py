#!/usr/bin/env python3
"""stirred.py -- item 734: how much light the quantum bounce (QB) stirs up, and what that does to position n's hole.

M, 734: "And lets keep working the open items".  The page is STIRRED-734.md.

Words.  QB's *mean shape* is BOUNCE-PROOF.md's L6 and L10: Y = r^2 and xi averaged over QB's own state, a small hole,
k = 3.  Units: our horizon at r = 1; a clock is r_h/c; w is a wave's number of radians for each clock; l its angular
number. r_b is the least size, the *place* of the bounce.  The record's place is r_b = 6.6e4 l5 in a hole of 1.52e9 l5
(415, BOUNCE-INSIDE-725.md).  *Stirred* by B = |beta|^2: one quantum in gives 1 + B out at position n's face and B at
the other.  E is the hole's energy, (3/2) T S, S = 2.5e28 ln 2.
  D1 (exact) Light on our plane inside the hole obeys psi'' + (w^2 + l(l+1) xi/Y^2) psi = 0 in the time x with dx =
     dT/(2 xi sqrt Y), for either polarisation.
  D2 (exact) The last term kicks each wave at the middle by l(l+1) times c/r_b.  On QB's own state, which reaches r =
     0, the average of that term is endless.  So QB doesn't yet say what light does at the middle.
  D3 (computed) B on the mean shape, for the light the README is written in: it goes as 1/r_b^2.
  D4 (computed) Empty space on our side: the energy that light alone brings out at position n's face, for each clock,
     is 0.17/r_b^8 (hbar c/r_h).
  D5 (computed) The same, counting only waves whose energy on the spot at the bounce is under a thousandth of the
     bulk's Planck energy.
  D6 (computed) The gentlest rule we could think of, with the kick taken out: B is a quarter for the README's light.
     But waves with w near l^3 are still stirred by 0.18 for every l, so empty space still brings out more without
     end.
  D7 (computed) Other kinds: a round wave and a gravity wave of the bulk, a spinless wave on our plane.
  D8 (estimate) The bulk's own waves, by sizes: energy over E for each clock, and the least r_b at which it isn't more
     than E.
  D9 (computed) With that gentlest rule and D5's cut, E is still gone in 3e10 clocks.
ASSUMED: waves on a given shape, without their pull on it; an empty start on our side; the plane through the hole's
middle.
READ: the record's sizes; WRITE-702.md: the light is 2.5 times as hot as a body's hole.
What this does not claim: that the bounce fails.  It says what QB leaves out.
Run: python3 stirred.py   |   --selftest   |   --mutants      (about 15 s; numpy, scipy, sympy)
"""
import math
import sys

import numpy as np
import sympy as sp
from scipy.special import gamma, hyp1f1

RB = 6.6e4 / 1.52e9
E_HOLE = 1.5 * 2.5e28 * math.log(2) / (2 * math.pi)                                 # in hbar c/r_h; T = 1/(2 pi)
C0 = math.sqrt(2) * gamma(0.75) / math.sqrt(math.pi)                                # Y(0) = C0/sqrt(sigma)


def shape(sig, per=300, top=14.0):
    """slabs of the time x from the middle out to a horizon: their lengths, xi/Y^2, and Y, on the mean shape"""
    def Y(T):
        z = np.asarray((sig * T) ** 2, float)
        far = gamma(0.5) / gamma(0.75) * np.maximum(z, 1e-30) ** 0.25 * (1 - 1 / (16 * np.maximum(z, 1e-30)))
        return C0 / math.sqrt(sig) * np.where(z < 600, hyp1f1(-0.25, 0.5, -np.minimum(z, 600)), far)
    lo, hi = 0.3, 0.7                                                               # the horizon, Y = 1
    for _ in range(60):
        mid = (lo + hi) / 2
        lo, hi = (mid, hi) if float(Y(mid)) < 1 else (lo, mid)
    Th, cut = (lo + hi) / 2, 0.15
    T = np.concatenate([np.linspace(0, 1 / sig, per + 1),
                        np.geomspace(1 / sig, cut, int(per * math.log10(cut * sig)) + 2)[1:]])
    m = (T[1:] + T[:-1]) / 2; y1 = Y(m)
    s = np.linspace(-math.log1p(-cut / Th), top, 8 * per); n = (s[1:] + s[:-1]) / 2
    y2 = Y(Th * -np.expm1(-n))
    dx = np.concatenate([np.diff(T) / (2 * (1 - y1) * np.sqrt(y1)),
                         Th * np.exp(-n) / (2 * np.maximum(1 - y2, 1e-300) * np.sqrt(y2)) * np.diff(s)])
    y = np.concatenate([y1, y2])
    return math.sqrt(float(Y(0.0))), dx, np.maximum(1 - y, 1e-300) / y ** 2, y


def stir(sig, lams, w, power=0, counter=False, per=300, lossy=False):
    """B for the waves (r^power psi')' + r^power (w^2 + lam xi/Y^2) psi = 0, lam a list; exact in each slab"""
    rb, dx, V, y = shape(sig, per)
    W, L = np.meshgrid(np.asarray(w, float), np.asarray(lams, float))
    kick = 0.0
    if counter:                                                                    # the kick, its finite part kept
        r = np.sqrt(y); i = int(np.searchsorted(r, 0.02 if rb < 0.002 else 0.2)); c = np.cumsum(V * dx)
        kick = 2 * (c[i] + 2 / (r[i] + r[i + 1]))
    Z = y ** (power / 2)
    a, ap, b, bp = np.ones_like(W), L * kick / 2 * Z[0], np.zeros_like(W), np.ones_like(W)
    for d, v, z in zip(dx, V, Z):
        q = np.sqrt(W * W + L * v); C, S = np.cos(q * d), np.sin(q * d)
        a, ap = C * a + S / (q * z) * ap, -q * z * S * a + C * ap
        b, bp = C * b + S / (q * z) * bp, -q * z * S * b + C * bp
        if lossy:
            a, ap = a * (1 - 1e-6), ap * (1 - 1e-6)
    z = Z[-1]; A, B = bp - 1j * W * z * b, ap - 1j * W * z * a
    f, g = A * a + B * b, (A * ap + B * bp) / z
    lo, hi = abs((f - 1j * g / W) / 2) ** 2, abs((f + 1j * g / W) / 2) ** 2
    return rb, lo, float(np.max(np.abs(hi - lo - 1) / hi))


def place(rb):
    return (C0 / rb ** 2) ** 2                                                     # sigma that puts the least size at rb


def out(sig, ls, wtop, nw=110, per=140, counter=False):
    """what empty space brings out in light, for each l, over w up to wtop; two polarisations"""
    w = np.geomspace(1e-2, wtop, nw); ls = np.asarray(ls, float)
    rb, B, _ = stir(sig, ls * (ls + 1), w, per=per, counter=counter)
    return rb, 2 * (2 * ls + 1) * np.trapezoid(w * w * B, np.log(w), axis=1) / (2 * math.pi)


def d1(mut=False):
    x, z, th, ph = c = sp.symbols("x z theta phi"); l = sp.symbols("l", integer=True, positive=True)
    C, Y, psi, P = [sp.Function(n) for n in ("C", "Y", "psi", "P")]
    g = sp.diag(-C(x), C(x), Y(x), Y(x) * sp.sin(th) ** 2); gi = g.inv(); root = C(x) * Y(x) * sp.sin(th)
    A = [0, 0, 0, psi(x, z) * sp.sin(th) * sp.diff(P(th), th)]
    F = lambda a, b: sp.diff(A[b], c[a]) - sp.diff(A[a], c[b])
    eq = sum(sp.diff(root * gi[a, a] * gi[3, 3] * F(a, 3), c[a]) for a in range(3))
    P2 = -sp.cos(th) / sp.sin(th) * sp.diff(P(th), th) - l * (l + 1) * P(th)        # Legendre's equation
    P3 = sp.diff(P2, th).subs(sp.diff(P(th), th, 2), P2)
    eq = eq.doit().subs(sp.diff(P(th), th, 3), P3).subs(sp.diff(P(th), th, 2), P2)
    power = 1 if not mut else 2
    want = -sp.diff(psi(x, z), x, 2) + sp.diff(psi(x, z), z, 2) - l * (l + 1) * C(x) / Y(x) ** power * psi(x, z)
    return sp.simplify(eq * sp.sin(th) - want * sp.sin(th) * sp.diff(P(th), th) / 1) == 0 or \
        sp.simplify(eq - want * sp.diff(P(th), th)) == 0, "-psi_xx + psi_zz = l(l+1) (g_zz/r^2) psi, and g_zz = xi/Y"


def d2(mut=False):
    y, e = sp.symbols("y e", positive=True)
    n = sp.Rational(5, 4) if not mut else sp.Rational(3, 4)                         # Y^(-5/2), Y ~ sqrt(y)
    endless = sp.limit(sp.integrate(y ** -n, (y, e, 1)), e, 0) == sp.oo
    k = []
    for s in (2e8, 2e11):
        rb, dx, V, yy = shape(s); r = np.sqrt(yy); i = int(np.searchsorted(r, 0.02))
        k.append(2 * (np.cumsum(V * dx)[i] + 2 / (r[i] + r[i + 1])) * rb)
    note = "the kick is l(l+1) x %.3f/r_b; on QB's own state its mean is endless" % k[1]
    return bool(endless) and abs(k[0] / k[1] - 1) < 1e-3, note


def d3(mut=False):
    w = [0.3, 1.13, 3.0, 10.0]; got = [stir(place(r), [2, 6, 12], w, lossy=mut) for r in (0.26, 8.3e-3, RB)]
    fine = stir(place(RB), [2, 6, 12], w, per=600)
    ok = all(g[2] < 1e-9 for g in got) and np.max(np.abs(fine[1] / got[2][1] - 1)) < 1e-3
    law = got[2][1][0, 1] * RB ** 2 / (got[1][1][0, 1] * 8.3e-3 ** 2)
    return ok and abs(law - 1) < 0.05, "l = 1, w = 1.1: B = %.1f, %.1e, %.1e at r_b = 0.26, 0.0083, %.1e; " \
        "l = 2, 3 there: %.1e, %.1e" \
        % (got[0][1][0, 1], got[1][1][0, 1], got[2][1][0, 1], RB, got[2][1][1, 1], got[2][1][2, 1])


def d4(mut=False):
    k = []
    for r in (0.24, 0.10, 0.056):
        ls = range(1, int(4 / r) + 5); rb, F = out(place(r), ls, 12 / r ** 3)
        k.append(F.sum() * rb ** (8 if not mut else 6))
    per_clock = k[-1] / RB ** 8 if not mut else 0
    return abs(k[2] / k[1] - 1) < 0.03 and 0.15 < k[2] < 0.2, "times r_b^8: %.3f, %.3f, %.3f; at the record's place " \
        "%.1e, and E = %.1e: %.0e of E for each clock" % (*k, per_clock, E_HOLE, per_clock / E_HOLE)


def under_cut(counter):
    """light under a thousandth of the bulk's Planck energy on the spot: top l, top w, the energy for each clock"""
    cut = 1e-3; ltop = int(cut * 6.6e4); wtop = cut * 1.52e9 / RB
    ls = np.unique(np.geomspace(1, ltop, 14).astype(int)); _, F = out(place(RB), ls, wtop, counter=counter)
    n = np.arange(1, ltop + 1)
    return ltop, wtop, float(np.exp(np.interp(np.log(n), np.log(ls), np.log(F))).sum())


def d5(mut=False):
    ltop, wtop, tot = under_cut(False)
    if mut:
        tot *= 1e-20
    _, soft = out(place(RB), [1, 2, 3], 3.0)
    return tot > 1e18 and soft.sum() > 1e9, "l to %d, w to %.1e: %.0e for each clock, E gone in %.0e " \
        "clocks; the softest alone (l to 3, w to 3) %.0e, in %.0e" % (
            ltop, wtop, tot, E_HOLE / tot, soft.sum(), E_HOLE / soft.sum())


def d6(mut=False):
    _, B, bad = stir(place(8.3e-3), [2, 6, 12], [0.3, 1.13, 3.0, 10.0], counter=not mut)
    near = [float(stir(place(2e-3), [l * (l + 1.0)], [float(l) ** 3], counter=True)[1][0, 0]) for l in (2, 5, 10)]
    return bad < 1e-9 and 0.2 < B[0, 1] < 0.3 and all(0.15 < x < 0.2 for x in near), \
        "README's light, l = 1: B = %.2f; at w = l^3: %.2f, %.2f, %.2f for l = 2, 5, 10" % (B[0, 1], *near)


def d7(mut=False):
    w = [0.3, 1.13, 3.0]; s = place(RB)
    round_, grav = stir(s, [0.0], w, power=3)[1][0], stir(s, [8.0, 15.0], w, power=3)[1]
    plain = stir(s, [0.0, 2.0, 6.0], w, power=2 if not mut else 0)[1]
    note = "bulk, round: %.0f to %.0f; bulk's gravity waves, l = 2: %.0f to %.0f; " \
        "spinless on our plane: at most %.1f" % (round_.min(), round_.max(), grav[0].min(), grav[0].max(), plain.max())
    return 5 < round_[0] < 200 and grav.max() < 300 and plain.max() < 10, note


def d8(mut=False):
    # by sizes: waves with l up to 1/r_b, w up to r_b^-3, (l+1)^2 to a level, 5 polarisations, B about 1
    f = lambda rb: 5 * rb ** -3 / 3 * rb ** -6 / 2 / (2 * math.pi)
    need = (5 / (12 * math.pi) / E_HOLE) ** (1 / 9)
    if mut:
        need = RB
    ok = f(RB) / E_HOLE > 1e9 and need / RB > 10
    return ok, "%.0e of E for each clock at the record's place; not more than E in a " \
        "clock only from r_b = %.1e on, %.0f times wider" % (f(RB) / E_HOLE, need, need / RB)


def d9(mut=False):
    soft = out(place(RB), [1], 3.0, counter=True)[1].sum()
    tot = under_cut(True)[2] if not mut else soft                                   # the mutant: the slowest waves only
    return E_HOLE / tot < 1e12 and 0.9 < soft < 1.2, "the gentlest rule, D5's cut: %.0e for each clock, E gone in " \
        "%.0e clocks; the shortest write of a body has 4e25" % (tot, E_HOLE / tot)


CHECKS = [("D1", d1), ("D2", d2), ("D3", d3), ("D4", d4), ("D5", d5), ("D6", d6), ("D7", d7), ("D8", d8), ("D9", d9)]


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
        ok, note = fn()
        bad += not ok
        print("%-3s %s  %s" % (n, "ok " if ok else "BAD", note))
    print("%s: %d of %d" % ("selftest" if "--selftest" in sys.argv else "checks", len(CHECKS) - bad, len(CHECKS)))
    return 1 if bad else 0


if __name__ == "__main__":
    sys.exit(main())
