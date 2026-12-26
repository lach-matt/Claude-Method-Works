#!/usr/bin/env python3
"""beat_755.py -- item 755, the bounce, checked against a second reader: two opposing waves make a beat alike everywhere.

The page is BEAT-755.md.  Own code.  Words as in bounce_sums_755.py: z the line inside, x the inside's own time for
light, Y the
sphere's size squared, xi = -r^2 f, k above nought falling, below rising.  A wave is *turned back* by the inside's bend
(the term l(l+1) xi/Y^2): one in gives alpha on its own way and beta the other way, |alpha|^2 - |beta|^2 = 1.
X = (B^2 - E^2)/4, Y5 = E.B/2.

  P1 (exact) The reader's pair in flat space: X = -A^2 cos 2wt, Y5 = -A^2 sin 2wt, the same at every place.  With the
     second wave of the other hand only a still pattern is left.  One wave alone: both nought.
  P2 (exact) Inside the hole, the turned-back part of a wave of one hand has the other hand.  So X and Y5 swing alike at
     every place only for straight light, both by the one beat, never a quarter turn apart; unpolarised light: nought.
  P3 (exact) Where the beat sits in the rule: only in the term that hangs on size.  What moves k is a sum of squares; its
     even part is steady, w^2(|alpha|^2 + |beta|^2), and never below nought.
  P4 (computed) How strong: beta/alpha on the way down, at the turn, after it; how far the beat still swings.
  P5 (computed) Notes that swing at the turn: how much of them is turned back.
  P6 (exact threshold; computed) A beat of two waves in D2's sum: each needs half the pitch, together the same 2E.
  P7 (exact; computed) Elements between falling and rising: nought for what hangs on size; not nought for what hangs on
     the stretch; after the rule only the turn itself is left, a quarter of the light's share.
  P8 (exact) E.B in the rule: its density holds no N, xi or Y.  With a steady factor it adds a phase and no more.
  P9 (exact) A border between a falling and a rising place on one cut, in an empty inside: the stretch has no end there.
READ: r_h = 1.52e9 l5, r_b = 6.6e4 l5, the README's share at the turn 2e-20, its middle pitch 1.13 c/r_h (l = 1).
ASSUMED: light on a given shape, on our plane, with a steady strength; QB's round inside.
Run: python3 beat_755.py | --selftest | --mutants       (a few seconds; numpy, scipy, sympy)
"""
import math
import sys

import numpy as np
import sympy as sp
from scipy.integrate import quad, solve_ivp
from scipy.special import gamma, hyp1f1

RH, RB = 1.52e9, 6.6e4
EPS = RB / RH
ACT = 1.54e19 * 8.5e-18 / (1.0546e-34 * 2.998e8)                          # the hole's energy times a clock, in hbar


def p1(mut=False):
    A, t, s, w = sp.symbols("A t s w", positive=True)
    u, v = w * (t - s), w * (t + s)
    n = sp.Matrix([0, 0, 1])
    one = A * sp.Matrix([sp.cos(u), sp.sin(u), 0])
    two = A * sp.Matrix([sp.cos(v), -sp.sin(v), 0])
    other = A * sp.Matrix([sp.cos(v), sp.sin(v), 0])

    def inv(waves):
        E = sum((e for e, _ in waves), sp.zeros(3, 1)); B = sum((d * n.cross(e) for e, d in waves), sp.zeros(3, 1))
        return sp.simplify((B.dot(B) - E.dot(E)) / 4), sp.simplify(E.dot(B) / 2)
    X, Y = inv([(one, 1), (two if not mut else other, -1)])
    pair = sp.simplify(X + A ** 2 * sp.cos(2 * w * t)) == 0 and sp.simplify(Y + A ** 2 * sp.sin(2 * w * t)) == 0
    Xo, Yo = inv([(one, 1), (other, -1)])
    still = sp.simplify(sp.diff(Xo, t)) == 0 and sp.simplify(sp.diff(Yo, t)) == 0 and sp.simplify(sp.diff(Xo, s)) != 0
    return pair and still and inv([(one, 1)]) == (0, 0), "the reader's pair: right.  Other hand: X = %s, still.  One " \
        "wave alone: nought and nought" % Xo


