#!/usr/bin/env python3
"""sharing_833.py -- what energy does the sharing itself have? (item 833)   Page: SHARING-833.md

Own code; nothing of the record's scripts is imported.  Units: hbar = c = k = 1 and G = 1 in the hole's own sums (r = 1);
bits are nats unless said.  Pairs of numbers: smallest; largest ell.
  exact:    E1 (empty hole), E2 (lines), E3 (proof of nought, least price), E4 (two spins), E5 (one line),
            E6 (the bill), E8 (the throat's room), E9 (the write), all checked here by numbers.
  estimate: E7 (empty space between two planes; kinds of field), E10 (the price close to the face).
  READ:     r_h, ell, 15,800 charges, lines over the neck, kappa = 1.31e-3 (0905.2562 p. 35), l5 = r_h/1.52e9 (record).
  assumed:  Einstein's law in the bulk; that a face's room is the bits its two sides
            share (READ, for another kind of bulk).
Closed here: how shares are found or read; ways of coupling two sides; states of light that keep a face quiet.
Run: python3 sharing_833.py [--selftest]     (no argument: the checks only; --selftest: the checks and the broken copies)
"""
import math
import sys

import numpy as np
from scipy.integrate import quad, solve_ivp
from scipy.optimize import minimize

PI = math.pi
LN2 = math.log(2)
HBAR, C, G4 = 1.054571817e-34, 299792458.0, 6.6743e-11
GEV = 1.602176634e-10
ELL, RH = (0.667e-9, 10.607e-6), (8.5e-18, 2.1e-16)     # READ
CL5 = 1.52e9                                             # READ: r_h in least lengths
LINES = ((2.1e9, 1.4e9), (8.1e7, 5.4e7))                 # READ: lines over the neck at a README's width
CHARGES = 15800                                          # READ
KAPPA = 1.31e-3                                          # READ: nats a kind shares across a gap, times gap^3 over area
N_BITS = 2.5e28


def near(x, y, tol=1e-9):
    return abs(x - y) <= tol * max(abs(x), abs(y), 1e-300)


def ball(n):
    """area of the unit n-sphere"""
    return 2 * PI ** ((n + 1) / 2) / math.gamma((n + 1) / 2)


# ---------------------------------------------------------------------------------------- the empty hole
def hole(r, D=5):
    """weight, heat, room in nats of an empty hole (G = 1)"""
    n = D - 2
    E = n * ball(n) * r ** (D - 3) / (16 * PI)
    h = 1e-6 * r
    f = lambda x: 1 - (r / x) ** (D - 3)
    T = (f(r + h) - f(r - h)) / (2 * h) / (4 * PI)       # half the slope of the clocks' square, over 2 pi
    S = ball(n) * r**n / 4
    return E, T, S


def e1(mut=False):
    """empty hole: E is the sum of all prices; heat x bits is two thirds of it"""
    rows = []
    ok = True
    for D in (4, 5, 8):
        E, T, S = hole(1.0, D)
        ratio = E / (T * S)
        size = lambda s: (s / S) ** (1 / (D - 2))
        paid = quad(lambda s: hole(size(s), D)[1], 0, S, limit=400)[0]       # each bit at the heat of its own moment
        if mut:
            paid = T * S                                                    # every bit at the last price
        rows.append((D, ratio, paid / E, 1 - 1 / ratio, E / S))
        ok = ok and near(ratio, (D - 2) / (D - 3), 1e-6) and near(paid, E, 1e-6)
        ok = ok and near(E / S, (D - 2) / (4 * PI), 1e-9)
    E, T, S = hole(1.0)
    lnz = S - E / T                                                         # shared nats = E/heat + ln Z
    ok = ok and near(lnz, -S / 2, 1e-6)
    return ok, "E/(heat x bits) = " + ", ".join("%.3f (D = %d)" % (a[1], a[0]) for a in rows) + "; every bit at its " \
        "own price adds up to %.6f E; what 'last price x bits' leaves out: %.3f, %.3f, %.3f E; E r/(hbar c) = %.4f " \
        "of the nats (3/4 pi); ln Z = %.3f of the nats" % (rows[1][2], *(a[3] for a in rows), rows[1][4], lnz / S)


