#!/usr/bin/env python3
"""check_near_788.py -- the second reader on NEIGHBOURS-788.md and INTACT-788.md.  The page is CHECK-NEAR-788.md.

Own code from the laws; nothing of the read scripts is imported.  Units in a check: a wall's reach a = 1, or the
throat's radius r_h = 1 with a half push = 1.  Pairs: smallest and largest l.
  exact:    C1 (lines and rooms at our place), C2 (a still shape of flat sheets, any lean; edges carry nothing), C3 (one
            constant in all rooms: right angles, and then no neighbour on a grid; 641's cap), C4 (gravity along a wall),
            C5 (the least skin between unlike pushes), C6 (729's law and two unlike sheets), C10 (the rulings' words)
  computed: C5 (the still neck with a skin), C7 (does our plane thin along a wall), C8 (the draw; shakes along
            the walls), C11 (passage over the hill), C12 (time past the hill), C13 (codes),
            C14 (a code of ten times the bits)
  estimate: C7's tail, C9 (sky), C15 (kicks, senders), C16 (debts counted again)
  read:     l, r_h, a = 1.53 and 6 l5; plane 3.8e-21 and 9.9e-20 m thick (FIELD-742, 4); a wall 0.43 to 0.77 a thick on
            each side (GAPS-8D-727, 85; MAGNET-754); the bulk's first horizon some 70 a off (GAPS-8D-727, 2 a);
            0.64, 5.4, a quarter (LACK-769, BULK-635); 1.24 (CHECK-GAP-769); N = 2.5e28 bits
  assumed:  the heavy field has one law in all the bulk and the walls don't act on it (C7); thin round sheets, 676's law
Nothing here says how a share is found, or how anything is read at position n: closed.
Run: python3 check_near_788.py [--selftest | --mutants]      (each under a minute; numpy, scipy)
"""
import itertools
import json
import math
import os
import re
import sys
from fractions import Fraction as F
from pathlib import Path

os.environ.setdefault("OMP_NUM_THREADS", "1")
sys.dont_write_bytecode = True
import numpy as np
import scipy.sparse as sp
from scipy.integrate import quad, solve_ivp
from scipy.optimize import brentq
from scipy.sparse.linalg import spsolve

PI, HB, C, G = math.pi, 1.054571817e-34, 2.99792458e8, 6.67430e-11
ELL, RH = (0.667e-9, 10.607e-6), (8.49e-18, 2.135e-16)
L5 = [(G * HB * v / C ** 3) ** (1 / 3) for v in ELL]
REACH = (1.53 * L5[0], 6 * L5[1])
NLN = 2.5e28 * math.log(2)
E0 = 3 * NLN / (4 * PI)
CLK = [r / C for r in RH]
MUT = None
REC = next((p for p in Path("/home").glob("*/*/research/warp-drive/docket68") if p.is_dir()), Path("."))


def c1():
    """eight lines leave our place; the first further sheet on each makes the next place.  Rooms: count by corners"""
    def count(sheets):
        places = [p for p in itertools.product(*sheets) if any(p)]
        near = lambda p: all(abs(x) <= 1 for x in p)
        line = [p for p in places if sum(map(bool, p)) == 1 and near(p)]
        return len(line), sum(map(near, places)), sum(near(p) and p[0] == 0 for p in places)
    d = (-1, 0, 1)
    full, pair_, bare = count([d] * 4), count([(0, 1), d, d, d]), count([(0,)] * 4)
    if MUT == "C1":
        full = count([(0, 1)] * 4)
    return full == (8, 80, 26) and pair_ == (7, 53, 26) and bare == (0, 0, 0), \
        "one step off %d, sharing a room %d, of them on our own plane %d; ours one of a pair: %s; the four sheets of " \
        "638 alone: %s" % (*full, pair_[:2], bare[:2])


