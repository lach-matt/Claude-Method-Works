#!/usr/bin/env python3
"""NEAR-793: a turn one least length from the face (items 793, 794).  Own code; stdlib, numpy, scipy.

What is computed: a round hole of the bulk (five dimensions, radius c = 1, light speed 1, hbar = 1), its outside cut at
a height rho over the face and joined to a second outside, or to itself at opposite points.  The time over, its cost,
its steadiness, what the fields' own ground motion gives there, the shove of the README's quanta, the two hills, and
how far the place is from the true meeting place of the two faces.
What is read (record): c^3/G5 = (1.52e9)^3, that is E = 4.1e27 and N = 2.5e28 bits (QUANTUM-767, OPEN-INFO-761); quanta
of some 0.6 units (LINE-SUMS-751); writes of 3.7e25, 2.2e28 and 9.3e28 clocks (AMOUNT-760); a = 8.5e-18, 2.1e-16 m and
ell = 0.667 nm, 10.607 um; the planes' draw, 2.4 s c^2 at most (CORE-792, 4.3).
What is assumed: round shapes, Einstein's law, a sheet that light passes without touching it.  In N8 the ground motion
is that of a kind of field that reads alike at every size, in the state without glow; how a state is kept is closed.
Run: --selftest (one line a check), --mutants (each check with one thing broken must fail), or no argument (both).
"""
import math
import sys

import numpy as np
from scipy.integrate import quad, solve_ivp
from scipy.special import jv, yv

PI = math.pi
L5 = 1 / 1.52e9                        # the bulk's least length, G5^(1/3)
G = L5**3
E = 3 * PI / (8 * G)                   # weight of the hole
N = PI**2 / (2 * G) / math.log(2)      # bits on its face
OM = 0.6                               # a quantum of the README, units 1/c
NQ = E / OM
WR = (3.7e25, 2.2e28, 9.3e28)
SIZE = ((8.5e-18, 0.667e-9), (2.1e-16, 10.607e-6))
LIGHT = 2.998e8


def f(r):
    return 1 - 1 / r**2


def star(r):
    """light's clock-distance: dr/f"""
    return r + 0.5 * math.log((r - 1) / (r + 1))


def pace(rho):
    """clocks at a height rho over the face, by a ruler"""
    return rho / math.sqrt(1 + rho * rho)


def over(e):
    """both ways, beyond the bare way 2R to the middle and out"""
    return 2 * math.log(2 / e) - 2


def n1(mut=False):
    """the time law: from R to the height rho and out again"""
    out = []
    for rho in (0.3, 1e-2, 1e-4):
        # by a ruler x: dt = dr / f = dx / pace(x), r = sqrt(1 + x^2)
        t = quad(lambda s: math.exp(s) / pace(math.exp(s)), math.log(rho), math.log(math.sqrt(99.0)), epsabs=1e-12)[0]
        r = math.sqrt(1 + rho * rho) if not mut else 1 + rho
        out.append(abs(t - (star(10) - star(r))))
    e = pace(L5)
    two = 2 * (star(2) - 1 - math.log(e / 2))
    lim = abs(2 * (star(1e4) - star(math.sqrt(1 + 1e-6))) - 2e4 - over(pace(1e-3)))
    ok = max(out) < 1e-8 and lim < 1e-3
    s = [2 * math.log(2 / e) * v[0] / LIGHT for v in SIZE]
    return ok, "pace = rho/sqrt(c^2 + rho^2); over in 2 ln(2/pace) - 2 beyond the bare way (fits to %.0e). One least " \
        "length: pace %.2e, 2 ln(2/pace) = %.1f; from 2c to 2c %.1f clocks; %.1e or %.1e s" \
        % (max(out), e, 2 * math.log(2 / e), two, *s)


def places(mut=False):
    bit = (2 * PI**2 / N) ** (1 / 3)
    k = kind()
    return [
        ("one quantum of the README weighs as much as is left", math.sqrt(1 / NQ)),
        ("one bit more would shut it", math.sqrt(2 / (3 * N))),
        ("one least length by a ruler", pace(L5)),
        ("a quantum of 0.6 units as short as that", OM * L5),
        ("one bit's patch, as high as it is wide", pace(bit)),
        ("the ground motion turns light by itself, 1 kind", (2 * PI / 3 * k * G) ** 0.2),
        ("the same, 5 kinds", (2 * PI / 3 * 5 * k * G) ** 0.2),
    ] if not mut else [("x", 1 / NQ), ("y", 2 / (3 * N))] + [("z", L5)] * 5


