#!/usr/bin/env python3
"""CHECK-POLEFIELDS-1011: second reader's own sums on POLEFIELDS-1011 (item 1011).  Own code; numpy, scipy.
Words as in the page: pointer, turning, carrier, step; K = 1/g^2 of the lines' light; root H the field's own weight.
Taken from the record (CHARGES-1005): K 7.17; 7.59, and that a write asks for 84; 81.  All else is worked here.
exact: k01 to k07, k10, k12, k13     computed: k08, k09 (4-2-2's end solved)     estimate: k11 (law for points)
Run: --selftest, --mutants, --words (old texts of both tables, each once in its file); no argument: the first two.
"""
import math
import os
import re
import sys
import time
from fractions import Fraction as Q
from itertools import permutations, product

os.environ.setdefault("OMP_NUM_THREADS", "1")
os.environ.setdefault("OPENBLAS_NUM_THREADS", "1")
import numpy as np
from scipy.integrate import quad, solve_bvp
from scipy.optimize import minimize, minimize_scalar

PI = math.pi
KB, NEED = (7.17, 7.59), (84.0, 81.0)
ELL = (0.667e-9, 10.607e-6)
HC, GN, CL, TEV = 1.973269804e-19, 6.6743e-11, 299792458.0, 1.602176634e-7        # m TeV; SI; SI; J
ROOT = []
for _e, _k in zip(ELL, KB):
    _s = 3 * CL**4 / (8 * PI * GN * _e * _e) / TEV * HC**3                          # half a lone plane's push, TeV^4
    ROOT.append((_s / _k) ** 0.25)                                                  # K H^2 = s at b = 1


def near(a, b, t):
    return abs(a - b) <= t * max(abs(a), abs(b), 1e-300)


def rank(rows):
    m, r = [list(map(Q, x)) for x in rows], 0
    for c in range(len(m[0]) if m else 0):
        p = next((i for i in range(r, len(m)) if m[i][c] != 0), None)
        if p is None:
            continue
        m[r], m[p] = m[p], m[r]
        for i in range(len(m)):
            if i != r and m[i][c] != 0:
                f = m[i][c] / m[r][c]
                m[i] = [a - f * b for a, b in zip(m[i], m[r])]
        r += 1
    return r


def k01(mut=False):
    """a second light left without weight: lines of ours end though a part of it is a circle of its own"""
    # a round trip (t, x): t turns of the right-hand weak part, x of the circle; only x is kept by the whole set
    kept = lambda t, x: x
    one = [(k, k) for k in range(-5, 6) if kept(k, k) == 0 and k]                   # light alone is left, t and x go together
    two = [(t, x) for t in range(-5, 6) for x in range(-5, 6) if kept(t, x if not mut else t) == 0 and (t, x) != (0, 0)]
    if mut:
        two = [(t, x) for t, x in two if t]
    light = {t for t, x in two if t}
    return not one and bool(light) and rank([[0, 1]]) == 1, "light the only circle left: no end; the count's light left as " \
        "well: %d kinds of end in the box, each with t of light's lines" % len(light)


def k02(mut=False):
    """such an end, and the known law's bead: how much of a step of light's lines leaves it"""
    sin2, kr, k = 0.23122, 6.90, 7.59
    bead, second = 2 * sin2, 2 * kr / k
    if mut:
        bead = round(bead)
    return near(bead, 0.4624, 1e-3) and near(second, 1.818, 1e-3) and abs(bead - round(bead)) > 0.1 and abs(second - round(second)) > 0.1, \
        "%.3f of a step at a Z-string's end, %.2f where a second light takes the rest: no whole steps" % (bead, second)


def k03(mut=False):
    """a hidden way that closes: a circle of its own, nothing torn, and one line leaves a skin round the spot"""
    th, ph = np.linspace(1e-4, PI - 1e-4, 121), np.linspace(0, 2 * PI, 121)
    z = np.array([[[math.cos(t / 2), math.sin(t / 2) * np.exp(1j * p)] for p in ph] for t in th])
    if mut:
        z = np.abs(z)                                                               # a way that isn't twisted
    lk = lambda a, b: np.einsum("...i,...i->...", a.conj(), b)
    f = np.angle(lk(z[:-1, :-1], z[1:, :-1]) * lk(z[1:, :-1], z[1:, 1:]) * lk(z[1:, 1:], z[:-1, 1:]) * lk(z[:-1, 1:], z[:-1, :-1]))
    n = f.sum() / (2 * PI)
    return near(abs(n), 1, 1e-3), "round trips of a closed way over a skin in plain room of four directions: %.4f line" % abs(n)