def ricci(om, d, h, n=8):
    """Ricci of eta/Omega^2 at a point from Omega's value, slopes and second slopes, by Christoffel symbols"""
    e = [-1] + [1] * (n - 1)
    L = [-2 * v / om for v in d]
    dL = [[-2 * (h[m][k] / om - d[m] * d[k] / om ** 2) for k in range(n)] for m in range(n)]
    dl = lambda i, j: int(i == j)
    gam = lambda i, j, k, v: F(1, 2) * (dl(i, j) * v[k] + dl(i, k) * v[j] - (e[j] * e[i] * v[i] if j == k else 0))
    g = [[[gam(i, j, k, L) for k in range(n)] for j in range(n)] for i in range(n)]
    out = [[F(0)] * n for _ in range(n)]
    for j in range(n):
        for k in range(j, n):
            s = F(0)
            for i in range(n):
                s += gam(i, j, k, dL[i]) - gam(i, j, i, dL[k])
                for m in range(n):
                    s += g[i][i][m] * g[m][j][k] - g[i][k][m] * g[m][j][i]
            out[j][k] = out[k][j] = s
    return out, e


def c2():
    """R = 6 H/Omega + eta (tr H/Omega - 7 slope^2/Omega^2): so only a sheet where the slope steps carries anything"""
    rng, ok = np.random.default_rng(5), True
    r = lambda: F(int(rng.integers(-9, 10)), int(rng.integers(1, 7)))
    for _ in range(3):
        d = [F(0)] * 4 + [r() for _ in range(4)]
        h = [[F(0)] * 8 for _ in range(8)]
        for i in range(4, 8):
            for j in range(i, 8):
                h[i][j] = h[j][i] = r()
        om = F(int(rng.integers(2, 9)), 3)
        ric, e = ricci(om, d, h)
        tr, sq = sum(h[i][i] for i in range(4, 8)), sum(v * v for v in d)
        ok &= all(ric[i][j] == 6 * h[i][j] / om + (e[i] * (tr / om - (7 if MUT != "C2" else 6) * sq / om ** 2)
                                                  if i == j else 0) for i in range(8) for j in range(8))
    # round an edge where two sheets cross at any lean the pulls add up to nought: slopes b, b+p, b+p+q, b+q
    lean = 0
    for _ in range(200):
        b, p, q = rng.normal(size=(3, 4))
        ring = [b, b + p, b + p + q, b + q]
        lean = max(lean, np.abs(sum(ring[(i + 1) % 4] - ring[i] for i in range(4))).max())
    return ok and lean < 1e-12, "a sheet's push is 6 x the step in slope, the same all along it, and where sheets " \
        "cross nothing is left over, at any lean (worst %.0e): right angles aren't asked for" % lean


def c3():
    """one constant in the four rooms round an edge: p.q = 0.  Then a grid has one sheet a direction.  641's cap"""
    rng, off, grid = np.random.default_rng(7), 0, 0
    for _ in range(300):
        b, p, q = rng.normal(size=(3, 4))
        k = [v @ v for v in (b, b + p, b + p + q, b + q)]
        off = max(off, abs(k[0] - k[1] + k[2] - k[3] - 2 * p @ q))
        s = np.sort(rng.uniform(-1, 1, 3))                                 # three slopes in one direction: two sheets
        grid += int(np.ptp(s ** 2) < 1e-6)
    l, a, c = 1.0, 0.3, 0.3 * (math.sqrt(2) - 1)
    k8 = 1 / l ** 2 + 3 / a ** 2
    root = math.sqrt(k8) * (1 if MUT != "C3" else 0.5)
    rooms = [((s0 / l, s1 / a, s2 / a, s3 / a), 1.0) for s0, s1, s2, s3 in itertools.product((1, -1), repeat=4)]
    rooms.append(((0, root, 0, 0), 1 - c * (root - 1 / a)))
    val = [b[1] * c + w for b, w in rooms]
    meet = sum(abs(v - max(val)) < 1e-12 for v in val)
    one = max(abs(sum(x * x for x in b) / k8 - 1) for b, _ in rooms)
    return off < 1e-12 and grid == 0 and meet == 9 and one < 1e-12 and abs(max(val) ** -2 - 0.5) < 1e-12, \
        "the four constants round an edge differ by 2 p.q: alike only at right angles, and then no grid has a second " \
        "sheet in a direction. 641's leaning cap gives a place of half our gravity with one constant: %d rooms meet, " \
        "strength %.3f" % (meet, max(val) ** -2)


