#!/usr/bin/env python3
"""check_still_817.py: a second reader's sums on STILL-817.md (items 817 to 820).  Own code, own roads.  Q1 to Q16.

Signs - + + ...; c = hbar = 1 in formulas; K = 8 pi G/c^4.  r = weight + push along our three directions (their mean).
  exact, tried in numbers  Q1 Q3 Q4 Q5 Q6 Q7 Q9 Q10 Q11 Q12 Q15 Q16     computed  Q2 Q8 Q13 Q14
  READ in the record: l, walls' reach, the foot's depth, heavy field's wave cos^2 u (OURPLANE-660), light field's w.
  Recalled: our sky's weights.  Assumed: Einstein's law; thin sheets.  No sum goes through a last edge (484).
Ricci is taken from numbers for the metric's first and second slopes, any metric, not only diagonal ones.
Usage: --selftest (one line a check), --mutants (one a check, every one must fail).
"""
import itertools
import math
import sys

import numpy as np
import sympy as sp
from scipy.integrate import quad

C, G, HB, EV = 299792458.0, 6.6743e-11, 1.054571817e-34, 1.602176634e-19
ELL = (0.667e-9, 10.607e-6)
FOOT = (29e-9, 0.41e-3)                                         # m, READ, BULKMAP-815, most heat
KP = 8 * math.pi * G / C ** 4
RHOC = 3 * (67.4e3 / 3.0857e22) ** 2 * C ** 2 / (8 * math.pi * G)
MAT, DE = .315 * RHOC, .685 * RHOC
LP2 = HB * G / C ** 3


def near(x, y, tol=1e-6):
    return abs(x - y) <= tol * max(abs(y), 1e-300)


def ricci_at(g, X, pt):
    """Ricci at one point from g, dg, ddg as numbers; any symmetric metric"""
    n = len(X)
    val = lambda e: float(sp.sympify(e).subs(pt).evalf(30))
    g0, d1, d2 = np.zeros((n, n)), np.zeros((n, n, n)), np.zeros((n, n, n, n))
    for a in range(n):
        for b in range(a, n):
            e = sp.sympify(g[a, b])
            if e == 0:
                continue
            g0[a, b] = g0[b, a] = val(e)
            for i in range(n):
                ei = sp.diff(e, X[i])
                if ei == 0:
                    continue
                d1[i, a, b] = d1[i, b, a] = val(ei)
                for j in range(i, n):
                    v = val(sp.diff(ei, X[j]))
                    d2[i, j, a, b] = d2[j, i, a, b] = d2[i, j, b, a] = d2[j, i, b, a] = v
    gi = np.linalg.inv(g0)
    low = (np.einsum('bac->abc', d1) + np.einsum('cab->abc', d1) - d1) / 2       # G_a,bc
    Ga = np.einsum('ad,dbc->abc', gi, low)
    dgi = -np.einsum('ab,ibc,cd->iad', gi, d1, gi)
    dlow = (np.einsum('ibac->iabc', d2) + np.einsum('icab->iabc', d2) - d2) / 2
    dGa = np.einsum('iad,dbc->iabc', dgi, low) + np.einsum('ad,idbc->iabc', gi, dlow)
    R = np.einsum('aabc->bc', dGa) - np.einsum('caab->bc', dGa)
    R += np.einsum('aad,dbc->bc', Ga, Ga) - np.einsum('acd,dab->bc', Ga, Ga)
    return R, g0


def q1(m=0):
    """lines: r counts those of a charge at rest that run down a hidden way, and a still magnet's; hidden magnetic 0"""
    n = 6                                                       # t, three of ours, two hidden
    eta = np.diag([-1.] + [1.] * (n - 1))

    def r(F):
        FF = F @ (eta if not m else np.eye(n)) @ F.T            # mutant: the time leg counted with the wrong sign
        T = FF - eta * np.trace(F @ eta @ F.T @ eta) / 4
        return T[0, 0] + T[1:4, 1:4].trace() / 3

    def one(a, b):
        F = np.zeros((n, n))
        F[a, b], F[b, a] = 1, -1
        return r(F)
    down, ours, magnet, hidden = one(0, 4), one(0, 1), one(1, 2), one(4, 5)
    return near(down, 1) and near(ours, 2 / 3) and near(magnet, 2 / 3) and abs(hidden) < 1e-12, \
        "still lines, no change in time: down the depth %.2f, ours %.2f, a magnet's %.2f; hidden magnetic %.0f" \
        % (down, ours, magnet, hidden)


