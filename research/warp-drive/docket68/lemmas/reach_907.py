#!/usr/bin/env python3
"""reach_907.py: what gravity's own quantum law joins to what, and what it doesn't (item 907, reach). Own code.

exact:    a1 (whole numbers and by hand), a4, a5, a6, b3, b4 (whole numbers), b6, c1, c2, c3
computed: a2, a3, b1, b2, b4's height, b5
READ:     r, E (SHARE-873.tsv); own depth 0.35 l for d(n) (BULKMAP-845); hill law (ACROSS-STRENGTH-903, a18)
Closed here: how a side finds, picks, sorts, tells apart or reads its partner; any procedure.
Run: --selftest | --mutants | --tsv | --lint PAGE | no argument: selftest and mutants
"""
import math
import os
import sys
import time
from fractions import Fraction as Fr

os.environ.setdefault("OMP_NUM_THREADS", "1")
import numpy as np
from scipy.integrate import quad

HERE = os.path.dirname(os.path.abspath(__file__))
HB, C, G = 1.054571817e-34, 299792458.0, 6.6743e-11
R, E, ELL = (8.49e-18, 2.135e-16), (1.541e19, 6.127e17), (0.667e-9, 10.607e-6)
X, Y, Z, I2 = np.array([[0, 1], [1, 0]], complex), np.array([[0, -1j], [1j, 0]]), np.diag([1., -1.]) + 0j, np.eye(2)
two = lambda q, f="%.1e": "; ".join(f % x for x in q)


def at(n, ops):
    """a product of one-spot pieces, ops = {spot: 2 x 2}"""
    m = np.eye(1, dtype=complex)
    for i in range(n):
        m = np.kron(m, ops.get(i, I2))
    return m


def sky(n, rng, tie=.4):
    """a small sky: every spot has its own piece, neighbours are tied; the law is the same at every spot"""
    h = sum(at(n, {i: .9 * X + .35 * Z}) for i in range(n))
    return h + tie * sum(at(n, {i: Z, i + 1: Z}) for i in range(n - 1))


def spots(vs):
    v = np.ones(1, complex)
    for a in vs:
        v = np.kron(v, a)
    return v


def ball(rng):
    v = rng.normal(size=2) + 1j * rng.normal(size=2)
    return v / np.linalg.norm(v)


# ---- A: our whole sky into another
def a1(bad=False):
    """each piece touches one spot, but all act at once: a sky alike all over turns over WHOLE, however many spots"""
    out = []
    for n in (1, 2, 4, 8):
        h = sum(at(n, {i: X}) for i in range(n if not bad else 1))
        w, u = np.linalg.eigh(h)
        s = np.zeros(2**n, complex)
        s[0] = 1                                                             # all up; after a quarter turn all down
        out.append(abs((u @ (np.exp(-1j * w * math.pi / 2) * (u.conj().T @ s)))[-1])**2)
    return min(out) > 1 - 1e-9, "all spots turned, 1, 2, 4, 8 of them: share %s" % ", ".join("%.6f" % x for x in out)


def a2(bad=False):
    """one GIVEN other sky: best share at any time dies off by a like factor a spot; our own sky's later: share 1"""
    logs, own = [], []
    for n in (2, 4, 6, 8):
        rng = np.random.default_rng(907)
        w, u = np.linalg.eigh(sky(n, rng))
        s = np.zeros(2**n, complex)
        s[0] = 1
        c = u.conj().T @ s
        t = np.linspace(0, 40, 801)
        path = u @ (np.exp(-1j * np.outer(w, t)) * c[:, None])               # our sky at every time
        best = []
        for _ in range(60):
            b = spots([ball(rng) for _ in range(n)]) if not bad else path[:, 333]
            best.append((abs(b.conj() @ path)**2).max())
        logs.append(np.mean(np.log(best)))
        own.append((abs(path[:, 333].conj() @ path)**2).max())
    a, f = np.diff(logs) / 2, math.exp((logs[-1] - logs[0]) / 6)
    return a.max() < -.3 and min(own) > 1 - 1e-9 and f < .75, "best share, mean of 60 skies, 2, 4, 6, 8 spots: %s; " \
        "a factor %.2f a spot; our own later: %.3f" % (", ".join("%.1e" % math.exp(x) for x in logs), f, min(own))