def c4():
    """Newton's law between two like bodies at Omega, all in their own rulers and clocks; a ruler's distance"""
    def strength(om):
        r, m = 3.0, 1.0                                                                     # theirs
        ours = -(m / om) ** 2 / (r * om)                                    # by our clock and the flat drawing's length
        return -ours * om * r / m ** 2                                                      # back to their energy
    om = math.sqrt(2)
    ruler = quad(lambda w: 1 / (1 + w), 0, om - 1)[0]
    if MUT == "C4":
        ruler = om - 1
    page = (1 + 0.35) ** -2
    step = [ruler * v for v in REACH]
    l8 = [w * (2 / 15 * (v / w) ** 3) ** (1 / 6) for v, w in zip(REACH, L5)]
    ok = abs(strength(om) - 0.5) < 1e-12 and abs(ruler - 0.3466) < 1e-3 and abs(math.exp(-2 * ruler) - 0.5) < 1e-9
    return ok, "G/Omega^2 = %.2f at %.3f a by a ruler, %.3f a in the flat drawing; by a ruler it is e^(-2 d/a). The " \
        "page's 1/(1 + 0.35)^2 is %.2f. Clocks %.2f, one amount %.2f. %.1f and %.1f of l8; two walls 0.43 to 0.77 a " \
        "thick on each side, %.2f a apart, are one lump. The plane beside ours is %.0e, %.0e times farther off" % (
            strength(om), ruler, om - 1, page, 1 / om, om, step[0] / l8[0], step[1] / l8[1], ruler,
            *(3.71 * r / x for r, x in zip(RH, step)))


def neck(d, tau, fl, re=1.0):
    """still neck of two sheets, pushes 1+d and 1-d, lines fl (b^2 r^4 kept), a flat skin tau across at radius re.
    Up-pull V is one number; each sheet runs as dy/dr = V/sqrt(p^2 r^4 + fl - V^2).  Gives the gap, or None"""
    p1, p2 = 1 + d, 1 - d
    h = lambda p, v2: math.sqrt(max(p * p * re ** 4 + fl - v2, 0))
    top, s = p2 * p2 * re ** 4 + fl, 1 if tau >= math.sqrt(p1 * p1 - p2 * p2) else -1
    f = lambda v2: h(p1, v2) + s * h(p2, v2) - tau * re * re
    lo = fl if s < 0 else 0.0                                    # leaning in, the weaker sheet must still find a waist
    if f(lo) * f(top) > 0:
        return None
    v2 = brentq(f, lo, top, xtol=1e-14)

    def run(p, r0):
        g = lambda u: 2 * u * math.sqrt(v2 / max(p * p * (r0 + u * u) ** 4 + fl - v2, 1e-300))
        far = quad(lambda r: math.sqrt(v2 / (p * p * r ** 4 + fl - v2)), r0 + 9, np.inf)[0]
        return quad(g, 0, 3, limit=200)[0] + far
    gap = run(p1, re)
    if s > 0:
        return gap + run(p2, re)
    waist = ((v2 - fl) / p2 ** 2) ** 0.25
    return gap + 2 * run(p2, waist) - run(p2, re)