def lined(rp, q2):
    """hole with lines, five dimensions: outer face rp, inner rp r_- = q2; weight, heat, room, the lines' part"""
    rm2 = (q2 / rp) ** 2
    e0 = 3 * PI / 8
    E = e0 * (rp**2 + rm2)
    T = (rp**2 - rm2) / (2 * PI * rp**3)
    S = 2 * PI**2 * rp**3 / 4
    return E, T, S, 2 * e0 * rm2


def e2(mut=False):
    """a mouth with lines: E = 3/2 heat x bits + the lines' part; cold: nothing of it is the sharing's"""
    e0 = 3 * PI / 8
    ok, rows = True, []
    for k in (1.0, 0.5, 0.1, 0.0):                                          # pull against an empty hole's
        q2 = math.sqrt(1 - k)
        E, T, S, L = lined(1.0, q2)
        h = 1e-5
        a, b = lined(1 + h, q2), lined(1 - h, q2)
        price = (a[0] - b[0]) / (a[2] - b[2])                               # one more nat, lines kept
        ok = ok and near(1.5 * T * S + (L if not mut else L / 2), E, 1e-9) and abs(price - T) < 1e-6
        rows.append((k, 1.5 * T * S / e0, L / e0, E / e0))
    h = 1e-4
    stiff = (lined(1 + h, 1.0)[0] + lined(1 - h, 1.0)[0] - 2 * lined(1.0, 1.0)[0]) / h**2 / e0
    n = 2 * PI**2 / 4
    one = 0.5 * stiff * (LN2 / (3 * n)) ** 2                                 # first bit more at a cold mouth, n = 1 G
    ok = ok and near(stiff, 8, 1e-3)
    nn = N_BITS * LN2
    cold = 0.5 * 8 * (LN2 / (3 * nn)) ** 2 * nn * 1.5 / LN2                  # over the warm price heat x ln 2
    return ok and one > 0, "room kept at N; pull, the sharing's part, the lines' part, all, in E: " + "; ".join(
        "%.1f: %.2f + %.2f = %.2f" % r for r in rows) + ". Cold: the size is held by the lines, as a spring of " \
        "%.2f E/r^2; one more bit costs %.0e of the warm price" % (stiff, cold)


# ---------------------------------------------------------------------------------------- does sharing have an energy?
def ent(p):
    p = np.asarray(p, float)
    p = p[p > 1e-300]
    return float(-(p * np.log(p)).sum())


def heat_state(lev, S):
    """least energy of one side whose own state has S nats: the heat state"""
    lo, hi = 1e-3, 1e4
    for _ in range(200):
        t = math.sqrt(lo * hi)
        w = np.exp(-(lev - lev.min()) / t)
        w /= w.sum()
        lo, hi = (t, hi) if ent(w) < S else (lo, t)
    return float((w * lev).sum()), t


def e3(mut=False):
    """no price sits on a bit; but a share of S nats asks at least the heat state's energy on each side"""
    rng = np.random.default_rng(3)
    lev = np.array([0.0, 0.7, 1.1, 2.0])
    H = np.kron(np.diag(lev), np.eye(4)) + np.kron(np.eye(4), np.diag(lev))
    if mut:
        H = H - 0.3 * np.kron(np.ones((4, 4)), np.ones((4, 4)))              # a term between the sides
    p = np.array([0.4, 0.3, 0.2, 0.1])
    v = np.zeros(16)
    v[[0, 5, 10, 15]] = np.sqrt(p)
    shared = np.outer(v, v)
    unlike = np.diag(v**2)                                                   # alike at each end, shares no bit
    apart = np.kron(np.diag(p), np.diag(p))
    es = [float(np.trace(H @ r)) for r in (shared, unlike, apart)]
    same = max(es) - min(es)
    worst = 1e9
    for _ in range(400):                                                     # any shared pure state of two such things
        m = rng.normal(size=(4, 4)) + 1j * rng.normal(size=(4, 4))
        m *= np.exp(-rng.uniform(0, 3) * lev)[:, None]
        m /= np.linalg.norm(m)
        ra, rb = m @ m.conj().T, m.T @ m.conj()
        S = ent(np.linalg.eigvalsh(ra))
        for r in (ra, rb):
            worst = min(worst, float((np.diag(r).real * lev).sum()) - heat_state(lev, S)[0])
    d = 1e-4
    slope = (heat_state(lev, 0.8 + d)[0] - heat_state(lev, 0.8 - d)[0]) / (2 * d)
    ok = same < 1e-12 and worst > -1e-9 and near(slope, heat_state(lev, 0.8)[1], 1e-4)
    return ok, "%.2f nats shared, or as much noise shared by nobody, or nothing in common: same energy to %.0e.  400 " \
        "shared states: none lies under the heat state of its nats (nearest %+.3f); one more nat costs %.4f, the heat " \
        "is %.4f" % (ent(p), same, worst, slope, heat_state(lev, 0.8)[1])