def q2(m=0):
    """spin one half: only change in time and along us enters, but r can be below nought at a place; not on the whole"""
    s = [np.array(q, complex) for q in ([[0, 1], [1, 0]], [[0, -1j], [1j, 0]], [[1, 0], [0, -1]])]
    al = [np.kron(s[0], q) for q in s]
    be = np.kron(s[2], np.eye(2))
    M = .2

    def wave(p):
        e, U = np.linalg.eigh(al[2] * p + be * M)
        return e[-1], U[:, -1] if abs(U[:, -1][0]) > 1e-9 else U[:, -2]
    x = np.linspace(0, 2 * np.pi, 721)
    psi, dt, dx = 0, 0, 0
    for p, a in ((1, 1.), (6, .45 if not m else 0)):
        e, u = wave(p)
        w = a * u[:, None] * np.exp(1j * p * x)
        psi, dt, dx = psi + w, dt + e * w, dx + p * w           # i d/dt, -i d/dx: both waves of positive energy
    rho = (psi.conj() * dt).sum(0).real
    push = (psi.conj() * (al[2] @ dx)).sum(0).real
    r = rho + push / 3
    return r.min() < -.05 and r[:-1].mean() > .5, "two waves of positive energy: r from %.2f to %.2f, mean %.2f" \
        % (r.min(), r.max(), r[:-1].mean())


def q3(m=0):
    """whatever looks alike to all who move along us has r = 0, by any law; odd kinetic terms, and ties to the bend"""
    y, xi = sp.symbols('y xi')
    A, N, f = (sp.Function(q)(y) for q in 'ANf')
    d = lambda q: sp.diff(q, y)
    # T of a field tied to the bend, xi R f^2: parts that don't go with g: f's own slopes (none along us) and
    # xi (R_ab - D_a D_b) f^2;  on -N^2 dt^2 + A^2 dx^2 + dy^2 at rest
    Rtt = d(A ** 3 * d(N)) / (N * A ** 3)                       # R_tt/N^2
    Rxx = -d(A ** 2 * N * d(A)) / (N * A ** 3)                  # R_xx/A^2
    D = -(d(N) / N - d(A) / A) * d(f ** 2)                      # (D_u D_u + D_x D_x) f^2 with f(y) only
    r = xi * ((Rtt + Rxx) * f ** 2 - D)
    c = sp.Function('c')(y)
    alike = sp.simplify(r.subs(N, 3 * A if not m else 3 * A ** 2).doit()) == 0
    flux = sp.simplify((r.subs(N, c * A).doit() - xi * d(A ** 4 * f ** 2 * d(c)) / (A ** 4 * c)))
    # P(X): r = P_X (what moves): below nought where P_X is
    X0, v = -.5 * 1.2 ** 2, 1.2
    PX = 1 + 2 * 1.0 * X0                                       # P = X + X^2, X = -v^2/2
    odd = PX * v * v
    return alike and flux == 0 and odd < 0, \
        "alike for all: 0; else a still field tied to the bend counts, as (A^4 f^2 c')': harmless; X + X^2: %.2f" % odd