def a3(bad=False):
    """two whole skies under one law: what they have in common never changes, endless or closed, near or far"""
    n, rng = 7, np.random.default_rng(3)
    a, b = spots([ball(rng) for _ in range(n)]), spots([ball(rng) for _ in range(n)])
    h, h2 = sky(n, rng), sky(n, rng, .4 if not bad else .9)
    run = lambda m, v, t: (lambda w, u: u @ (np.exp(-1j * w * t) * (u.conj().T @ v)))(*np.linalg.eigh(m))
    o = [abs(np.vdot(run(h2, b, t), run(h, a, t))) for t in (0, .7, 3., 11.)]
    return max(o) - min(o) < 1e-9, "overlap at four times: %s" % ", ".join("%.6f" % x for x in o)


def a4(bad=False):
    """'unlike at endlessly many spots' isn't the test: by 1/j^2 at spot j half is left, by 1/j nothing"""
    p = q = Fr(1)
    left = {}
    for j in range(2, 2049):
        p *= 1 - Fr(1, j * j) if not bad else 1 - Fr(1, j)
        q *= 1 - Fr(1, j)
        if j in (32, 256, 2048):
            left[j] = (float(p), float(q))
    return p == Fr(2049, 4096) and q == Fr(1, 2048), "left after 32, 256, 2,048 spots: fast %s; slow %s" % (
        ", ".join("%.4f" % left[j][0] for j in left), ", ".join("%.4f" % left[j][1] for j in left))


def a5(bad=False):
    """how many are enough: 'something somewhere changes' grows sure, 'all come out just so' goes to nought"""
    toss, near = (math.ceil(k * math.log(10) / -math.log(p)) for k, p in ((122, .5), (122, .99)))
    p = Fr(1, 100)
    some, all_ = [1 - (1 - p)**n for n in (10, 100, 1000)], [(1 - p)**n for n in (10, 100, 1000)]
    ok = some[0] < some[1] < some[2] > Fr(9999, 10000) and all_[2] < Fr(1, 10000)
    stars = 1e22 * math.log10(2) if not bad else 1e22 * 2
    return ok and toss == 406 and abs(stars / 3e21 - 1) < .01, "1 in 1e122: %d toss-ups, or %d spots right 99 times " \
        "in 100; 1e22 stars, a toss-up each: 1 in 10^%.0e; some spot changes: %s" % (toss, near, stars,
        ", ".join("%.4f" % float(x) for x in some))


def a6(bad=False):
    """a closed sky has a last number of spots: what is left is next to nothing and not nothing"""
    n = 5000 if not bad else 0
    left = Fr(1, 2)**n
    return 0 < left < Fr(1, 10**1500), "5,000 toss-ups: 1 in 10^%d, over nought" % round(n * math.log10(2))


# ---- B: README here, README at n
def b1(bad=False):
    """the README's trip in a sky of 2 to 6 further spots that move, and it touches one: the sky's size doesn't
    come in"""
    out = []
    for n in (2, 3, 4, 5, 6):
        rng = np.random.default_rng(1)
        d = 2**n
        hop = np.array([[0, 1, 0], [1, 0, 1], [0, 1, 0]], complex)           # here, between, at n
        h = np.kron(np.eye(3), .5 * sky(n, rng)) + np.kron(hop, np.eye(d))
        for i in range(1 if not bad else n):                                 # it touches the spot next to it
            h = h + .2 * np.kron(np.diag([1., 0, -1]), at(n, {i: Z}))
        w, u = np.linalg.eigh(h)
        s = np.zeros(3 * d, complex)
        s[0] = 1
        v = u @ (np.exp(-1j * w * math.pi / math.sqrt(2)) * (u.conj().T @ s))
        out.append((abs(v[2 * d:])**2).sum())
    return max(out) - min(out) < 2e-3 and out[-1] > .9, "share at n: %s" % ", ".join("%.4f" % x for x in out)


def quanta(d, s, big):
    """quanta of a field between 'weight here' and 'weight d off', per G m^2/hbar c, waves up to a size big.
    d None: the weight leaves this gravity for another one (both gravities counted)"""
    f = lambda u: math.exp(-math.exp(2 * u) * s * s)
    lo, hi = -math.log(big), math.log(6 / s)
    way = (lambda u: 1.) if d is None else (lambda u: 1 - np.sinc(math.exp(u) * d / math.pi))
    return 2 / math.pi * quad(lambda u: way(u) * f(u), lo, hi, limit=900)[0]