def e4(mut=False):
    """a bond: the shared rest state lies below the best that shares nothing"""
    sx = np.array([[0, 1], [1, 0]]) / 2
    sy = np.array([[0, -1j], [1j, 0]]) / 2
    sz = np.diag([0.5, -0.5])
    H = sum(np.kron(s, s) for s in (sx, sy, sz)).real
    if mut:
        H = np.kron(sz, sz)
    w, u = np.linalg.eigh(H)
    bits = ent(np.linalg.svd(u[:, 0].reshape(2, 2), compute_uv=False) ** 2) / LN2

    def best(x):
        a = [np.array([math.cos(t), math.sin(t) * np.exp(1j * f)]) for t, f in ((x[0], x[1]), (x[2], x[3]))]
        z = np.kron(*a)
        return float((z.conj() @ H @ z).real)

    low = min(minimize(best, x0, tol=1e-12).fun for x0 in ([0.3, 0, 1.2, 0.4], [1, 1, 0.2, 2], [0, 0, 1.5, 0]))
    gap = low - w[0]
    return near(gap, 0.5, 1e-6) and near(bits, 1, 1e-9), "two spins with a pull J between them: rest state %.2f J " \
        "with %.0f shared bit, the best without sharing %.2f J.  So parting them costs %.2f J, and all of it is J's" % (
            w[0], bits, low, gap)