def n2(mut=False):
    """the natural places"""
    p = places(mut)
    a = abs(2 * math.log(2 / p[0][1]) - math.log(4 * NQ)) < 1e-9
    b = abs(p[1][1] ** 2 * N * 1.5 - 1) < 1e-3
    return a and b, "; ".join(
        "%s: pace %.1e, %.1e l5, %.1f clocks" % (n, e, e / L5, 2 * math.log(2 / e)) for n, e in p
    )


def n3(mut=False):
    """one delay for all, or a delay by colour"""
    t = lambda e: 2 * (star(50) - star(1 / math.sqrt(1 - e * e)))
    place = [t(1e-4) for _ in (0.85, 1.2)]
    own = [t(1e-4 * w) for w in (0.85, 1.2)]
    wt = [t(1e-4 * w**0.5) for w in (0.85, 1.2)]
    want = 2 * math.log(1.2 / 0.85) if not mut else math.log(1.2 / 0.85)
    ok = place[0] == place[1] and abs(own[0] - own[1] - want) < 1e-6 and abs(2 * (wt[0] - wt[1]) - want) < 1e-6
    return ok, "a fixed place: no spread. Each quantum turned where it is as short as l5: colour 1.2 is %.2f clocks " \
        "ahead of 0.85; where its own weight counts, %.2f. A write brings %.0f, %.2f, %.2f quanta a clock" \
        % (own[0] - own[1], wt[0] - wt[1], *(NQ / w for w in WR))


def shell(a, m=1.0):
    """two outsides cut at a and joined: energy and sideways push for each volume of the sheet, G = 1"""
    g = 1 - m / a**2
    s = -6 * math.sqrt(g) / (8 * PI * a)
    p = (2 * (2 * math.sqrt(g) / a) + 2 * (m / a**3) / math.sqrt(g)) / (8 * PI)
    return s, p


def n4(mut=False):
    """the bill of a thin seam"""
    rows = []
    for e in (1e-1, 1e-2, 1e-3):
        a = 1 / math.sqrt(1 - e * e)
        s, p = shell(a)
        A, W = 2 * PI**2 * a**3, 3 * PI / 8
        # own energy over pace; on light, sum of T_kk over the sphere in far colours, is the same number
        rows.append((e, s * A / W / e, p * A / W * e, p / abs(s) * 3 * e * e))
    # the sheet's own books: a sheet that keeps its place for each a has d(s a^3)/da = -3 p a^2
    a, h = 1.3, 1e-5
    d = (shell(a + h)[0] * (a + h) ** 3 - shell(a - h)[0] * (a - h) ** 3) / (2 * h)
    q = shell(a)[1] if not mut else shell(a)[1] * 0.9
    books = abs(d + 3 * q * a * a)
    last = rows[-1]
    ok = books < 1e-8 and abs(last[1] + 4) < 1e-4 and abs(last[2] - 4 / 3) < 1e-4 and abs(last[3] - 1) < 1e-4
    e = pace(L5)
    return ok, "own %.4f E x pace, so %.4f E on a ray at any pace; sideways push %.4f E/pace; push over density 1/(3 " \
        "pace^2). At one l5: own %.1e E (sewn: half), ray -4 E, push %.1e E, that is %.3f/l5^4, or %.0e/l5^4 at 760 l5" \
        % (last[1], last[1], last[2], -4 * e, 4 / 3 / e, 1 / (4 * PI), 1 / (4 * PI) / 760)