def p2(mut=False):
    x, z, w = sp.symbols("x z w", positive=True)
    a, b, al, be = sp.symbols("a b alpha beta", complex=True)
    c = sp.conjugate
    m = al * sp.exp(-sp.I * w * x) + be * sp.exp(sp.I * w * x)
    left = c(b) * c(m) if not mut else b * m                               # hand minus sits with the conjugate wave
    psi = a * m * sp.exp(sp.I * w * z) + left * sp.exp(-sp.I * w * z)      # odd + i even: one wave equation, no mixing
    F2 = sp.expand(sp.diff(psi, x) ** 2 - sp.diff(psi, z) ** 2)            # the transverse part of X + i Y5
    even = sp.simplify(sp.integrate(F2, (z, 0, 2 * sp.pi / w)) * w / (2 * sp.pi))
    want = -4 * w ** 2 * a * c(b) * (al * c(be) * sp.exp(-2 * sp.I * w * x) + c(al) * be * sp.exp(2 * sp.I * w * x))
    ok = sp.simplify(sp.expand(even - want)) == 0
    onehand = sp.simplify(want.subs(b, 0)) == 0
    rng = np.random.default_rng(2)                                         # unpolarised: a and b with free phases
    q = rng.normal(size=(2, 200000)) + 1j * rng.normal(size=(2, 200000))
    mean = abs((q[0] * q[1].conj()).mean()) / (abs(q[0]) ** 2).mean()
    return ok and onehand and mean < .01, "even part of X + iY5 = -8 w^2 a b* Re(alpha beta* e^(-2iwx)): one hand " \
        "alone nought; X to Y5 a fixed ratio; unpolarised: %.3f of it, by chance alone" % mean


def p3(mut=False):
    N, X, Y, w, l, p, q = sp.symbols("N X Y w l p q", positive=True)
    th = sp.symbols("theta"); x, z = sp.symbols("x z", real=True)
    root = N / sp.sqrt(X) * sp.sqrt(X / Y) * Y                             # -(N^2/xi) dt^2 + (xi/Y) dz^2 + Y dOmega_2
    vt, vz, f = sp.symbols("vt vz f")
    L = root / Y / 2 * (X / N ** 2 * vt ** 2 - Y / X * vz ** 2 - l * (l + 1) / Y * f ** 2)
    mom = sp.diff(L, vt); H = sp.simplify((mom * vt - L).subs(vt, sp.solve(mom - p, vt)[0]))
    want = N * (sp.sqrt(Y) / X * (p ** 2 + vz ** 2) / 2 + l * (l + 1) * f ** 2 / (2 * Y ** sp.Rational(3, 2)))
    form = sp.simplify(H - want) == 0
    push = sp.simplify(-sp.diff(H, X) - N * sp.sqrt(Y) * (p ** 2 + vz ** 2) / (2 * X ** 2)) == 0
    ar, br = sp.symbols("alpha beta", positive=True); ph = sp.symbols("phi", real=True)
    psi = sp.re(sp.expand((ar * sp.exp(-sp.I * w * x) + br * sp.exp(sp.I * (w * x + ph))) * sp.exp(sp.I * w * z),
                          complex=True))
    av = lambda g: sp.simplify(sp.integrate(sp.expand(sp.expand_trig(g)), (z, 0, 2 * sp.pi / w)) * w / (2 * sp.pi))
    sgn = 1 if not mut else -1
    move = av(sp.diff(psi, x) ** 2 + sgn * sp.diff(psi, z) ** 2)
    size = av(psi ** 2)
    ok = sp.simplify(move - w ** 2 * (ar ** 2 + br ** 2)) == 0 and sp.simplify(sp.diff(size, x)) != 0
    return bool(form and push and ok), "what moves k: %s, no swing; what hangs on size: holds cos(2wx + phi)" % move