def q4(m=0):
    """light's law for a bulk that moves, two hidden ways, sky bent, hidden shape breathing: one term more"""
    t, r, th, ph, y, z = X = sp.symbols('t r th ph y z')
    k = sp.Rational(1, 5)
    A = 1 + t * y / 3 + z ** 2 / 5 + t ** 2 / 7 + y * z / 9
    N = 1 + y / 4 + t * z / 6 + y ** 2 / 8 + t / 11
    h = 1 + y * z / 7 + y ** 2 / 10
    b = 1 + t / 4 + t ** 2 / 9
    A2 = A ** 2
    pt = {t: .3, r: .4, th: 1.1, ph: .2, y: .5, z: .7}
    out = []
    for br in (0, 1):
        H2 = h * (b ** 2 if br else 1)
        g = sp.diag(-N ** 2, A2 / (1 - k * r ** 2), A2 * r ** 2, A2 * r ** 2 * sp.sin(th) ** 2, H2, H2)
        R, g0 = ricci_at(g, X, pt)
        Kr = R[0, 0] / -g0[0, 0] + sum(R[i, i] / g0[i, i] for i in (1, 2, 3)) / 3
        c, D = N / A, lambda q: sp.diff(q, t) / N
        box = (sp.diff(A ** 4 * sp.diff(c, y), y) + sp.diff(A ** 4 * sp.diff(c, z), z)) / (A ** 4 * c * H2)
        H = D(A) / A
        rest = float((box - (2 if not m else -2) * D(H) + 2 * k / A2).subs(pt))
        more = float((2 * (D(D(b)) - H * D(b)) / b).subs(pt))
        out.append((Kr - rest, more))
    return abs(out[0][0]) < 1e-9 and near(out[1][0], -out[1][1], 1e-8) and abs(out[1][1]) > .01, \
        "K r - (box c/c - 2 dH/dt + 2k/A^2) = %.0e; hidden ways breathing: %.4f = -n(b''/b - H b'/b) = %.4f" \
        % (abs(out[0][0]), out[1][0], -out[1][1])


def q5(m=0):
    """638 whole with a lumpy moving sky: waves, and an angle that runs along us; all 36 parts; who may be in it"""
    X = u, v, x1, x2, z, w1, w2, w3 = sp.symbols('u v x1 x2 z w1 w2 w3')
    l, a = 3, sp.Rational(5, 4)
    Om = 1 + z / l + (w1 + w2 + w3) / a
    s = sp.Rational(3, 5)                                       # K theta'^2
    F = -s / 2 * (x1 ** 2 + x2 ** 2) + sp.cos(u) * (x1 ** 2 - x2 ** 2) + u * (x1 ** 3 - 3 * x1 * x2 ** 2)
    if m:
        F += z ** 2 / 3                                         # an uneven part
    g = sp.zeros(8)
    g[0, 0], g[0, 1], g[1, 0] = F / Om ** 2, -1 / (2 * Om ** 2), -1 / (2 * Om ** 2)
    for i in range(2, 8):
        g[i, i] = 1 / Om ** 2
    pt = dict(zip(X, (.3, .2, .4, -.6, .5, .3, .7, .2)))
    R, g0 = ricci_at(g, X, pt)
    W = R + 7 * (1 / l ** 2 + 3 / float(a) ** 2) * g0
    W[0, 0] -= float(s)
    lf = [.05 * DE, .13 * DE]
    share = [MAT / (MAT + q) for q in lf]
    return np.abs(W).max() < 1e-9 and .7 < share[1] < share[0] < .92, \
        "worst of 36: %.0e; but matter, on our plane only and not in it, is %.2f to %.2f of what moves in our sky" \
        % (np.abs(W).max(), share[1], share[0])


def q6(m=0):
    """equal sum over all moments: of one circling thing alone only ground motion is left; with a clock all is kept"""
    D, al = 40, 1.9
    k = np.arange(D)
    amp = np.exp(-al ** 2 / 2 + k * math.log(al) - np.array([math.lgamma(i + 1) for i in k]) / 2)
    ph = 2 * np.pi * np.arange(64) / 64
    a = np.diag(np.sqrt(k[1:]), 1)
    v2 = ((1j * (a.T - a)) @ (1j * (a.T - a))).real / 2
    left = {}
    for n in (0, 4):                                            # n = 0: equal; n = 4: with a phase put in by hand
        psi = (amp[:, None] * np.exp(1j * np.outer(n - k, ph))).sum(1)
        psi /= np.linalg.norm(psi)
        left[n] = (psi.conj() @ v2 @ psi).real
    one = np.mean([((amp * np.exp(-1j * q * k)).conj() @ v2 @ (amp * np.exp(-1j * q * k))).real for q in ph])
    pair = np.zeros((D, D), complex)                            # clock |j> has energy -j; both are moved
    for q in ph:
        clock = np.exp(1j * q * k) / D ** .5 if not m else np.ones(D) / D ** .5         # mutant: it stands still
        pair += np.outer(clock, amp * np.exp(-1j * q * k)) / 64
    pair /= np.linalg.norm(pair)
    kept = np.einsum('ci,ij,cj', pair.conj(), v2, pair).real
    tot = max(abs(i - j) for i in k for j in k if abs(pair[j, i]) > 1e-9)
    return near(left[0], .5) and near(left[4], 4.5) and near(kept, one, 1e-6) and tot == 0, \
        "motion^2: each moment %.2f; equal sum alone %.2f; a phase put in %.2f; with a clock %.2f, whole energy %d" \
        % (one, left[0], left[4], kept, tot)