def c5():
    like = neck(1e-9, 7e-5, 1.0)
    rows, ok = [], abs(like / (2.62206 * math.sqrt(2)) - 1) < 1e-3
    # any lines, three ways a weaker push may answer them: no skin of the whole difference or less is enough
    rng, short = np.random.default_rng(55), math.inf
    r = np.exp(np.linspace(-6, 6, 1201))
    for i in range(300):
        p2 = rng.uniform(0.05, 1)
        fl, re = rng.uniform(0, 3), rng.uniform(0.5, 2)
        up = (lambda p, x: np.sqrt(p * p * x ** 4 + fl), lambda p, x: np.sqrt(p * p * x ** 4 + p * fl),
              lambda p, x: p * x * x + fl / (2 * x * x))[i % 3]                      # r^2 x a sheet's pull along itself
        dip = up(p2, r)
        top, low = up(p2, re), dip.min()               # V stays below top, and a waist needs V above low
        v = np.linspace(low, top, 200)[1:-1]
        h1, h2 = (np.sqrt(np.maximum(up(p, re) ** 2 - v * v, 0)) for p in (1.0, p2))
        short = min(short, ((h1 - h2) / re ** 2 / (1 - p2)).min())
    ok &= short > 0.999
    for q in (0.5, 0.31, 0.20):
        d = (1 - q) / (1 + q)
        page, least = (d if MUT != "C5" else 2.2 * d), 2 * d
        ok &= neck(d, page, 1.0) is None and neck(d, 0.99 * least, 1.0) is None
        ok &= neck(d, 1.1 * least, 1.0) is not None
        rows.append((q, page, least, least * 4 * PI / 3 / 43.92, least / 2.48, neck(d, 1.1 * least, 1.0)))
    say = "; ".join("%.2f of ours: the page's skin %.2f, the least %.2f, %.0f in 100 of the bill, %.2f of what a neck "
                    "bore (gap %.1f with a tenth more)" % (r[0], r[1], r[2], 100 * r[3], r[4], r[5]) for r in rows)
    return ok, "no still neck with a skin of half the difference, nor of less than all of it (300 tries with " \
        "three laws for the lines: %.4f of it at the least). " % short + say + \
        ". At the most %.0e, %.0e E" % (rows[2][3] * 5.7e-8, rows[2][3] * 8.8e-11)


def c6():
    """729's law at a cell wall: 4 tau (mean A') + 2 e (mean Q V0) = 0, step of A' = -(k/3) tau, 6 A'^2 = -k Q^2 V0"""
    k, c = F(1), F(1)
    v0, worst = -6 * c * c / k, F(0)
    for left, mid, right in ((F(-1), F(0), F(1)), (F(-1), F(0), F(1, 3)), (F(-1), F(-2, 5), F(1))):
        for x, y in ((left, mid), (mid, right)):
            tau = 3 * c * (y - x) / k * (1 if MUT != "C6" else F(9, 10))
            e = -(y - x)
            worst = max(worst, abs(4 * tau * (-c * (x + y) / 2) + 2 * e * v0 * (x + y) / 2))
    return worst == 0, "by 729's own law two sheets with unlike steps, say 1 and 1/3, stand still facing each other " \
        "at any gap (off by %s). What can't are two whole planes with like sides (LAW-729, L9)" % worst