def n5(mut=False):
    """a smooth turn: r^2 = 1 + x^2, pace^2 = (x^2 + b^2)/(1 + x^2)"""
    out = []

    def parts(x, b):
        r, q = math.sqrt(1 + x * x), x * x + b * b
        rp, rpp = x / r, 1 / r**3
        Ap = x / q - x / r**2
        App = 1 / q - 2 * x * x / q**2 - 1 / r**2 + 2 * x * x / r**4
        rho = 3 * ((1 - rp**2) / r**2 - rpp / r) / (8 * PI)
        pr = 3 * ((rp**2 - 1) / r**2 + Ap * rp / r) / (8 * PI)
        pt = (App + Ap**2 + 2 * Ap * rp / r + 2 * rpp / r + (rp**2 - 1) / r**2) / (8 * PI)
        return 2 * PI**2 * r**3 / (3 * PI / 8), math.sqrt(q) / r, rho, pr, pt

    for b in (0.1, 0.01, 0.001):
        def ray(x):
            v = parts(x, b)
            return v[0] * (v[2] + v[3]) / v[1]

        def push(x):
            v = parts(x, b)
            return v[0] * v[4]

        cut = [0, b, 10 * b, 1.0, 60.0]
        I = [2 * sum(quad(g, u, v, limit=200)[0] for u, v in zip(cut, cut[1:])) for g in (ray, push)]
        lo = parts(0, b)
        out.append((b, I[0], max(abs(parts(x, b)[2]) for x in (0, b, 0.3, 2)), lo[3] * lo[0], I[1] * b))
    v = out[-1]
    ok = abs(v[1] - (-4 if not mut else -6)) < 0.02 and v[2] < 1e-12 and abs(v[3] + 2) < 1e-9 \
        and abs(v[4] - PI / 3) < 0.02
    return ok, "a smooth turn costs a ray %s E for b = 0.1, 0.01, 0.001; it has no energy density anywhere; it draws " \
        "along the way with %.2f E/c, the price of a round opening; sideways %.2f E/pace" \
        % (", ".join("%.3f" % q[1] for q in out), -v[3], v[4])


def n6(mut=False):
    """what the lines and the two planes of 4.3 give"""
    # E = pi^2 s a^2 ell, the price of a round opening is 2 E/a, the draw at most 2.4 s a^2
    out = [2.4 / (2 * PI**2 * ell / a) if not mut else 2.4 * ell / a for a, ell in SIZE]
    ok = 1e-10 < out[0] < 1e-8 and 1e-13 < out[1] < 1e-11
    return ok, "their draw is %.1e or %.1e of the price 2 E/c, so of the clocks' turn; of light's turn nought: what " \
        "draws as hard as it weighs doesn't touch light that runs along it" % tuple(out)


def rate2(e, w, Q=0.0):
    """a sheet with push = p(density), slope w, between two outsides with lines Q: growth rate squared, own clock"""
    lo, hi = 0.0, 1.0                  # f = (1 - m)(1 - Q m), m = 1/a^2; find m with f = e^2
    for _ in range(200):
        m = (lo + hi) / 2
        lo, hi = (m, hi) if (1 - m) * (1 - Q * m) > e * e else (lo, m)
    a = 1 / math.sqrt(m)
    f0 = (1 - m) * (1 - Q * m)
    fp = (2 * (1 + Q) * m - 4 * Q * m * m) / a
    fpp = (-6 * (1 + Q) * m + 20 * Q * m * m) / a**2
    return -(fpp / 2 - fp**2 / (4 * f0) + (2 + 3 * w) * (fp / (2 * a) - f0 / a**2))


def n7(mut=False):
    """does it stand?"""
    far = [e * math.sqrt(rate2(e, 1.0)) for e in (1e-2, 1e-3, 1e-4)]
    need = []
    for e in (1e-2, 1e-3):
        lo, hi = 0.0, 1e9
        for _ in range(200):
            w = (lo + hi) / 2
            lo, hi = (w, hi) if rate2(e, w) > 0 else (lo, w)
        need.append(w * 3 * e * e)
    cold = 1e-4 * math.sqrt(abs(rate2(1e-4, 0.0, 1.0)))
    ok = abs(far[-1] - 1) < 1e-3 and abs(need[-1] - (1 if not mut else 0.5)) < 1e-3 and cold < 1e-4
    e = pace(L5)
    return ok, "off e-fold in %.4f clocks at every pace, if its sound isn't faster than light; its push must " \
        "answer, to stand, with slope 1/(3 pace^2) = %.1e, sound %.0e times light's. In one crossing it is off " \
        "(2/pace)^2 = %.0e times; a cold one at pace 1e-4 has at most %.0e a clock" \
        % (1 / far[-1], 1 / (3 * e * e), 1 / math.sqrt(3) / e, (2 / e) ** 2, cold)


def kind():
    """ground motion next to a face, one kind of field: -k/rho^5 (heat 1/(2 pi rho) turned round, hyperbolic room)"""
    g = lambda w: w * w * (w * w + 0.25) * math.tanh(PI * w) / (8 * PI**2) / math.expm1(2 * PI * w)
    return quad(g, 1e-9, 30)[0]