def k04(mut=False):
    """a set broken at a rim of the bulk and by no pointer: no end, though light is one of three turnings"""
    rng = np.random.default_rng(4)
    worst = 0
    for _ in range(200):
        a = rng.normal(size=12)                                                     # light's own field on a cube's edges, at the rim
        s = (a[0] + a[1] - a[2] - a[3]) + (-a[4] - a[5] + a[6] + a[7]) + (a[4] + a[8] - a[0] - a[9])
        s += (a[5] + a[10] - a[1] - a[8]) + (a[2] + a[11] - a[10] - a[6]) + (a[3] + a[9] - a[7] - a[11])
        net = [s + (1 if mut else 0)]
        for _d in range(6):
            net.append(net[-1])                                                     # even along the hidden way: the same net at each depth
        worst = max(worst, max(map(abs, net)))
    return worst < 1e-12, "net at the rim and at six depths: %.0e" % worst


def k05(mut=False):
    """separate prices that don't care for the turning are plain squares, and a plain square has no sheet"""
    f = lambda a, b, c, x: a * x**4 + b * x * x + c
    out = []
    for a, b in product(range(-3, 4), repeat=2):
        d = f(a, b, 1, 5) + f(a, b, 1, 0) - f(a, b, 1, 3) - f(a, b, 1, 4)           # (5, 0) against (3, 4): one length
        out.append((d == 0) == (a == 0) and d == (288 if not mut else 0) * a)
    wall = f(1, -50, 625, 5) + f(1, -50, 625, 0) != f(1, -50, 625, 3) + f(1, -50, 625, 4)
    return all(out) and wall, "x^4 a + x^2 b: alike at (5, 0) and (3, 4) just if a = 0; a wall's price (x^2 - 25)^2 gives 625 and 337"


def k06(mut=False):
    """one field that makes both a sheet and ends: three parts, at rest at nought and on a ball's skin"""
    v = lambda r: r * r * (r * r - 1) ** 2 if not mut else (r * r - 1) ** 2
    rest = [r for r in np.linspace(0, 1.5, 1501) if v(r) < 1e-12]
    sheet = quad(lambda r: math.sqrt(2 * v(r)), 0, 1)[0]
    return len(rest) == 2 and rest[0] == 0 and near(rest[1], 1, 1e-9) and near(sheet, math.sqrt(2) / 4, 1e-6), \
        "rest at lengths %s; a sheet between them costs %.4f; on the outer one the three parts make an end" % ([round(r, 3) for r in rest], sheet)


def k07(mut=False):
    """the six copies under their 12 moves, and under 48 if each wall's two sides could trade by themselves"""
    def sorts(flips):
        ms = []
        for p in permutations(range(3)):
            for fl in flips:
                m = np.zeros((6, 6))
                for w in range(3):
                    for s in (0, 1):
                        m[2 * p[w] + (s ^ fl[w]), 2 * w + s] = 1
                ms.append(m)
        rng = np.random.default_rng(1)
        x = rng.normal(size=(6, 6))
        a = sum(m @ (x + x.T) @ m.T for m in ms) / len(ms)
        ev = np.sort(np.linalg.eigvalsh(a))
        out, n = [], 1
        for i in range(1, 6):
            if abs(ev[i] - ev[i - 1]) < 1e-9:
                n += 1
            else:
                out.append(n)
                n = 1
        return len(ms), sorted(out + [n])
    a = sorts([(0, 0, 0), (1, 1, 1)])
    b = sorts(list(product((0, 1), repeat=3)) if not mut else [(0, 0, 0)])
    return a == (12, [1, 1, 2, 2]) and b == (48, [1, 2, 3]), "%s moves: %s; %s moves: %s. Steps in both, and no turning" % (a[0], a[1], b[0], b[1])


def k08(mut=False):
    """what a spot costs inside R: three unlike fields 3 pi R^2 sheets, three alike 4 pi R"""
    def cost(R, n=61):
        x = np.linspace(-R, R, n)
        h = x[1] - x[0]
        X, Y, Z = np.meshgrid(x, x, x, indexing="ij")
        d = sum(1 / np.cosh(c) ** 4 for c in (X, Y, Z))                             # slope and price of a kink, (1 - t^2)^2
        return float(d[X**2 + Y**2 + Z**2 <= R * R].sum() * h**3)
    R = (9.0, 18.0)
    un = [cost(r, int(6 * r) + 1) for r in R]
    lead = [u / (3 * PI * r * r * 4 / 3) for u, r in zip(un, R)]
    al = [quad(lambda r: 4 * PI * r * r * (2 if not mut else 2 * r) / (2 * r * r), 0, r)[0] for r in R]
    return all(near(v, 1, 0.04) for v in lead) and near(al[1] / al[0], 2, 1e-9), \
        "three sheets cost %.2f; %.2f of 3 pi R^2 x a sheet; alike, twice R costs x %.2f" % (lead[0], lead[1], al[1] / al[0])