def fall(w, lam=2.):
    """beta/alpha of a wave that fell in, on the sharp shape, at some sizes; x = artanh r - r is the time left"""
    out = []

    def rhs(r, y):
        d = r * r / (1 - r * r); V = w * w + lam * (1 - r * r) / r ** 4       # d psi/dr along the fall
        return [y[1] * d, -V * y[0] * d]
    r0 = 1 - 1e-9; x0 = math.atanh(r0) - r0
    y0 = [np.exp(1j * w * x0), 1j * w * np.exp(1j * w * x0)]
    rs = [.9, .7, .5, .3, .1]
    s = solve_ivp(rhs, [r0, .1], np.array(y0, complex), t_eval=rs, rtol=1e-10, atol=1e-12, method="DOP853")
    for psi, d in s.y.T:
        a, b = abs(psi + d / (1j * w)) / 2, abs(psi - d / (1j * w)) / 2
        out.append((a, b))
    return rs, out


C2 = 2 * gamma(.75) ** 2 / math.pi                                         # Y_min^2 sigma, k = 3
STRETCH = .676 / (2 * C2)                                                  # x of the last stretch, in r_b^3


def p4(mut=False):
    rs, v = fall(1.13)
    keep = max(abs(a * a - b * b - 1) for a, b in v)
    ratio = [b / a for a, b in v]
    B = 4.4e8
    left = 2 * 1.13 * (math.atanh(.9) - .9)
    last = 2 * 1.13 * STRETCH * EPS ** 3
    if mut:
        last = 2 * 1.13 * STRETCH * EPS
    return keep < 1e-6 and ratio[0] < .2 and ratio[-1] > .95 and last < 1e-12, "beta/alpha at r = %s: %s; past the " \
        "turn they differ by %.0e; the beat's angle from 0.9 r_h to the middle %.1f, in the last stretch %.0e" % (
            rs, ", ".join("%.2f" % q for q in ratio), .5 / B, left, last)


def near(W, L2, top=3000.):
    """beta^2 at the turn in units of r_b: psi'' + (W^2 + L2/eta^2) psi = 0, W = w r_b^3, L2 = l(l+1) r_b^2, xi = 1"""
    eta = lambda t: float(hyp1f1(-.25, .5, -t * t)) if t < 20 else \
        gamma(.5) / gamma(.75) * math.sqrt(t) * (1 - 1 / (16 * t * t))

    def rhs(u, y):
        t = math.sinh(u); e = eta(abs(t)); d = math.cosh(u) / (2 * C2 * math.sqrt(e)); V = W * W + L2 / e ** 2
        return [y[1] * d, -V * y[0] * d]
    e = eta(top); q = math.sqrt(W * W + L2 / e ** 2)
    s = solve_ivp(rhs, [-math.asinh(top), math.asinh(top)], np.array([1, -1j * q], complex), rtol=1e-9, atol=1e-12,
                  method="DOP853")
    psi, d = s.y[:, -1]
    return abs(psi - d / (-1j * q)) ** 2 / 4, abs(psi + d / (-1j * q)) ** 2 / 4