def fall(kG, m=30):
    """fall toward the face with that energy in the law; lengths in the guessed turn (2 pi/3 k G)^(1/5)"""
    t = (2 * PI / 3 * kG) ** 0.2

    def rhs(y, Y):
        R, P, a, B = Y
        r, u = 1 + t * t * R, 3 / (2 * PI) * math.exp(-5 * max(a, -60))
        return [P, B * P + 10 * PI / 3 * r * u, B, -B * B - 3 * B * P * t * t / r - 8 * PI * t * t * u]

    x = m * t
    r = math.sqrt(1 + x * x)
    ev = [lambda y, Y: Y[1], lambda y, Y: Y[2] + 7, lambda y, Y: t * t * Y[0] - 10]
    ev[1].terminal = ev[2].terminal = True
    s = solve_ivp(rhs, [m, -m], [(r - 1) / t**2, m / r, math.log(m / r), 1 / m - t * x / r**2], rtol=1e-10,
                  atol=1e-13, events=ev, method="DOP853")
    z = s.y_events[0][0]
    return t, float(s.t_events[0][0]), math.exp(z[2]), float(z[3]), float(s.t[-1]), math.exp(s.y[2, -1])


def n8(mut=False):
    """what the ground motion gives by nature"""
    k = kind()
    t, y, p, B, end, _ = fall(k * G)
    q = fall(1e-9)
    if mut:
        y *= 1.5 ** 0.2                                          # as if light's turn took half as much again
    ok = abs(y - 1) < 1e-4 and abs(q[1] - 1) < 1e-3 and abs(p - 1) < 1e-4 and abs(B - 1) < 1e-3 and end > 0
    return ok, "one kind has -%.1e/rho^5. The sphere stops shrinking at (2 pi/3 k G5 c^2)^(1/5) = %.0f l5 (5 kinds: " \
        "%.0f), %.1f clocks over and back; there clocks still slow down at the full rate (%.4f), and all ends %.0f l5 " \
        "farther. At one l5 it would be %.0e times too much for light, and %.0e of the clocks' need, wrong sign" \
        % (k, t / L5, t / L5 * 5**0.2, 2 * math.log(2 / t), B, t / L5 * (1 - end), (t / L5) ** 5, 2 * PI * k)


def late(e, mu):
    """light on its way out at pace e meets a shell of weight mu (share of the hole's) that falls in: extra time"""
    d = 1 / math.sqrt(1 - e * e) - 1
    g = lambda m: quad(lambda s: math.exp(s) / (1 - (1 + m) / (1 + d + math.exp(s) - 1e-12) ** 2), math.log(1e-12),
                       math.log(50.0), limit=400)[0]
    return g(mu) - g(0.0)


def n9(mut=False):
    """the shove, its sign and its size"""
    rows = []
    for e, mu in ((1e-2, 3e-5), (1e-2, 9e-5), (1e-2, -9e-5), (1e-3, 5e-7)):
        rows.append((late(e, mu), -0.5 * math.log(1 - mu / e**2) * (1 if not mut else -1)))
    ok = all(abs(u - v) < 2e-3 * abs(v) + 2e-4 for u, v in rows) and rows[0][0] > 0 > rows[2][0]
    e, t = pace(L5), (2 * PI / 3 * kind() * G) ** 0.2
    return ok, "extra time = -1/2 ln(1 - share/pace^2): weight above nought holds back (%.3f, %.3f), below helps " \
        "(%.3f). One quantum at one l5: %.1e clocks; %.1e of them shut it, at 760 l5 %.0e; at pace 1.2e-14 one does" \
        % (rows[0][0], rows[1][0], rows[2][0], 0.5 / (NQ * e * e), NQ * e * e, NQ * t * t)


def n10(mut=False):
    """two weights, or one"""
    e2, n, shut = 1e-3, 5000, None                             # pace^2 at the start; shells of E/n each
    ours = theirs = 1.0
    for i in range(n):                                         # two outsides, the seam keeps its size
        ours, theirs = ours + 1 / n, theirs - 1 / n
        if ours - 1 >= e2:
            shut = (i + 1) / n
            break
    inside, far = [], []                                       # sewn: one outside, shells come in and go out
    for i in range(1, n):
        come, gone = n - i, i
        inside.append(1.0 if not mut else 1 + gone / n)
        far.append(inside[-1] + (come + gone) / n)
    ok = abs(shut - e2) < 1.5 / n and max(inside) == 1.0 and max(far) - min(far) < 1e-12
    e = pace(L5)
    t = (2 * PI / 3 * kind() * G) ** 0.2
    return ok, "two outsides: our end is shut after a share pace^2 of the README, %.0e, that is %s clocks (at 760 l5 " \
        "%s). One outside, sewn: the seam's weight never changes; light going out meets light coming in and is held " \
        "back by some 1/(2 T pace^2) = %.0e clocks at most, all alike" \
        % (e * e, ", ".join("%.0e" % (w * e * e) for w in WR), ", ".join("%.0e" % (w * t * t) for w in WR),
           1 / (2 * WR[0] * e * e))