def q7(m=0):
    """equal sum over all turns: one part that turns leaves nought; two alike leave one state"""
    def count(chi):
        return quad(lambda t: (1 - math.cos(t)) * chi(t), 0, 2 * math.pi, limit=200)[0] / (2 * math.pi)
    ch = lambda j: (lambda t: sum(math.cos(q * t) for q in np.arange(-j, j + 1)))
    alone = [count(ch(j)) for j in (0, 1, 3)]
    two = count(lambda t: ch(3)(t) ** (2 if not m else 1))
    return near(alone[0], 1) and max(map(abs, alone[1:])) < 1e-9 and near(two, 1, 1e-9), \
        "left over: j = 0, 1, 3 alone %.0f, %.0f, %.0f; two of 3 together %.0f" % (*map(abs, alone), two)


def q8(m=0):
    """equal sum over speeds: the ways grow without end; the fastest hold nearly all; r of a crowd grows, never to 0"""
    vol = lambda Y: math.sinh(2 * Y) / 4 - Y / 2                # int sinh^2, three directions
    last = 1 - vol(19) / vol(20)
    # how much of the sum is not the same after one more push d = 1: one line of speeds, three directions
    d = 1.
    s = lambda q: math.cosh(d) - math.sinh(d) * q
    three = quad(lambda q: max(0, 1 - s(q) ** -2) / 2, -1, 1, points=[math.tanh(d / 2)])[0]
    line = [d / (2 * Y) for Y in (10, 1000)]

    def crowd(Y):                                               # one thing, equal share of all ways up to Y: mean r
        e = quad(lambda q: math.sinh(q) ** 2 * math.cosh(q) ** (2 if not m else -4), 0, Y)[0] / vol(Y)
        p = quad(lambda q: math.sinh(q) ** 4 * (1 if not m else math.cosh(q) ** -6), 0, Y)[0] / vol(Y) / 3
        return e + p, p / e
    r = [crowd(Y) for Y in (1, 3, 6)]
    return near(last, 1 - math.exp(-2), 1e-3) and three > .4 and line[1] < 1e-3 and r[2][0] > 100 * r[1][0] > 1e3 / 9, \
        "last unit of speed holds %.3f; one push changes %.2f of it (along one line %.1e, to 0); r = %.1f, %.0f, %.1e" \
        % (last, three, line[1], *(q[0] for q in r))


def q9(m=0):
    """r = 0 at each depth and light unlike: a hole.  Then our plane at rest needs r below nought; else ends unsound"""
    r, mu = sp.symbols('r mu', positive=True)
    f = r ** 2 - mu / r ** 2
    c = sp.sqrt(f) / r
    F = sp.simplify(-sp.sqrt(f) * sp.diff(c, r) * r ** 4)       # A^4 c', depth counted inward: one number
    same = sp.simplify(sp.diff(F, r)) == 0
    plane = sp.simplify((2 * f / r - sp.diff(f, r)) / sp.sqrt(f))          # K (rho + p) from the bends of the plane
    ok = sp.simplify(plane * c * r ** 4 - 2 * F) == 0 and plane.subs({r: 2, mu: 1 if not m else -1}) < 0
    return same and ok, "in the hole's bulk A^4 c' = %s at every depth; our plane's own r = %s" % (F, plane)