def p5(mut=False):
    ts = np.concatenate([np.linspace(0, 20, 8001), np.linspace(20, 100, 20001)[1:]])
    es = np.where(ts < 20, hyp1f1(-.25, .5, -np.minimum(ts, 20) ** 2),
                  gamma(.5) / gamma(.75) * np.sqrt(np.maximum(ts, 20)) * (1 - 1 / (16 * np.maximum(ts, 20) ** 2)))
    f = 1 / (2 * C2 * np.sqrt(es)); xs = np.concatenate([[0], np.cumsum((f[1:] + f[:-1]) / 2 * np.diff(ts))])
    ease = np.clip((100 - ts) / 50, 0, 1); ys = es ** -2. * ease ** 2 * (3 - 2 * ease)       # let go slowly far off
    born = (2 * np.trapezoid(ys * np.cos(2 * 3 * xs), xs) / (2 * 3)) ** 2    # the kick alone, for L^2 = 1 at W = 3
    small = near(3., 1e-2, 300.)[0] * 1e4
    note = small * (2 * EPS ** 2) ** 2 if not mut else small
    rows = [(W, L, near(W, L * L, 300.)[0]) for W, L in ((1., 1.), (1., 3.), (3., 1.), (3., 3.))]
    ok = abs(born / small - 1) < .02 and note < 1e-18 and rows[0][2] == max(r[2] for r in rows)
    return ok, "a note that swings in the last stretch (W = 3), l = 1: turned back %.0e, so its beat is %.0e deep; " \
        "running round the sphere too: %s.  On the spot such a quantum has %.2f W in 1/l5; l = %.0f L" % (
            note, 2 * math.sqrt(note), ", ".join("W %g, L %g: %.1e" % r for r in rows), RH / RB ** 2, 1 / EPS)


def flip(waves, eps=.02, U=100., J=8):
    """falling k = 1.  drive eps (sum of 2 cos(kap_i xi - nu_i u + p_i))^power; returns the most turned to rising"""
    (kap, nu), power = waves
    base = kap; off = np.arange(-J, J + 1); k = 1. - base * off + 1e-9

    def rhs(u, p):
        up = lambda q, m: np.concatenate([q[m:], np.zeros(m)]); dn = lambda q, m: np.concatenate([np.zeros(m), q[:-m]])
        if power == 1:
            d = np.exp(-1j * nu * u) * up(p, 1) + np.exp(1j * nu * u) * dn(p, 1)
        else:                                                              # (2 cos)^2 = 2 + 2 cos(2 ...)
            d = 2 * p + np.exp(-2j * nu * u) * up(p, 2) + np.exp(2j * nu * u) * dn(p, 2)
        return -1j / k * (p + eps * d)
    s = solve_ivp(rhs, [0, U], np.eye(2 * J + 1, dtype=complex)[J], rtol=1e-8, atol=1e-11, t_eval=np.linspace(0, U, 300))
    return ((np.abs(s.y) ** 2) * np.abs(k)[:, None])[k < -.01].sum(0).max()


def p6(mut=False):
    #  the steady 2 eps in the square shifts the weight to 1 + 2 eps: the pair pitch moves with it
    eps = .02; m = 1 + 2 * eps
    half = flip(((1., 1. * m), 2))                                          # each wave: product 1, half the pitch
    alone = flip(((1.03, 1. / 1.03), 1))                                    # one such wave, to first order
    low = flip(((1., .25 * m), 2))                                          # a beat at half the pair pitch
    if mut:
        half = alone
    need = [2 * e / 1.0546e-34 / 2 for e in (1.54e19, 6.1e17)]
    patch = 8 * ACT * EPS ** 3 / 3 / RH
    spot = RH / RB ** 2
    return half > 5 and low < .05, "a beat of two waves, each at half the pitch: %.1f turned; one such wave without " \
        "its square %.0e; a slower beat %.0e.  Each needs %.0e or %.0e a second, together still 2E; for one patch " \
        "%.0e swings in l5/c, so some %.0e quanta as blue as the bulk allows" % (
            half, alone, low, *need, patch / 2, patch / spot)