def b2(bad=False):
    """one gravity for both: a last number of quanta differs. A gravity wholly its own: as many more with each step
    out, no last number, so endlessly far apart"""
    sizes = [1e1, 1e5, 1e9, 1e26]
    one = [quanta(1., .5, q) for q in sizes]
    own = [quanta(None if not bad else 1., .5, q) for q in sizes]
    per = (own[3] - own[2]) / math.log(1e17)
    m = G * 4900 / (HB * C)
    return abs(one[3] / one[2] - 1) < 1e-6 and abs(per * math.pi / 2 - 1) < 1e-3, "70 kg, waves to 10, 1e5, 1e9, " \
        "1e26 m: one %s; own %s; %.1e for each factor e" % (two([m * x for x in one]), two([m * x for x in own]),
        m * per)


def reach(start, keeps):
    """all ways of moving weight by single units among the four places, with the totals kept"""
    seen, todo = {start}, [start]
    moves = [(i, j) for i in range(4) for j in range(4) if i != j]
    while todo:
        s = todo.pop()
        for i, j in moves:
            t = list(s)
            t[i] -= 1
            t[j] += 1
            t = tuple(t)
            if min(t) >= 0 and t not in seen and all(k(t) == k(start) for k in keeps):
                seen.add(t)
                todo.append(t)
    return seen


def b3(bad=False):
    """weight as (our light, hole on our side, hole on theirs, their light): one gravity keeps one total, and a way
    leads to n; two gravities keep two, and none does: weight is then like a charge, it can't leave its plane"""
    here, there = (3, 0, 0, 0), (0, 0, 0, 3)
    one = [sum]
    own = [lambda t: t[0] + t[1], lambda t: t[2] + t[3]] if not bad else [sum]
    a, b = there in reach(here, one), there in reach(here, own)
    return a and not b, "one gravity: at n reached %s; two: %s" % (a, b)


def loose(weight):
    """gravities of full reach in a bulk of n rooms: the waves of no weight of the even law, sum w (x_i - x_j)^2;
    whole numbers, by elimination"""
    n = len(weight) + 1
    m = [[Fr(0)] * n for _ in range(n)]
    for i, w in enumerate(weight):
        m[i][i] += w
        m[i + 1][i + 1] += w
        m[i][i + 1] -= w
        m[i + 1][i] -= w
    rank = 0
    for c in range(n):
        p = next((r for r in range(rank, n) if m[r][c]), None)
        if p is None:
            continue
        m[rank], m[p] = m[p], m[rank]
        for r in range(rank + 1, n):
            if m[r][c]:
                f = m[r][c] / m[rank][c]
                m[r] = [x - f * y for x, y in zip(m[r], m[rank])]
        rank += 1
    return n - rank


def b4(bad=False):
    """a bulk in one piece has one gravity of full reach at the most, whatever its shape and however many planes; two
    only if the way between is nought (a face where clocks stop, or another bulk). Each plane reads it by its height"""
    slope = [Fr(1, 2)**i for i in range(8)]                                  # one top, falling away
    tops = [Fr(1, 2)**min(i, 9 - i) for i in range(10)]                      # two tops, a deep valley between
    cut = tops[:4] + [Fr(0) if not bad else Fr(1, 10**9)] + tops[5:]
    n = [loose(w) for w in (slope, tops, cut)]
    h = [math.exp(-2 * y) for y in (0, math.log(2) / 2)]
    return n == [1, 1, 2] and abs(h[1] - .5) < 1e-12, "one top %d, two tops with a valley %d, cut between %d; height " \
        "at 0.35 l: %.2f of ours" % (*n, h[1])


def b5(bad=False):
    """d(n) by depth: 0.35 l down. A hill at our plane, then a fall by itself: past theirs at 0.71 of light's speed
    after l/c, with 0.29 of E to spare, and their plane holds it by next to nothing"""
    y = math.log(2) / 2
    hill = [8 / (3 * math.pi) * r / l for r, l in zip(R, ELL)]               # a lone plane, its whole push
    # free fall from rest at our plane in the depth's own bend: z = l e^(y/l), clocks run as l/z
    z, v, t, dt = 1., 0., 0., 1e-5                                           # units of l and l/c; by numbers
    while z < math.exp(y):
        v += (1 - v * v) / z * dt * (1 if not bad else 2)
        z += v * dt
        t += dt
    left = 1 - math.exp(-y)
    ok = abs(t - 1) < 2e-3 and abs(v - math.sqrt(.5)) < 2e-3 and left > 1e7 * max(hill)
    return ok, "%s radii off; hill %s J; there after %s s at %.2f c; %.2f E over, held by %s E" % (
        two([y * l / r for l, r in zip(ELL, R)]), two([h * e for h, e in zip(hill, E)]),
        two([t * l / C for l in ELL]), v, left, two(hill))