def hill(kind_, l, w, eps=1e-9):
    """share of a wave that one hill lets by, the sum of shares, and the let-by wave's phase"""
    if kind_ == "bulk":
        V, nu = (lambda r: f(r) * ((l * (l + 2) + 0.75) / r**2 + 2.25 / r**4)), l + 1
    else:
        V, nu = (lambda r: f(r) * l * (l + 1) / r**2), l + 0.5
    R = max(60.0, 30 / w)

    def rhs(s, Y):
        r = 1 + math.exp(s)
        j, q = r * r / (r + 1), V(r) - w * w
        return [j * Y[1], j * q * Y[0], j * Y[3], j * q * Y[2]]

    x0 = star(1 + eps)
    y = solve_ivp(rhs, [math.log(eps), math.log(R - 1)],
                  [math.cos(w * x0), -w * math.sin(w * x0), -math.sin(w * x0), -w * math.cos(w * x0)],
                  rtol=1e-9, atol=1e-30, method="DOP853").y[:, -1]
    psi, d, z = complex(y[0], y[2]), complex(y[1], y[3]), w * star(R)
    h = lambda z: math.sqrt(PI * z / 2) * complex(jv(nu, z), -yv(nu, z))
    a, b = h(z), (h(z * 1.00001) - h(z * 0.99999)) / (2e-5 * z) * w
    ac, bc = a.conjugate(), b.conjugate()
    A, B = (psi * bc - d * ac) / (a * bc - b * ac), (d * a - psi * b) / (a * bc - b * ac)
    return 1 / abs(A) ** 2, 1 / abs(A) ** 2 + abs(B / A) ** 2, A


def n11(mut=False):
    """the two hills: light on our plane, one lobe"""
    rows = []
    for w in (0.85, 1.03, 1.2, 1.5):
        t, one, _ = hill("plane", 1, w)
        d = float(np.angle(hill("plane", 1, w + 1e-3)[2] / hill("plane", 1, w - 1e-3)[2])) / 2e-3
        rows.append((w, t, one, -d))
    low = hill("bulk", 0, 0.02)[0] / ((PI / 2) * 0.02**3)
    ok = all(abs(q[2] - (1 if not mut else 2)) < 1e-5 for q in rows) and abs(low - 1) < 0.02
    return ok, "; ".join(
        "colour %.2f: %.1f in 100 over at the first go, %.0e after 87 clocks more, rest home, %.1f clocks later"
        % (w, 100 * t * t, t / (2 - t) - t * t, 2 * d) for w, t, _, d in rows)


def n12(mut=False):
    """waves shut in between the hills"""
    L = 2 * math.log(2 / pace(L5))
    w = PI / L
    life = [(k, l, L / hill(k, l, w)[0]) for k, l in (("bulk", 0), ("bulk", 1), ("bulk", 3), ("bulk", 6), ("plane", 1),
                                                    ("plane", 3), ("plane", 5))]
    ok = life[0][2] < 1e5 and life[3][2] > 1e28 and all(q[2] > (0 if not mut else 1e6) for q in life)
    ring = [f(r) / r**2 for r in (1.001, 1.01, 1.1, math.sqrt(2), 2.0)]    # l^2 f/r^2: least at the seam
    return ok and ring[0] < ring[1] < ring[2] < ring[3] > ring[4], "slowest waves, colour %.3f, last %s clocks; so " \
        "some outlast a write; at the seam light can ring round and stay" \
        % (w, ", ".join("%.0e (%s, %d lobes)" % (q[2], q[0], q[1]) for q in life))


def n13(mut=False):
    """the cold one beside it, and the least pace that bears the stream"""
    out = []
    for e in (1e-2, 1e-3, 1e-4):
        r = 1 / math.sqrt(1 - e)                                # f = (1 - 1/r^2)^2 = e^2
        t = quad(lambda s: math.exp(s) / f(r + math.exp(s) - 1e-9) ** 2, math.log(1e-9), math.log(9.0), limit=400)[0]
        out.append(2 * t * e)
    ok = abs(out[-1] - (1 if not mut else 2)) < 5e-3
    least = []
    for w in WR:
        e = 1e-9
        for _ in range(60):
            e = math.sqrt(2 * math.log(2 / e) / w)
        least.append(e)
    e = pace(L5)
    return ok, "cold: over in %.3f c/pace, %.1e clocks at one l5's pace, no logarithm. Least pace where what's under " \
        "way weighs less than what is left, warm and sewn: %.0e, %.0e, %.0e" % (out[-1], 1 / e, *least)