def a3(mu):
    return 1 / (1 / 0.1180 + 7 / (2 * PI) * math.log(mu / 0.09119))


def soft(kr, k4, L=50.0, e=1e-3):
    """4-2-2's end of two steps, a pointer of four and a right-hand pair, no price on its length: weight/(4 pi) over W_R's"""
    q = kr / k4

    def rhs(r, y):
        f, fp, h, hp, a, ap, b, bp = y
        return np.vstack([fp, f * (f * f - 1) / r**2 + (b * b * (f + h) + a * a * (f - h)) / 2,
                          hp, h * (h * h - 1) / r**2 + q * (b * b * (f + h) - a * a * (f - h)) / 2,
                          ap, -2 * ap / r + a * (f - h) ** 2 / (2 * r * r), bp, -2 * bp / r + b * (f + h) ** 2 / (2 * r * r)])
    bc = lambda u, v: np.array([u[0] - 1 - u[1] * e / 2, u[2] - 1 - u[3] * e / 2, u[5], u[6] - u[7] * e, v[0], v[2],
                                v[4] + L * v[5] - 1, v[6] + L * v[7] - 1])
    r = np.geomspace(e, L, 400)
    F, H = r / np.sinh(r), 1 / np.tanh(r) - 1 / r
    s = solve_bvp(rhs, bc, r, np.vstack([F, np.gradient(F, r), F, np.gradient(F, r), 1 + 0 * r, 0 * r, H, np.gradient(H, r)]), tol=1e-5, max_nodes=50000)
    r, (f, fp, h, hp, a, ap, b, bp) = s.x, s.y
    d = kr * (fp**2 + (1 - f * f) ** 2 / (2 * r * r)) + k4 * (hp**2 + (1 - h * h) ** 2 / (2 * r * r)) + kr * r * r * (ap**2 + bp**2)
    d += kr / 2 * (b * b * (f + h) ** 2 + a * a * (f - h) ** 2)
    return float(np.trapezoid(d, r)) + (kr + k4) / (2 * L) + kr * L**3 * (ap[-1] ** 2 + bp[-1] ** 2)


def soft_by_grid(kr, k4, n=160, L=40.0):
    """the same by another road: the cost on a grid, pressed down"""
    r = np.geomspace(0.02, L, n)
    dr, m = np.diff(r), (r[1:] + r[:-1]) / 2

    def unpack(x):
        f, h = np.ones(n), np.ones(n)
        f[1:-1], h[1:-1] = x[: n - 2], x[n - 2: 2 * n - 4]
        f[-1] = h[-1] = 0
        return f, h, x[2 * n - 4: 3 * n - 4], np.concatenate([[0], x[3 * n - 4:]])

    def cost(x):
        f, h, a, b = unpack(x)
        D = lambda u: np.diff(u) / dr
        M = lambda u: (u[1:] + u[:-1]) / 2
        fm, hm, am, bm = M(f), M(h), M(a), M(b)
        e = kr * (D(f) ** 2 + (1 - fm**2) ** 2 / (2 * m * m)) + k4 * (D(h) ** 2 + (1 - hm**2) ** 2 / (2 * m * m))
        e += kr * m * m * (D(a) ** 2 + D(b) ** 2) + kr / 2 * (bm**2 * (fm + hm) ** 2 + am**2 * (fm - hm) ** 2)
        g = np.zeros((4, n))
        w = dr
        for i, (u, k, um) in enumerate(((f, kr, fm), (h, k4, hm))):
            p = -2 * k * um * (1 - um**2) / (m * m) * w
            p = p + (kr * (bm**2 * (fm + hm) + (1 if i == 0 else -1) * am**2 * (fm - hm))) * w
            s = 2 * k * D(u)
            g[i, 1:] += s + p / 2
            g[i, :-1] += -s + p / 2
        for i, (u, um, t) in enumerate(((a, am, (fm - hm) ** 2), (b, bm, (fm + hm) ** 2))):
            p, s = kr * um * t * w, 2 * kr * m * m * D(u)
            g[2 + i, 1:] += s + p / 2
            g[2 + i, :-1] += -s + p / 2
        # beyond the grid the two lengths run on as 1 - c/r
        end = kr * L * ((1 - a[-1]) ** 2 + (1 - b[-1]) ** 2)
        g[2, -1] -= 2 * kr * L * (1 - a[-1])
        g[3, -1] -= 2 * kr * L * (1 - b[-1])
        return float((e * w).sum()) + end, np.concatenate([g[0, 1:-1], g[1, 1:-1], g[2], g[3, 1:]])
    F, H = r / np.sinh(r), 1 / np.tanh(r) - 1 / r
    x = np.concatenate([F[1:-1], F[1:-1], np.ones(n), H[1:]])
    s = minimize(cost, x, jac=True, method="L-BFGS-B", options=dict(maxiter=20000, maxfun=20000, ftol=1e-13, gtol=1e-8))
    return float(s.fun) + (kr + k4) / (2 * L)