def plane(toa, qmax, nq=80, nz=100):
    """our plane as a field of one law beside one wall (a 6D stand-in): its depth z against Omega = 1 + w/a = e^q"""
    q, Z = np.linspace(0, qmax, nq), 30 * (max(toa, 1) + math.exp(qmax))
    dq, c0 = q[1] - q[0], 0.15 * toa
    z = c0 * np.sinh(math.asinh(Z / c0) * np.linspace(0, 1, nz))
    hz, Q = np.diff(z), np.exp(q)
    r, c, v = [], [], []
    for i in range(nq):
        for j in range(1, nz - 1):
            k, hm, hp, f = i * nz + j, hz[j - 1], hz[j], 1 / (Q[i] * dq) ** 2
            up, dn = f * math.exp(-2.5 * dq) * (2 if i == 0 else 1), f * math.exp(2.5 * dq)
            up, dn = (up, 0) if i == 0 else ((0, 2 * dn) if i == nq - 1 else (up, dn))
            for kk, x in ((k - 1, 2 / (hm * (hm + hp))), (k + 1, 2 / (hp * (hm + hp))), (k, -2 / (hm * hp) - up - dn),
                          (k + nz, up), (k - nz, dn)):
                if x:
                    r.append(k)
                    c.append(kk)
                    v.append(x)
    A = sp.csr_matrix((v, (r, c)), shape=(nq * nz,) * 2)
    J = np.tile(np.arange(nz), nq)
    fix, m = (J == 0) | (J == nz - 1), 2 / toa ** 2 / np.repeat(Q ** 2, nz)
    width = toa * (Q if toa < 1 else np.maximum(1.2, 0.8 * Q / toa))
    U = np.tanh(z[None, :] / width[:, None]).ravel()
    U[J == 0], U[J == nz - 1] = 0, 1
    for _ in range(60):
        R = A @ U - m * (U ** 3 - U)
        R[fix] = 0
        dU = spsolve((A - sp.diags(np.where(fix, 0, m * (3 * U ** 2 - 1))) + sp.diags(fix * 1.0)).tocsc(), -R)
        U = U + min(1, 0.5 / max(np.abs(dU).max(), 1e-12)) * dU
        if np.abs(dU).max() < 1e-8:
            break
    return Q, np.trapezoid(1 - U.reshape(nq, nz) ** 2, z, axis=1)


def c7():
    share = lambda p, top: 4 * quad(lambda s: s * s * (1 + s) ** -p, 0, top, limit=400)[0]
    fixed = share(4, np.inf)
    kept = 4 * (70 + 2 * math.exp(-70) - 1.5)                             # one thickness by ruler, out to 70 a
    Q, x = plane(100.0, math.log(100) + 4)
    Qt, y = plane(0.05, 2.5)
    if MUT == "C7":
        x = x[0] * Q
    stays = float(x[Q < 20].max() / x[0])
    late = np.polyfit(np.log(Q[Q > 1000]), np.log(x[Q > 1000]), 1)[0]
    thin = np.polyfit(np.log(Qt[Qt > 2]), np.log(y[Qt > 2]), 1)[0]
    kap = float(x[-1] / Q[-1]) / (x[0] / 100.0)                         # late width over Omega a, in the first width/t
    toa = [3.8e-21 / REACH[1], 9.9e-20 / REACH[0]]
    tail = [4 * kap / t * (70 - math.log(t)) / fixed for t in toa]
    ok = abs(fixed - 4 / 3) < 1e-6 and stays < 1.05 and 0.85 < late < 1.1 and 0.85 < thin < 1.15 and tail[0] < 0.04
    return ok, "a plane that thins out by a ruler: light's share %.4f a^3; one thickness by a ruler: %.0f a^3 out to " \
        "the bulk's horizon, %.0f times as much. A field plane 0.05 a thick keeps its thickness (depth goes as " \
        "Omega^%.2f); one 100 a thick keeps its depth to %.3f as far as Omega 20, and thickens only past t/a " \
        "(Omega^%.2f). Ours is %.0e to %.0e a thick: 4/3 a^3 is right to %.0e to %.0e" % (
            fixed, kept, kept / fixed, thin, stays, late, *toa, *tail[::-1])