def n14(mut=False):
    """a quantum that isn't spread round: how much harder it shoves near by"""
    q = math.sqrt(2) if not mut else 1.0
    F = lambda x: math.sinh(q * (PI - x)) / (4 * PI * math.sinh(q * PI) * math.sin(x))
    whole = quad(lambda x: 4 * PI * math.sin(x) ** 2 * F(x), 1e-9, PI - 1e-9)[0]
    ok = abs(whole - 1 / 3) < 1e-6                              # the round part of the law: (0 - 3) F = -1/(2 pi^2)
    near = F(1e-3) * 1e-3 / (1 / (6 * PI**2))
    e = pace(L5)
    return ok, "%.2f c/b times harder at a distance b along the face than on the mean; at b = l5 and one l5 up, %.1f " \
        "clocks. Share of the face so near: %.0e" % (near, near / L5 * 0.5 / (NQ * e * e), 4 / 3 * PI * G / (2 * PI**2))


def n15(mut=False):
    """794: is it the place where the two faces meet, and can the difference be told?"""
    e = pace(L5)
    # sizes: the seam is wider than the meeting sphere by rho^2/2c; bits: its area holds that much more
    wide, bits = e * e / 2, 1.5 * e * e * N
    hz = lambda b: 1.5 * b * b                                   # check: area (1 + rho^2)^(3/2)
    size = abs(((1 + 1e-6) ** 1.5 - 1) - hz(1e-3)) < 1e-11
    # clocks: on the everlasting hole's still cut the pace runs x/sqrt(1 + x^2), and goes through nought with one slope
    # to -pace; the seam's is +pace on both sides.  So past it the two clocks differ in sign, whatever rho is.
    turn = [(pace(x) - pace(-x)) / (2 * x) for x in (1e-2, 1e-4)]
    seam = [(pace(abs(x)) - pace(abs(-x))) / (2 * x) for x in (1e-2, 1e-4)]
    # who falls in from rest far off is at the height rho a time rho^2/2c (+) before the sphere by its own clock, and has
    # the speed 1 - pace^2/2 there against one who stands
    gap = quad(lambda r: r, 1, math.sqrt(1 + 1e-6))[0]            # dT = dr / sqrt(1 - f) = r dr
    # from outside: the echo of the far hill comes after two crossings
    echo = 2 * 2 * math.log(2 / e)
    ok = size and abs(turn[1] - 1) < 1e-6 and max(map(abs, seam)) < 1e-12 and abs(gap - 0.5e-6) < 1e-12 \
        and (echo > 80 if not mut else echo < 1)
    m = [wide * v[0] for v in SIZE]
    return ok, "wider by %.1e c, %.0e or %.0e m, %.0e l5; room for %.1e bits more of %.1e; one who falls passes " \
        "from the one to the other in %.0e clocks. Still clocks keep their sign at the seam and " \
        "turn it at the sphere, at every height. From our sky the first sign is an echo after %.0f clocks" \
        % (wide, m[0], m[1], wide / L5, bits, N, wide, echo)


CHECKS = [n1, n2, n3, n4, n5, n6, n7, n8, n9, n10, n11, n12, n13, n14, n15]


def main():
    arg = sys.argv[1:] or ["--selftest", "--mutants"]
    bad = 0
    if "--selftest" in arg:
        for i, c in enumerate(CHECKS, 1):
            ok, txt = c()
            bad += not ok
            print("N%-2d %s  %s: %s" % (i, "ok  " if ok else "FAIL", c.__doc__.split("\n")[0], txt))
    if "--mutants" in arg:
        for i, c in enumerate(CHECKS, 1):
            try:
                caught = not c(True)[0]
            except (ValueError, ZeroDivisionError, OverflowError, IndexError):
                caught = True
            bad += not caught
            print("M%-2d %s" % (i, "caught" if caught else "NOT CAUGHT"))
    print("all good" if not bad else "%d bad" % bad)
    return 1 if bad else 0


if __name__ == "__main__":
    sys.exit(main())