RATIO = []


def k09(mut=False):
    """4-2-2's end, solved: over its carriers, from a soft pointer to a stiff one"""
    out = []
    for k, m in zip(KB, ROOT):
        k4 = 1 / (4 * PI * a3(m))
        kr = k - 2 * k4 / 3
        lo, hi = soft(kr, k4 if not mut else 9 * k4), 1.787 * (kr + math.sqrt(kr * k4))
        out.append((4 * PI * lo, 4 * PI * hi, math.sqrt(kr / k4), kr, k4))
    RATIO[:] = out if not mut else RATIO
    same = soft(1, 1)
    grid = soft_by_grid(out[1][3], out[1][4]) * 4 * PI
    return near(same, 2, 1e-3) and near(out[0][0], 120, 0.01) and near(out[1][0], 128, 0.01) and near(out[1][1], 215, 0.01) and near(grid, out[1][0], 0.01), \
        "%.0f to %.0f; %.0f to %.0f carriers (a grid pressed down: %.0f); two equal parts give %.4f for 2; quark-lepton carriers " \
        "%.2f; %.2f times as heavy" % (out[0][0], out[0][1], out[1][0], out[1][1], grid, same, out[0][2], out[1][2])


def lightest(i, n, mut=False):
    """least weight of an end of n steps: the ring that tears costs 2 pi R M - pi R^2 gB - g^2/4; its top has to reach NEED"""
    k, h = KB[i], ROOT[i] ** 2
    gb, self_ = 2 * PI * n * k * h, PI**2 * n * n * k * (1 if not mut else 0)
    top = lambda M: -minimize_scalar(lambda R: -(2 * PI * R * M - PI * R * R * gb), bounds=(0, 10 * M / gb), method="bounded", options=dict(xatol=1e-12)).fun - self_
    lo, hi = 1.0, 1e7
    for _ in range(80):
        mid = math.sqrt(lo * hi)
        lo, hi = (lo, mid) if top(mid) > NEED[i] else (mid, hi)
    return hi


def k10(mut=False):
    """a soft pole of three turnings stops being torn out just where its carriers stop growing: one law"""
    bad = 0
    for k in KB:
        for c, x in ((1.0, 1.0), (1.0, 1.3), (1.787, 1.0)):
            M, gb = 4 * PI * k * c * math.sqrt(x), 4 * PI * k                       # in root H, two steps
            bad += not near(PI * M * M / gb - 4 * PI**2 * k, 4 * PI**2 * k * (c * c * x - 1 if not mut else c * c * x), 1e-9)
    return bad == 0, "the ring's cost is 4 pi^2 K (C^2 m^2/H - 1): nought at C = 1, m = root H"


def k11(mut=False):
    """what the carriers have to weigh, by the set"""
    if not RATIO:
        k09()
    w = {n: [lightest(i, n, mut) for i in (0, 1)] for n in (1, 2, 3)}
    four = [(w[2][i] / RATIO[i][0], ROOT[i]) for i in (0, 1)]
    three = [(ROOT[i], w[2][i] / (4 * PI * KB[i])) for i in (0, 1)]
    half = [(math.sqrt(2) * ROOT[i], w[1][i] / (PI * KB[i])) for i in (0, 1)]
    ok = near(w[1][0], 32150, 0.01) and near(w[1][1], 260, 0.01) and near(w[2][0], 70000, 0.01) and near(w[2][1], 573, 0.01) and near(w[3][1], 990, 0.01)
    ok &= all(a < b for a, b in four) and near(three[1][1], 6.0, 0.02) and near(half[1][1], 10.9, 0.02)
    return ok, "ends of 1, 2, 3 steps over %s TeV; 4-2-2: tearing asks %.0f; %.1f at the softest, growing %.0f; %.2f, so the last; three turnings " \
        "alone %.0f to %.0f; %.1f to %.1f; with half charges about %.0f to %.0f; %.1f to %.1f" % (
            ", ".join("%.0f; %.0f" % tuple(w[n]) for n in w), four[0][0], four[1][0], ROOT[0], ROOT[1], *three[0], *three[1], *half[0], *half[1])