def q10(m=0):
    """one hole, two planes: one connected bulk that moves, a held gravity on each, and a face between"""
    mu = 1.
    f = lambda q: q * q - mu / q ** 2
    rh = mu ** .25
    out = []
    for a in (1.5, 3., 10.):                                    # plane's place; its push the held one, sigma = 1/l
        v2 = a * a * (1 if not m else .5) - f(a)                # (da/dtau)^2 = (f t')^2 - f, f t' = +a on either side
        slope = -math.sqrt(max(f(a) + v2, 0))                   # change of size as one leaves the plane
        out.append((v2, slope / a))
    smooth = 2 * rh                                             # face's rate f'/2: finite, so both halves join
    ok = all(near(v, mu / a ** 2, 1e-9) and near(s, -1) for (v, s), a in zip(out, (1.5, 3., 10.)))
    # light sent from the left plane at outside time t0: v-u stays; it meets the face, never the right plane outside
    star = lambda q: quad(lambda w: 1 / f(w), q, np.inf)[0]
    reach = star(rh + 1e-6) > star(rh + 1e-3) > star(1.5)
    return ok and reach and near(smooth, 2), \
        "size falls as 1/l on leaving either plane; both fly out, (da/dt)^2 = mu/a^2; the face is smooth, rate %.0f" \
        % smooth


def q11(m=0):
    """how unlike light gets by matter on our plane: (K r l^2/4)(e^(2y/l) - 1), the sky growing"""
    out = []
    for l, ft in zip(ELL, FOOT):
        e = KP * MAT * l * l
        out += [e / 4 * (math.exp(2 * y) - 1) for y in (1, ft / l if not m else 2)]
    return out[0] < 1e-69 and 1e-63 < out[2] < 1e-61 and out[1] > 1e-36 and out[3] > 1e-31, \
        "at 1 l %.0e, %.0e; at the foot (%.0f, %.0f l) %.0e, %.0e" \
        % (out[0], out[2], FOOT[0] / ELL[0], FOOT[1] / ELL[1], out[1], out[3])


def q12(m=0):
    """own metre with the shared beat: length a, beat 1, light a, gravity a^5; a^2 only by its own clock"""
    a = sp.symbols('a', positive=True)
    ln, tn = a, 1
    cn = ln / tn
    Gn = ln ** 2 * cn ** 3                                      # l^2 = hbar G/c^3, hbar one
    own = a ** 2 * (1 if not m else a)                          # own clock: light 1, l = a
    return sp.simplify(Gn - a ** 5) == 0 and own == a ** 2 and sp.simplify(sp.sqrt(own) - a) == 0, \
        "gravity %s by the shared beat, %s by its own clock; at half gravity %.2f and 0.50" % (Gn, own, .5 ** 2.5)


def q13(m=0):
    """ground motion's sizes, by a sum over waves, and how they hang on where it stops"""
    s = lambda d: 2 * math.pi ** (d / 2) / math.gamma(d / 2)
    one = lambda d, x: quad(lambda q: s(d) * q ** d / 2 / (2 * math.pi) ** d, 0, x)[0]
    l = ELL[1]
    l5 = (LP2 * l) ** (1 / 3)
    wall, cons = [], []
    for q in (1.53, 6):
        a = q * l5
        l8 = (LP2 * 2 * l * a ** 3 / 15) ** (1 / 6)
        wall.append(12 / (8 * math.pi) * l8 / a)
        cons.append(63 / (8 * math.pi) * (l8 / a) ** 2)
    cut = (1, math.pi, 2 * math.pi) if not m else (3, math.pi, 3.3)
    kw = [[w / one(6, x) for w in wall] for x in cut]
    kc = [[w / one(7, x) for w in cons] for x in cut]
    tev = []
    for q in ELL:
        sig = 3 * C ** 4 / (4 * math.pi * G * q * q)
        tev.append((sig * 16 * math.pi ** 2 / (HB * C)) ** .25 * HB * C / EV / 1e12)
    ok = near(max(kw[1]), 2.5, .03) and near(min(kc[1]), 4, .08) and near(tev[1], 37, .02) and near(tev[0], 4.7e3, .02)
    return ok and min(kw[0]) > 3e3 and max(kw[2]) < .03, \
        "kinds, walls and constant: stop at 1/grain %.0e, %.0e; pi/grain %.1f, %.0f; 2 pi %.2f, %.2f; %.0f, %.0f TeV" \
        % (max(kw[0]), max(kc[0]), max(kw[1]), max(kc[1]), max(kw[2]), max(kc[2]), *tev)