# ---------------------------------------------------------------------------------------- one line: energy IS sharing
def e5(mut=False):
    """along one line: 2 pi x energy = S'' + 6 S'^2, exactly, for rest states between ends, heat, and one cut in two"""
    h = 1e-4
    d1 = lambda f, x: (f(x + h) - f(x - h)) / (2 * h)
    d2 = lambda f, x: (f(x + h) + f(x - h) - 2 * f(x)) / h**2
    six = 6.0 if not mut else 3.0
    worst = 0.0
    L, th = 1.7, 0.6
    cases = (
        (lambda x: math.log(math.sin(PI * x / L)) / 6, -PI / (12 * L * L)),                       # between two ends
        (lambda x: math.log(math.sinh(2 * PI * th * x)) / 6, PI * th * th / 3),                   # heat, from an end
    )
    for S, T in cases:                                                       # T: what light meets, rho + pressure
        for x in (0.4, 0.8, 1.2):
            worst = max(worst, abs(d2(S, x) + six * d1(S, x) ** 2 - 2 * PI * T))
    x = 0.9                                                  # beside a face: each side at rest by its own clock
    cut, warm = -1 / (24 * PI * x * x) * 2, PI / 3 * (1 / (2 * PI * x)) ** 2
    nats = N_BITS * LN2
    lanes = 4 * nats                                                         # W/E = 4 nats/(lanes x clocks)
    t0 = [lanes / n for pair in LINES for n in pair]
    sec = [t * RH[i // 2] / C for i, t in enumerate(t0)]
    n, t = 7.0, 30.0                                                         # n lanes, t clocks, heat th
    W, S = n * PI * th * th / 12 * t, n * PI * th / 6 * t
    ok = worst < 1e-4 and near(cut, -warm, 1e-9) and near(W, 3 * S * S / (PI * n * t)) and near(W, th * S / 2)
    ok = ok and near(lanes, 6.9e28, 0.01) and 0.9e-6 < sec[0] < 1.5e-6 and 5e-4 < sec[2] < 1e-3
    return ok, "law kept to %.0e.  Beside a face, nothing shared across it: below nought by just the heat that " \
        "sharing gives (%.4f, %.4f).  N bits in lanes: least energy = half of heat x bits = 4 nats/(lanes x clocks) " \
        "E; just E on the neck's lines in %.1e to %.1e; %.1e to %.1e s, on 15,800 lines %.1e clocks" % (
            worst, cut, warm, *sec, lanes / CHARGES)


# ---------------------------------------------------------------------------------------- the bill for light
def e6(mut=False):
    """turning light at a bare narrowest sphere: 4 E, and what the law on energy and sharing asks for it"""
    rows, ok = [], True
    for D in (4, 5, 8):
        n = D - 2
        E, _, S = hole(1.0, D)
        w = 1e-3
        amp = 4 * E / (ball(n) * w * math.sqrt(PI))                          # 4 E below nought, spread over w
        f = lambda x, y: [y[1], y[0] * 8 * PI / n * amp * math.exp(-((x / w) ** 2))]
        s = solve_ivp(f, (-8 * w, 8 * w), [1.0, -1.0], rtol=1e-10, atol=1e-12, max_step=w / 5)
        out = s.y[1, -1]                                                     # the sphere's pace after: +1
        slope = 8 * PI * E / S if not mut else 4 * E / S                     # drop of S', in nats a radius
        ends = (slope / 2) * S / (2 * PI) / E                                # above nought, where S' starts and ends
        far = 2 ** (1 / n)
        built = quad(lambda r: S * r**n * n / r, 1, far)[0] / S              # restricted focussing: S' = +n (area/4G)/r
        ok = ok and near(out, 1, 2e-2) and near(slope, 2 * n, 1e-9) and near(built, 1, 1e-9) and near(ends, 2, 1e-9)
        rows.append((D, out, slope, far, ends))
    far3 = 3**3 - 1
    return ok, "; ".join("D = %d: pace of the sphere -1 to %+.2f for 4 E, the slope of the shared count has to drop " \
        "by %.0f N a radius, N nats serve light from %.2f radii, %.0f E above nought at each end" % r
                         for r in rows) \
        + "; from 3 radii %d N" % far3


def e7(mut=False):
    """empty space's price: 1.3 hbar c/gap a bit; N bits; and how many kinds a hump of a given thickness takes"""
    z5 = sum(k**-5.0 for k in range(1, 4000))
    c4 = math.gamma(2.5) * z5 / (4 * PI) ** 2.5                              # energy -c4/gap^4 a kind, for each area
    mode = -quad(lambda k: k**3 * math.log1p(-math.exp(-2 * k)), 0, 40)[0] / (16 * PI**2)
    price = c4 / KAPPA * LN2 * (1 if not mut else 2)
    bit = 3 / (4 * PI) * LN2                                                 # the README's own bit, hbar c/r_h
    e = {g: price / g / bit for g in (4.2, 6.2, 8.4, 10.9, 13)}
    ray = 5 * c4                                                             # weight + push across, times gap^5
    kinds = lambda w: 4 * 3 / (4 * PI) / 4 * CL5**3 * w**4 / ray             # 4 E = kinds x ray x area/w^4
    thick = lambda k: (k / kinds(1.0)) ** 0.25 * CL5
    ok = near(mode, c4, 1e-6) and near(price, 1.3, 0.01) and near(e[6.2], 1.27, 0.01) and near(e[13], 0.60, 0.02)
    ok = ok and 120 < thick(5) < 160
    return ok, "%.2f hbar c/gap a bit; N bits across %s radii: %s E below nought.  Kinds for 4 E on a ray: %.0e in " \
        "a hump 2/3 of a radius thick, %.0e in 1/3 (gravity bears some %.0e); five kinds do it only in %.0f l5" % (
            price, ", ".join("%g" % g for g in e), ", ".join("%.2f" % v for v in e.values()), kinds(2 / 3),
            kinds(1 / 3), CL5**3, thick(5))


def e8(mut=False):
    """a README on the lines: how wide the throat, its bill, the bits its room holds"""
    rows, ok = [], True
    for pair in LINES:
        for n in pair:
            w2 = CHARGES / n                                                 # lines go as width squared
            bill, room, own = 4 * w2, w2 ** (1.5 if not mut else 1), w2
            E, T, S = hole(math.sqrt(w2))
            ok = ok and near(1.5 * T * S / hole(1.0)[0], own, 1e-6) and near(S / hole(1.0)[2], room, 1e-6)
            rows.append((math.sqrt(w2), bill, room))
    ok = ok and 2.9e-5 < rows[0][1] < 3.1e-5 and 1e-3 < rows[3][1] < 1.3e-3
    return ok, "width %.1e to %.1e; %.1e to %.1e r_h; bill %.0e to %.0e; %.0e to %.0e E; room %.0e to %.0e; %.0e to " \
        "%.0e N.  The bill is 4 times that room's own energy at every width" % (
            rows[0][0], rows[1][0], rows[2][0], rows[3][0], rows[0][1], rows[1][1], rows[2][1], rows[3][1],
            rows[0][2], rows[1][2], rows[2][2], rows[3][2])


# ---------------------------------------------------------------------------------------- the hold and the write
def e9(mut=False):
    """the hold as a function of how much is shared: E goes by the count alone, and one whole is cheapest"""
    E1, T1, S1 = hole(1.0)
    rows, ok = [], True
    for w in (1e-3, 1 / 8, 1 / 2, 1.0):
        r = w ** (1 / 3)
        E, T, S = hole(r)
        ok = ok and near(S / S1, w, 1e-9) and near(E / E1, w ** (2 / 3), 1e-9)
        draw = T * 3 * S / r / (T1 * 3 * S1)                                 # heat x room gained a step, over 2 E/r_h
        ok = ok and near(T1 * 3 * S1, 2 * E1, 1e-6) and near(draw, r, 1e-6)
        rows.append((w, r, E / E1, T / T1, draw))
    rng = np.random.default_rng(5)
    path = 0.0                                                               # any order of parts, if it stays one whole
    cuts = np.sort(np.concatenate([[0, 1], rng.uniform(0, 1, 30)]))
    for a, b in zip(cuts, cuts[1:]):
        path += hole(b ** (1 / 3))[0] - (hole(a ** (1 / 3))[0] if a else 0)
    ok = ok and near(path, E1, 1e-9)
    p = 2 / 3 if not mut else 1.0
    two, room = 2 * 0.5**p, 2 * 0.5 ** (1 / p)
    ok = ok and near(two, 1.26, 1e-3) and near(room, 0.7071, 1e-3)
    ok = ok and all(x**p + (1 - x) ** p > 1 for x in np.linspace(0.01, 0.99, 50))
    n = CL5**3
    return ok, "shared; size; energy; heat; inward draw over 2 E/r: " + "; ".join(
        "%g: %.2f, %.2f, %.2f, %.2f" % r for r in rows) + ".  Any order: %.6f E.  In two halves %.2f E; at E two " \
        "halves hold only %.3f N.  In n parts, one after another, E/n^(2/3) at a time (%.0e E for " \
        "parts as small as l5), kept side by side n^(1/3) E" % (
            path / E1, two, room, n ** (-2 / 3))


def e10(mut=False):
    """in GeV and newton; the draw; the price close to the face"""
    out, ok = [], True
    for l, r in zip(ELL, RH):
        E = 3 * PI * r * r * C**4 / (8 * G4 * l)
        bit = HBAR * C / r * LN2 / (2 * PI) / GEV
        lp2 = HBAR * G4 / C**3
        nats = 2 * PI**2 * r**3 / (4 * lp2 * l)
        out.append((E, nats / LN2, bit, E / (nats / LN2) / GEV, (2 if not mut else 1) * E / r))
        ok = ok and near(nats / LN2, N_BITS, 0.1) and near(E / (nats / LN2) / GEV / bit, 1.5, 1e-9)
    near_face = 2 / 3 * CL5
    ok = ok and 3.4e36 < out[0][4] < 4e36 and 5.5e33 < out[1][4] < 6.5e33 and near(near_face, 1e9, 0.05)
    return ok, "E %.2e; %.2e J, %.2e; %.2e bits; last bit %.2f; %.3f GeV, mean bit %.2f; %.3f GeV; draw 2 E/r %.1e; " \
        "%.1e N.  One l5 from the face the same N bits weigh %.0e E by a clock that stays there" % (
            out[0][0], out[1][0], out[0][1], out[1][1], out[0][2], out[1][2], out[0][3], out[1][3], out[0][4], out[1][4],
            near_face)


CHECKS = [e1, e2, e3, e4, e5, e6, e7, e8, e9, e10]


def main():
    bad = 0
    for i, c in enumerate(CHECKS, 1):
        ok, txt = c()
        bad += not ok
        print("E%-2d %s %s: %s" % (i, "ok  " if ok else "FAIL", c.__doc__.split("\n")[0], txt), flush=True)
    if "--selftest" in sys.argv:
        caught = 0
        for i, c in enumerate(CHECKS, 1):
            hit = not c(True)[0]
            caught += hit
            print("broken copy %-2d %s" % (i, "caught" if hit else "NOT CAUGHT"), flush=True)
        bad += len(CHECKS) - caught
        print("%d of %d broken copies caught" % (caught, len(CHECKS)))
    print("all good" if not bad else "%d FAILED" % bad)
    return bool(bad)


if __name__ == "__main__":
    sys.exit(main())