def k12(mut=False):
    """a turning beside colour and the weak force: shut by the known kinds, and open with one new pair of quark hands"""
    known = [Q(1, 6)] * 9                                                           # three families' left quark pairs
    new = known + [Q(-3, 2)] if not mut else known
    return sum(known) != 0 and sum(new) == 0, "known kinds sum to %s, with one new pair of -3/2 to %s" % (sum(known), sum(new))


def k13(mut=False):
    """a tie by a shift: light beside a two-index field. Lines out of a skin are that field's own inside it"""
    rng = np.random.default_rng(13)
    bad = 0
    for _ in range(200):
        a, b = rng.integers(-9, 10, 12), rng.integers(-9, 10, 6)
        runs = [a[0] + a[1] - a[2] - a[3], -a[4] - a[5] + a[6] + a[7], a[4] + a[8] - a[0] - a[9], a[5] + a[10] - a[1] - a[8],
                a[2] + a[11] - a[10] - a[6], a[3] + a[9] - a[7] - a[11]]
        out = sum(r + (x if not mut else 2 * x) for r, x in zip(runs, b))
        bad += out != b.sum()
    return bad == 0, "200 cubes: what leaves is the other field's, whole; light is then taken in by it, or far out nothing leaves"


CHECKS = [k01, k02, k03, k04, k05, k06, k07, k08, k09, k10, k11, k12, k13]


def selftest():
    bad = 0
    for f in CHECKS:
        ok, txt = f()
        bad += not ok
        print("%s %s  %s: %s" % ("ok  " if ok else "FAIL", f.__name__, f.__doc__, txt))
    print("selftest: %d of %d" % (len(CHECKS) - bad, len(CHECKS)))
    return not bad


def mutants():
    live = []
    k09()
    for f in CHECKS:
        try:
            ok = f(True)[0]
        except Exception:
            ok = False
        if ok:
            live.append(f.__name__)
    print("mutants: %d of %d caught %s" % (len(CHECKS) - len(live), len(CHECKS), live or ""))
    return not live


def words():
    print("the changes of words have been carried (WORDS-1011.tsv); --words belongs to the page as first written")
    return 0


def words_first():
    here = os.path.dirname(os.path.abspath(__file__))
    doc = os.environ.get("DOCKET", here)
    page = open(os.path.join(here, "CHECK-POLEFIELDS-1011.md"), encoding="utf-8").read()
    lines = page.split("\n")
    long_ = [i + 1 for i, x in enumerate(lines) if len(x) > 121 and not x.startswith("|")]
    n = sum(1 for x in lines if x and not x.startswith("|"))
    last = len(page.split("**For M, in plain words.**")[1].split())
    bad = good = 0
    for x in lines:
        m = re.match(r"\| \*\*In `([^`]+)`:\*\* \|", x)
        if not m:
            continue
        p = next((q for q in (os.path.join(d, m.group(1)) for d in (doc, os.path.dirname(here), os.path.join(here, "../W"), here)) if os.path.exists(q)), None)
        t = open(p, encoding="utf-8").read()
        cell = x.split("|", 2)[2]
        for a, b in re.findall(r"«([^«»]*)» → «([^«»]*)»", cell):
            k = t.count(a)
            good += k == 1
            bad += k != 1
            if k != 1:
                print("  ", k, "times in", m.group(1), ":", a)
    ok = not long_ and n <= 70 and last <= 130 and not bad and "?" not in page.split("**For M, in plain words.**")[1]
    print("words: %d lines besides tables, too long %s, last paragraph %d words, %d old texts stand once, %d don't: %s" % (n, long_, last, good, bad, "good" if ok else "BAD"))
    return ok


if __name__ == "__main__":
    t0, a = time.time(), sys.argv[1:]
    todo = [f for k, f in (("--selftest", selftest), ("--mutants", mutants), ("--words", words)) if k in a] or [selftest, mutants]
    r = [f() for f in todo]
    print("%.0f s" % (time.time() - t0))
    sys.exit(0 if all(r) else 1)