def c8():
    """the draw in 5 + k flat directions by Gauss's law; shakes of a bare neck that also run along further directions"""
    ball = lambda n: 2 * PI ** (n / 2) / math.gamma(n / 2)                # a unit sphere in n directions of space
    f = lambda D: 8 * PI * (D - 3) / (D - 2) / ball(D - 1)
    c = [f(5 + k) / f(5) for k in (1, 2, 3)]

    def end(lam):
        """an even shake of the bare neck, r'^2 = 1 - r^-4: it turns over once if lam is above the lowest rate^2"""
        rhs = lambda s, y: [y[1], 2 / y[0] ** 5, y[3], -2 * y[1] / y[0] * y[3] - (6 / y[0] ** 6 + lam) * y[2]]
        return solve_ivp(rhs, (0, 12), [1, 0, 1, 0], rtol=1e-9, atol=1e-11).y[2, -1]
    low = brentq(end, -2.5, -0.6)
    wave = 2 * PI / math.sqrt(-low)
    grows = low + (2 * PI / (8 if MUT != "C8" else 4)) ** 2
    ok = max(abs(x - y) for x, y in zip(c, (0.84, 0.76, 0.75))) < 0.006 and abs(1 / math.sqrt(-low) - 0.876) < 0.01
    return ok and grows < 0, "x %.2f L/D, x %.2f (L/D)^2, x %.2f (L/D)^3. A shake with q along a wall has rate^2 = " \
        "%.2f + q^2: in a wide bulk every wave longer than %.1f throats grows on a bare neck. None does if none " \
        "grows at q = 0" % (*c, low, wave)


def c9():
    n = (2, 8, 24, 80)
    fill = [min(0.25, 5.4 / v) for v in n]
    warm = [(0.64 ** 4 / v) ** 0.25 if MUT != "C9" else 0.64 / v for v in n]
    row = [ELL[1] / (3.71 * r) for r in RH]
    ok = max(abs(x - y) for x, y in zip(fill + warm, (0.25, 0.25, 0.23, 0.07, 0.54, 0.38, 0.29, 0.21))) < 0.0051
    return ok and 2e11 < row[0] < 5e11, "as full as %s of ours, as warm as %s; %.0e, %.0e planes in 10.6 um" % (
        ", ".join("%.3f" % v for v in fill), ", ".join("%.2f" % v for v in warm), *row)


def c10():
    text = (REC / "M-RULINGS-2026-10-03.md").read_text(encoding="utf-8")
    part = {m[1]: re.sub(r"\s+", " ", m[0]) for m in re.finditer(r"(?ms)^(\d+)\. .*?(?=^\d+\. |\Z)", text)}
    said = {"126": "will always entangle separate plane position using the shortest distance needed",
            "127": "position 2's plane occupies the same place", "275": "Coincident everywhere",
            "686": "yes entanglement. Think of my method equation for entangling any two cells",
            "693": "The other end of our corridor is whatever we chose to entangle to",
            "689": "the entanglement is itself the map",
            "459": "I should never have to rule on anything more than once",
            "788": "considering mass cannot enter or pass through the corridor"}
    if MUT == "C10":
        said["693"] = "The other end of our corridor is the nearest one"
    bad = [k for k, v in said.items() if v not in part.get(k, "")]
    return not bad, "%d rulings looked up, not found: %s" % (len(said), bad or "none")


def over(w, b=1.25):
    """share over for a wave without lobes, from the waist out: what comes back obeys
    dR/ds = (U/2iw)(e^-iws + R e^iws)^2, starting at 1 for the wave alike on both sheets, at -1 for the other"""
    def rhs(s, y):
        t, R = y[0].real, y[1]
        r = 1 + t * t
        dt = math.sqrt((r + 1) * (r * r + 1) / (r ** 4 + b * b)) / 2
        U = 2 * r * r * (1 + b * b) / (r ** 4 + b * b) ** 2
        return [dt, U / (2j * w) * (np.exp(-1j * w * s) + R * np.exp(1j * w * s)) ** 2]
    y, z = (solve_ivp(rhs, (0, 40), [0j, v + 0j], rtol=1e-7, atol=1e-9).y[1, -1] for v in (1, -1))
    return abs(y - z) ** 2 / 4


def c11():
    r = [over(1.03, b) for b in (1.0, 1.25, 1.4)]
    blue = over(1.545, 1.25)
    if MUT == "C11":
        r = r[::-1]
    ok = max(abs(x - y) for x, y in zip(r, (0.74, 0.83, 0.88))) < 0.006 and blue > 0.99
    return ok, "%.1f, %.1f, %.1f in 100 over at b = 1, 1.25, 1.4; %.1f half as blue again; after 3 goes %.2f in 100 " \
        "left, none of 4e27 after %d" % (*(100 * v for v in r), 100 * blue, 100 * (1 - r[1]) ** 3,
                                   math.ceil(math.log(E0 / 1.03 * 1e9) / -math.log(1 - r[1])))