def q14(m=0):
    """our plane's field: half slope, half hill; no push across; comes back to the same value on the far side"""
    V = lambda u: math.cos(u) ** 2 / 2                          # its one wave; it repeats after pi
    u, h, x = 0., 2e-3, 0.
    sl = hi = 0.
    while x < 14:                                               # u'' = V'(u), started with u' = 1
        if x == 0:
            du = 1.
        f = lambda q: -math.cos(q) * math.sin(q)
        k1, l1 = du, f(u)
        k2, l2 = du + h / 2 * l1, f(u + h / 2 * k1)
        sl, hi = sl + h * k2 ** 2 / 2, hi + h * V(u + h / 2 * k1)
        u, du, x = u + h * k2, du + h * l2, x + h
        if u > math.pi / 2 - 1e-3:
            break
    ends = (-u, u)
    per = math.pi if not m else 2 * math.pi
    same = abs((ends[1] - ends[0]) / per - round((ends[1] - ends[0]) / per)) < 2e-3
    return near(sl, hi, 1e-3) and same and abs(du ** 2 / 2 - V(u)) < 1e-4, \
        "slope %.4f, hill %.4f; across the plane the angle goes %.3f of a whole turn: settled is ONE value" \
        % (sl, hi, (ends[1] - ends[0]) / math.pi)


def q15(m=0):
    """the map: kinds of region by what one may tell apart"""
    reg = list(itertools.product((-1, 0, 1), repeat=4))
    kinds = lambda key: len({key(q) for q in reg})
    hold = kinds(lambda q: (q[0] == 0, sum(w == 0 for w in q[1:])))
    sign = kinds(lambda q: (q[0], sum(w == 0 for w in q[1:])))
    walls = kinds(lambda q: (q[0], tuple(sorted(q[1:]))))
    # by the fields' values alone: ours has two, settled or turning; a wall's two if it too makes a whole turn, or three
    low = kinds(lambda q: (q[0] == 0,) + tuple(w == 0 for w in q[1:]))
    high = kinds(lambda q: (q[0] == 0,) + q[1:]) if not m else len(reg)
    bend = kinds(lambda q: ((q[0] != 0), sum(w != 0 for w in q[1:])))        # 687: conditions and amounts
    return (hold, bend, sign, walls, low, high) == (8, 8, 12, 30, 16, 54), \
        "by what holds %d; conditions, amounts %d; + leak's sign %d; + walls' sides %d; fields alone %d-%d of %d" \
        % (hold, bend, sign, walls, low, high, len(reg))


def q16(m=0):
    """growing, light alike at all depths but motion uneven: only if something streams through the depth; and turns/s"""
    X = t, x1, x2, x3, y = sp.symbols('t x1 x2 x3 y')
    pt = {t: .4, x1: 0, x2: 0, x3: 0, y: .3}
    flow = []
    for A in ((2 + t + t ** 2 / 5) * sp.exp(-y), (2 + t + t * y / 3) * sp.exp(-y)):
        R, g0 = ricci_at(sp.diag(-A ** 2, A ** 2, A ** 2, A ** 2, 1), X, pt)
        want = -3 * float(sp.diff(sp.diff(A, t) / A, y).subs(pt)) * (1 if not m else 0)
        flow.append((R[0, 4], want))
    turns = 510998.95 * EV / HB / (2 * math.pi)
    return abs(flow[0][0]) < 1e-9 and near(flow[1][0], flow[1][1], 1e-8) and near(turns, 1.236e20, 1e-3), \
        "stream: even 0, uneven %.3f = -3 d/dy(A'/A); an electron turns %.2e times a second (7.8e20 is radians)" \
        % (flow[1][0], turns)


CHECKS = [q1, q2, q3, q4, q5, q6, q7, q8, q9, q10, q11, q12, q13, q14, q15, q16]


def main():
    mut, bad = "--mutants" in sys.argv, 0
    for f in CHECKS:
        try:
            ok, txt = f(1) if mut else f()
        except Exception as ex:
            ok, txt = False, "breaks: %s %s" % (type(ex).__name__, ex)
        good = (not ok) if mut else ok
        bad += not good
        word = ("caught" if good else "MISSED") if mut else ("ok" if good else "FAIL")
        print("%-4s %s  %s" % (f.__name__.upper(), word, txt))
    print("%d of %d %s" % (len(CHECKS) - bad, len(CHECKS), "mutants caught" if mut else "checks pass"))
    return bad


if __name__ == "__main__":
    sys.exit(1 if main() else 0)