def b6(bad=False):
    """what must be alike in 'here' and 'at n': light has no charge and no count, a body has 4e28 heavies"""
    light, body = (0, 0), (70 / 1.66054e-27, 0)
    move = light if not bad else body
    return move == (0, 0) and body[0] > 4e28, "light: charge 0, heavies 0; a body's own matter: %.1e heavies" % body[0]


# ---- C: the positions
def whole(line, *steps):
    """a magnetic line of 'line' times ours beside charges in units of OUR electron's: each product whole?"""
    return all((line * s).denominator == 1 for s in steps)


def c1(bad=False):
    """are our lines whole there? For all but a(n) yes; at a(n) half a line, whole if its electron keeps our step"""
    ours, half = whole(Fr(1), Fr(1), Fr(1)), whole(Fr(1), Fr(1, 2) if not bad else Fr(1), Fr(1))
    mend, pairs = whole(Fr(1), Fr(1), Fr(2)), whole(Fr(2), Fr(1, 2), Fr(1))
    return ours and not half and mend and pairs, "ours %s; electron 1/2 %s; proton of two steps %s; an even count of " \
        "lines %s" % (ours, half, mend, pairs)


# columns: plane there beforehand? one gravity, the bulk's? totals alike (only light goes)? lines whole? can it rest
# there?
Q, YES, NO = "if", "yes", "no"
PLACES = [
    # id, reading, differs, plane there, one gravity, light only, lines whole, comes to rest, words, source
    ("x(n)", "our own universe, another place", "nothing", YES, YES, YES, YES, YES,
     "plain motion, as to Mars", "CHECK-ACROSS-903 3"),
    ("x(n)", "a second one like ours, beside us", "its stars only", Q, YES, YES, YES, YES,
     "its plane; a hill, or one hole on both", "BIRTHS-896 4; COMPARE-800 6"),
    ("c(n)", "beside us (767)", "the sign", Q, YES, YES, YES, YES,
     "its plane, at most 0.45 as warm as we; the sign stays theirs (877)", "NEIGHBOURS-788 3; COMPARE-800 0.2"),
    ("c(n)", "our twin, past the birth's hole (889)", "the sign", YES, NO, YES, YES, YES,
     "a gravity wholly its own, a face between", "BIRTH-730 3; TWINS-889 7"),
    ("d(n)", "beside us, matter 0.71 as heavy", "weight of matter", Q, YES, YES, YES, YES,
     "its plane; what makes matter lighter", "COMPARE-800 1; CHECK-COMPARE-800 0.1"),
    ("d(n)", "0.35 l down our depth", "gravity, by the leak", Q, YES, YES, YES, Q,
     "its plane; it falls past it, 0.29 E has to go", "b5; D-800 1"),
    ("d(n)", "0.35 a along a wall", "gravity, by the leak", Q, YES, YES, YES, "unknown",
     "under the least length: no sum holds there", "NEIGHBOURS-788 0.3, 3"),
    ("d(n)", "a bulk of its own bend (691)", "gravity", NO, NO, YES, YES, YES,
     "another bulk: against 212, 785", "D-800 1"),
    ("z(n)", "beside us", "neutrinos heavy, twice the neutrons", Q, YES, YES, YES, YES,
     "its plane; the tie or edge that makes them heavy", "REGION-869; Z-800"),
    ("y(n), e(n)", "beside us; one cell", "light 0.31", Q, YES, YES, YES, YES,
     "its plane; a law that turns light alone down; planes 1.3 r apart at most", "YE-800 0.2, 0.3"),
    ("b(n)", "beside us", "light 0.20", Q, YES, YES, YES, YES,
     "the same; 1.17 r at most", "B-800 0; COMPARE-800 1"),
    ("a(n)", "electron of one step, proton of two, light 1/4", "charge steps", Q, YES, YES, YES, YES,
     "its plane; a carrier for such a proton; no hydrogen, so no body", "HBAR-803; CHECK-COMPARE-800 0.2"),
    ("a(n)", "electron's charge a half (691)", "the electron's charge", Q, YES, YES, Q, YES,
     "one line of ours is half a line there: only if the bulk's least line is two of ours", "c1; A-800 0.1"),
    ("any", "in another arrangement only (896, 897)", "its whole sky", NO, "-", "-", "-", "-",
     "its plane isn't in ours; no step leads there", "a2, a3"),
]