def c12():
    """all N bits past the hill with just E: for each colour the best number of grains, found on a grid"""
    w = np.r_[np.linspace(0.02, 2.4, 120), np.linspace(2.5, 30, 160)]
    t = np.array([min(over(v), 1.0) if v < 2.4 else 1.0 for v in w])
    n = np.exp(np.linspace(-32, 6, 1500))
    g = lambda x: (x + 1) * np.log1p(x) - x * np.log(np.maximum(x, 1e-300))
    out = []
    for kind in ("settled", "unsettled", "home sent again"):
        # the last: a father's rate; the sharing it uses up is made again by what comes home: g(n) < g(xn) + g(n-xn)
        S = np.array([{"s": g(x * n), "u": g(x * n) - g((1 - x) * n),
                       "h": (g(n) + g(x * n) - g((1 - x) * n)) / 2}[kind[0]] for x in t])
        pay = t if kind[0] == "h" else 1.0                                               # E sent, or E that gets over

        def book(beta):
            k = np.argmax(S - beta * w[:, None] * n, axis=1)
            s = S[np.arange(len(w)), k]
            m = np.where(s > 0, n[k], 0)
            return np.trapezoid(w * m * pay, w) / (2 * PI), np.trapezoid(np.maximum(s, 0), w) / (2 * PI)
        b = brentq(lambda x: (lambda r: r[0] / r[1] - E0 / NLN)(book(x)), 1.5, 6.5, xtol=1e-4)
        out.append(NLN / book(b)[1])
    free = 3 * NLN ** 2 / (PI * E0)
    if MUT == "C12":
        out[1] = free
    v = [x for q in out for x in (q * CLK[0] / 3600, q * CLK[1] / 86400)]
    ok = max(abs(x / y - 1) for x, y in zip(v[2:], (35, 36, 12, 12))) < 0.06 and out[0] > free
    return ok, "no hill %.0f min, %.1f h; past it, one go: settled %.0f h, %.0f d; unsettled %.0f h, %.0f d; what " \
        "comes home sent again %.0f h, %.0f d" % (free * CLK[0] / 60, free * CLK[1] / 3600, *v)


def c13():
    H = lambda p: -p * math.log2(p) - (1 - p) * math.log2(1 - p)
    lost = [(1 / (1 - p), 1 / (1 - 2 * p)) for p in (1e-4, 8e-3, 0.17)]
    spoilt = [(1 / (1 - H(p / 2)), 1 / (1 - H(0.75 * p) - 0.75 * p * math.log2(3))) for p in (1e-4, 8e-3, 0.17)]
    end = brentq(lambda p: 1 - H(0.75 * p) - 0.75 * p * math.log2(3), 0.1, 0.4)
    if MUT == "C13":
        end = 0.5
    want = [1.0001, 1.0002, 1.008, 1.016, 1.20, 1.52, 1.0008, 1.0013, 1.04, 1.07, 1.7, 4.0]
    got = [v for r in lost + spoilt for v in r]
    ok = max(abs(x / y - 1) for x, y in zip(got, want)) < 0.02 and 0.25 < end < 0.26
    return ok, "the table's twelve numbers: %s; spoilt unseen it ends from %.2f on, not at half" % (
        ", ".join("%.4g" % v for v in got), end)


def rank2(m):
    m, r = [int("".join(map(str, row)), 2) if len(row) else 0 for row in m.tolist()], 0
    while m:
        p = m.pop()
        if p:
            r += 1
            low = p & -p
            m = [x ^ p if x & low else x for x in m]
    return r