def p7(mut=False):
    k = 7.; L = 400.
    size = abs(quad(lambda s: math.cos(2 * k * s), -math.pi, math.pi)[0])   # g(Y) comes out in front: nought
    # 1/xi between e^(ik xi) and e^(-ik xi): i times the integral of sin(2k xi)/xi
    s = np.linspace(1e-9, L, 4000001); stretch = 2 * np.trapezoid(np.sin(2 * k * s) / s, s)

    def born(A, f, om=0.):
        u = np.linspace(0, 1, 400001); g = f(u) * np.cos(om * A * u) * A / 3
        return abs(np.trapezoid(g * np.exp(-4j * A * u / 3), u))
    with np.errstate(divide="ignore", over="ignore"):
        bump = lambda u: np.where((u > 0) & (u < 1), np.exp(4 - 1 / np.clip(u * (1 - u), 1e-9, None)), 0)
    away = [born(A, bump) for A in (30., 100., 300., 1000.)]
    ends = lambda u: np.where(u > .5, bump(u), 1.)                         # light that is there up to the turn
    turn = [born(A, ends) for A in (300., 1000.)]
    beat = [born(A, bump, 4 / 3) for A in (100., 1000.)]                    # only at the pair pitch
    slow = born(1000., bump, .4)
    if mut:
        away = beat
    ok = size < 1e-12 and abs(stretch - math.pi) < .01 and away[-1] < 1e-6 * away[0] and abs(turn[1] - .25) < .01
    return ok and beat[1] > 5 * beat[0] and slow < 1e-6, "hangs on size: %.0e; on the stretch: %.3f (pi) for any k.  " \
        "After the rule, away from the turn: %s of the light's share as the hole grows; a slow beat %.0e; at the turn " \
        "%.3f: some %.0e for the README" % (size, stretch, ", ".join("%.0e" % q for q in away), slow, turn[1],
                                            turn[1] * 2e-20)


def p8(mut=False):
    N, X, Y, th = sp.symbols("N X Y theta", positive=True)
    f = sp.symbols("f01 f02 f03 f12 f13 f23", real=True)
    g = sp.diag(-N ** 2 / X, X / Y, Y, Y * sp.sin(th) ** 2); gi = g.inv()
    F = sp.zeros(4); n = 0
    for i in range(4):
        for j in range(i + 1, 4):
            F[i, j], F[j, i] = f[n], -f[n]; n += 1
    root = N / sp.sqrt(X) * sp.sqrt(X / Y) * Y * sp.sin(th)
    eb = sum(sp.LeviCivita(a, b, c, d) / root * F[a, b] * F[c, d] for a in range(4) for b in range(4)
             for c in range(4) for d in range(4)) / 8
    dens = sp.simplify(root * eb) if not mut else sp.simplify(eb)
    free = not (dens.free_symbols & {N, X, Y, th})
    sq = sp.simplify(root * sum(F[a, b] ** 2 * gi[a, a] * gi[b, b] for a in range(4) for b in range(4)) / 4)
    holds = {X, Y, N} <= sq.free_symbols
    flip_t = dens.subs({q: -q for q in f[:3]}, simultaneous=True)           # time turned round: odd
    return bool(free and holds and sp.simplify(flip_t + dens) == 0), "E.B density: %s, no N, xi, Y in it; odd when " \
        "time is turned round and in a mirror.  B^2 - E^2 holds all three" % dens


def p9(mut=False):
    xi, xi0, k, mu, Y = sp.symbols("xi xi0 k mu Y", positive=True)
    stretch = (xi0 - 9 * Y / k ** 2).subs(xi0, 9 * mu / k ** 2 if not mut else mu)
    lim = sp.limit(stretch.subs({mu: 1, Y: sp.Rational(1, 100)}), k, 0)
    return lim == sp.oo and sp.simplify(stretch - 9 * (mu - Y) / k ** 2) == 0, "one mass all along: xi = 9 (mu - Y)" \
        "/k^2, without end where k passes nought.  So no place turns early by itself; a drive alike everywhere has none"


CHECKS = [("P1", p1), ("P2", p2), ("P3", p3), ("P4", p4), ("P5", p5), ("P6", p6), ("P7", p7), ("P8", p8), ("P9", p9)]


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