def verdict(p):
    marks = p[3:8]
    if NO in marks:
        return "not by this law"
    if "unknown" in marks:
        return "not known"
    return "yes if" if Q in marks else "yes"


def c2(bad=False):
    """the rule gives one verdict a reading; no position is shut out, some readings are"""
    rows = PLACES if not bad else [p[:4] + (NO,) + p[5:] for p in PLACES]
    best = {}
    for p in rows:
        for name in p[0].split(", "):
            best.setdefault(name, []).append(verdict(p))
    eight = [k for k in best if k != "any"]
    open_ = [k for k in eight if any(v.startswith("yes") for v in best[k])]
    n = {v: sum(verdict(p) == v for p in rows) for v in ("yes", "yes if", "not known", "not by this law")}
    return sorted(open_) == sorted("x(n) y(n) z(n) a(n) b(n) c(n) d(n) e(n)".split()) and n == {"yes": 1, "yes if": 9,
        "not known": 1, "not by this law": 3} and best["any"] == ["not by this law"], "%d of 8 positions open; " \
            "readings: %s" % (len(open_), n)


def c3(bad=False):
    """likeness decides neither: one with ALL our amounts, in another arrangement, no; unlike ones in ours, yes if"""
    alike = [p for p in PLACES if p[0] == "any"]
    unlike = [p for p in PLACES if p[0] in ("b(n)", "z(n)", "y(n), e(n)")]
    ok = all(verdict(p) == "not by this law" for p in alike) and all(verdict(p) == ("yes if" if not bad else "yes")
        for p in unlike)
    return ok, "%d unlike in amounts, all 'yes if'; another arrangement, however like: not by this law" % len(unlike)


CHECKS = [a1, a2, a3, a4, a5, a6, b1, b2, b3, b4, b5, b6, c1, c2, c3]


def run(bad=False):
    wrong = 0
    for f in CHECKS:
        t = time.time()
        ok, text = f(bad)
        good = ok != bad
        wrong += not good
        print("%-3s %-6s %5.1f s  %s" % (f.__name__, ("ok" if not bad else "caught") if good else "FAIL",
            time.time() - t, text if not bad else ""))
    print("%d checks, %d wrong%s" % (len(CHECKS), wrong, " (broken copies)" if bad else ""))
    return wrong


def tsv():
    with open(os.path.join(HERE, "..", "REACH-907.tsv"), "w", encoding="utf8") as f:
        f.write("# REACH-907.tsv: does gravity's own quantum law lead a README here to a README there? (reach_907.py)\n")
        f.write("position\treading\tdiffers from us in\tits plane in our arrangement beforehand\tone gravity, the bulk's"
            "\tonly light goes over\tour lines whole there\tcomes to rest there\tverdict\twhat stops it, or is owed"
            "\tsource\n")
        for p in PLACES:
            f.write("\t".join(p[:8] + (verdict(p),) + p[8:]) + "\n")
    print("REACH-907.tsv: %d readings" % len(PLACES))


def lint(path):
    t = open(path, encoding="utf8").read().split("\n")
    t = t[:-1] if t[-1] == "" else t
    long_ = [i + 1 for i, l in enumerate(t) if len(l) > 121]
    s = "\n".join(t)
    m = s[s.rfind("**For M, in plain words.**"):].split("**", 2)[2]
    box = [l[2:] for l in t if l.startswith("> ")]
    words = " ".join(box).replace("*", "").split("[")[0].split()
    print("lines %d (115), too long %s, for M %d words (150), map %d words (70)" % (len(t), long_, len(m.split()),
        len(words)))


if __name__ == "__main__":
    a = sys.argv[1:]
    if "--tsv" in a:
        tsv()
    elif "--lint" in a:
        lint(a[a.index("--lint") + 1])
    else:
        w = 0
        if "--mutants" not in a:
            w += run()
        if "--selftest" not in a:
            w += run(True)
        sys.exit(bool(w))