def c14():
    """a random code, 6 units in 60 pieces: bits of the README's sharing that are over, by how many pieces are over"""
    rng, k, n = np.random.default_rng(14), 6, 60 if MUT != "C14" else 12
    out = {}
    for f in (0.40, 0.42, 0.50, 0.58, 0.60):
        got = []
        for _ in range(6):
            a = np.triu(rng.integers(0, 2, (n + k, n + k)), 1)
            a = a + a.T
            ent = lambda X: rank2(a[np.ix_(X, [i for i in range(n + k) if i not in set(X)])])
            R, S = list(range(n, n + k)), [int(i) for i in rng.permutation(n)[:round(f * n)]]
            got.append(ent(R) + ent(S) - ent(R + S))
        out[f] = sum(got) / len(got)
    ok = out[0.40] < 0.5 and out[0.60] > 2 * k - 0.5 and abs(out[0.50] - k) < 1.5
    return ok, "of %d: %s" % (2 * k, "; ".join("%.0f in 100 over, %.1f" % (100 * f, v) for f, v in out.items()))


def c15():
    x = quad(lambda u: 2 * u / math.sqrt((1 + u * u) ** 4 - 1), 0, 40)[0]
    mass = [8 * PI / 3 * x * (1 + 3 * 1.5625) * E0 * r / l / PI ** 2 for r, l in zip(RH, ELL)]
    sa3 = [E0 * r / l / PI ** 2 for r, l in zip(RH, ELL)]
    kick = [E0 / 1.03 * 1.03 ** 2 / (2 * m) / 0.01 / s for m, s in zip(mass, sa3)]
    asked = 3e-4 if MUT != "C15" else 3e-6                   # the least hold missing at 4.6 a (CHECK-LINKS-781, 1a)
    ok = 1e-10 < kick[0] < 2e-10 and 3e-5 < kick[1] < 1e-4 and asked > kick[1]
    return ok, "kicks ask for a hold of %.0e, %.0e s a (the page: 2e-10, 1e-4); what must centre the tube on its " \
        "pull in any case is %.0e at the least, %.0f times as much. A sender needs a quarter: %.0f, %.0f E" % (
            *kick, asked, asked / kick[1], 39 / 2, 2300 / 2)


def c16():
    d = json.loads((REC / "throat-laws-2026-12-27" / "LOGIC.json").read_text(encoding="utf-8"))["shapes"]
    names = ("neck, 676's lines", "one-face bridge", "bubble, lines")
    bars, own = {"D72", "D79", "D92"} if MUT != "C16" else {"D72"}, {"D61"}
    cnt = lambda s, drop: min(len(set(b["fails"] + b["finds"] + b["not_worked"]) - drop) for b in d[s]["bills"])
    rows = [[cnt(s, x) for s in names] for x in (set(), bars, bars | own, bars - {"D92"})]
    return rows[:3] == [[14, 11, 13], [11, 10, 11], [10, 10, 10]], "debts %s; without three bars %s; with 785 (1) " \
        "%s; if 788 (4) keeps the bar for matter %s" % tuple(rows)


CHECKS = {"C%d" % i: f for i, f in enumerate(
    (c1, c2, c3, c4, c5, c6, c7, c8, c9, c10, c11, c12, c13, c14, c15, c16), 1)}


def main():
    global MUT
    bad = 0
    mut = "--mutants" in sys.argv
    for k, f in CHECKS.items():
        MUT = k if mut else None
        try:
            ok, say = f()
        except (ValueError, TypeError, ZeroDivisionError) as err:
            ok, say = False, repr(err)
        bad += ok if mut else not ok
        print("%-4s %s" % (k, "MISSED" if ok else "caught") if mut else
              "%-4s %s %s" % (k, "ok  " if ok else "FAIL", say), flush=True)
    print("%d of %d %s" % (len(CHECKS) - bad, len(CHECKS), "mutants caught" if mut else "checks hold"))
    return bad


if __name__ == "__main__":
    sys.exit(1 if main() else 0)
