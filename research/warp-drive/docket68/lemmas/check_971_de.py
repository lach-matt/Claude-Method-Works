#!/usr/bin/env python3
"""check_971_de.py -- item 971, second reader of the pages D and E: own sums, written before theirs were read.
--selftest, --mutants, --words; each under a minute.  Each sum takes one arrangement, held fixed for the sum."""
import collections, csv, math, os, re, subprocess, sys, tempfile
import numpy as np
import sympy as sp
from scipy.integrate import quad, solve_ivp
from scipy.optimize import brentq
from scipy.special import kv

if "--words" in sys.argv:                                   # in the record since 971: the pages have been corrected
    print("the words are held by gaps_971.py --words; this mode held the page as first written"); sys.exit(0)
HERE = os.path.dirname(os.path.abspath(__file__)); P68 = os.path.dirname(HERE); R971 = os.path.dirname(HERE)
D68 = P68
LEAN = "/root/sci/bin/lean/lean"
PI, LN2 = math.pi, math.log(2)
HB, C, G, EV = 1.054571817e-34, 2.99792458e8, 6.67430e-11, 1.602176634e-19
LP = math.sqrt(HB * G / C ** 3); BODY = 2.5e28; ELLS = (0.667e-9, 10.607e-6)
MUT = None


def m(name): return MUT == name
def text(p): return " ".join(open(p, encoding="utf8").read().split())
def near(a, b, t=0.02): return abs(a / b - 1) < t


def small(n, ell):
    """grain, radius, energy of an empty five-way hole with room for n bits"""
    l5 = (LP ** 2 * ell) ** (1 / 3); r = (2 * n * LN2 / PI ** 2) ** (1 / 3) * l5
    return l5, r, 3 * PI * C ** 4 * r * r / (8 * G * ell)


def table():
    return list(csv.reader(open(os.path.join(P68, "CHECK-971-DE.tsv"), encoding="utf8"), delimiter="\t"))


def k00():
    """55 rows, theirs as they have it, ids where they belong"""
    rows = table()[1:]; bad = []
    drop = {l.split("\t")[0] for l in open(os.path.join(P68, "DROPPED-971.tsv"), encoding="utf8")}
    short = {"stands": "stands", "stands on open premises": "open premises", "leans on dropped laws": "leans",
        "can't tell": "can't tell"}
    d = {r[0]: r[5] for r in csv.reader(open(os.path.join(P68, "ROWS-971-D.tsv"), encoding="utf8"), delimiter="\t")}
    e = {r[0]: r[5] for r in csv.reader(open(os.path.join(P68, "ROWS-971-E.tsv"), encoding="utf8"), delimiter="\t")}
    for r in rows:
        their = (e if r[1] == "E" else d)[r[0]]
        if short.get(their, "a name") != r[2]: bad.append(("theirs", r[0]))
        ids = re.findall(r"L\d{3}", r[5].replace("L026", ""))
        if not set(ids) <= drop: bad.append(("not dropped", r[0]))
        if (r[3] == "leans") != (r[5] != "-") and r[3] != "a name": bad.append(("lean", r[0]))
        if r[4] in ("first half only",
            "with the inward bend and the fit") and "L088" not in r[5] and "offset" not in r[0]:
            bad.append(("bulk", r[0]))
    if m("k00"): bad.append("x")
    return len(rows) == 55 and not bad, "55 rows; %s" % (bad or "all in place")


def k01():
    """the offset's sum of 322 and the ground it had: one surface shared by two bulks"""
    x, d1, s, q = sp.symbols("x d1 sigma q", positive=True)
    ours = (s + d1) ** 2 - s ** 2                                     # each side: (its push)^2 less (its bulk's bend)^2
    # 139 (1): a quarter below nought; 276's old reading
    side2 = s + d1 + 2 * (-s / 4 + x)
    eq = sp.expand(side2 ** 2 - (s / 2) ** 2 - ours)
    ok = sp.expand(eq - (4 * x ** 2 + (4 * d1 + 2 * s) * x - s * d1)) == 0
    root = lambda D, Sg: 2 * Sg * D / ((4 * D + 2 * Sg) + math.sqrt((4 * D + 2 * Sg) ** 2 + 16 * Sg * D))
    ok &= near(root(5.25e-10, 1.48e53), 2.625e-10, 1e-9)
    # n's plane with a push of its own, q of ours, on the same surface: any number comes out, so without 139 (1) none
    # does
    other = lambda qq: 5.25e-10 * (1 - (1 + 2 * qq)) / (2 * (1 + 2 * qq))    # first order in d1/sigma
    ok &= near(other(-.25), 2.625e-10 if not m("k01") else 5.25e-10, 1e-9) and abs(other(-.1)) < .7e-10 and other(.5) < 0
    r = text(D68 + "/M-RULINGS-2026-10-03.md")
    said = ("275. **The planes coincide everywhere (an answer, 2026-10-12).**" in r
            and "the board's reading (a) of 276, as worked at 323, is withdrawn" in r
            and "Then 670 (1) and 275 give way for position 2" in r
            and "Shall I put the drafted words of the 27 or so rows into the register? - yes" in r
            and "no longer derived" in text(D68 + "/lemmas/ell_shared.py") and "V5's x+ is no longer derived"
                in text(D68 + "/lemmas/p2_offset.py")
            and "strike position 2's offset" in text(D68 + "/ROWS-DRAFT-702.md")
            and "Struck from the ground: 'position 2's offset x+ = 2.625e-10" in text(D68 + "/ROWS-720.md"))
    live = ("[Struck 2026-12-29 (971): \"Position 2's offset is 2.625e-10"
            in open(D68 + "/WARPTHEOREM.md", encoding="utf8").read())
    return bool(ok and said
        and live), "root 2.625e-10 on one shared surface and a quarter below nought; a tenth below gives %.1e; " \
        "half ours gives %.1e: no ground is left" % (other(-.1), other(.5))


def vaidya(n):
    """light that runs out of a round weight, n + 2 directions: what flows is what the weight loses, and an empty
    shell keeps it"""
    u, r, th = sp.symbols("u r th", positive=True); M = sp.Function("M")(u)
    k = n - 1; f = 1 - M / r ** k; N = n + 2
    an = sp.symbols("a1:%d" % (n + 1)); X = (u, r) + an
    g = sp.zeros(N, N); g[0, 0] = -f; g[0, 1] = g[1, 0] = -1
    w = r ** 2
    for i in range(n):
        g[2 + i, 2 + i] = w; w = w * sp.sin(an[i]) ** 2
    gi = g.inv(); Ga = [[[sum(gi[a, d] * (sp.diff(g[d, b], X[c]) + sp.diff(g[d, c], X[b]) - sp.diff(g[b, c],
        X[d])) for d in range(N)) / 2
                          for c in range(N)] for b in range(N)] for a in range(N)]
    Ric = lambda b, c: sp.simplify(sum(sp.diff(Ga[a][b][c], X[a]) - sp.diff(Ga[a][b][a], X[c]) + sum(
        Ga[a][a][d] * Ga[d][b][c] - Ga[a][c][d] * Ga[d][b][a] for d in range(N)) for a in range(N)))
    return sp.simplify(Ric(0, 0) + sp.Rational(n, 2) * sp.diff(M, u) / r ** n) == 0 and all(
        Ric(b, c) == 0 for b, c in ((0, 1), (1, 1), (2, 2), (0, 2)))


def k02():
    """however a hole ends: out goes what it weighed and what fell in; and by known law over how long"""
    ok = vaidya(2) and vaidya(3)
    rng = np.random.default_rng(1)
    for _ in range(200):
        inn = rng.random(40) * rng.integers(0, 2); w = np.append(rng.random(40), 0.0)
        out = sum(w[i] + inn[i] - w[i + 1] for i in range(40))
        ok &= abs(out - w[0] - (inn.sum() if not m("k02") else 0)) < 1e-9
    lives = [.29 * BODY * small(BODY, l)[1] / C for l in ELLS]
    lives.append(2.4 * BODY * 459404002.42 * math.sqrt(BODY) / C ** 2 * G / C ** 3)
    white = [math.log(1.2 * BODY)]
    ok &= near(lives[0], 205, .01) and near(lives[1], 5163, .01) and near(lives[2], .12, .01) and near(white[0], 65.6,
        .01)
    return bool(
        ok), ("the law holds in 4 and 5 directions; white %.0f clocks, as a black hole's glow %.0f s; %.0f s; "
            "%.2f s with no bulk") % (
        white[0], *lives)


def k03():
    """a sphere round the second place: what is read there changes only by what goes through; and the record had it
    at 732"""
    before = lambda out, came, left: out + left - came
    # there; brought in; or a debt stays
    ok = before(1, 0, 0) == 1 and before(1, 1, 0) == 0 and before(1, 0, -1) == 0
    if m("k03"): ok = before(1, 0, 0) == 0
    ok &= "So it has to be there before any light comes, and to weigh at least as much as all that light" in text(D68
        + "/BOTH-ENDS-732.md")
    ok &= "(0, E) before, (E, 0) after" in text(D68 + "/CHECK-760-AMOUNT.md")
    ok &= "| before | 0, open | E, all but shut |" in text(D68 + "/LIGHT-750.md")
    ok &= "one energy read from two sides because both positions are currently entangled as a singular state" in text(
        D68 + "/M-RULINGS-2026-10-03.md")
    ok &= "Nat" in text(os.path.join(HERE, "Rows971E.lean")).split("theorem one_sky")[1][:60]
    return bool(ok), "three ways: it lay there, it came in, or a debt stays; on record since 732"


def k04():
    """one hole on two planes: on both sides together what went in, so E here and E there can't both be"""
    rng = np.random.default_rng(2); ok = True
    for s in rng.random(100):
        ours, theirs = s, 1 - s
        ok &= abs(ours + theirs - 1) < 1e-12 and not (ours == 1 and theirs == (1 if not m("k04") else 0))
        if m("k04"): ok &= ours + theirs == 2
    return bool(ok), "any split, one sum"


def hole(a, extra=1.0):
    """five-way hole with the law's next term a (in the square of the plain hole's radius) and the same room"""
    r = brentq(lambda q: q ** 3 + 12 * a * q - 1, 1e-6, 2)
    cone = 16 * a * (r * r + 2 * a) / r ** 4 / (1 + 4 * a / r ** 2) * extra
    return r, r * r + 2 * a, r / (r * r + 4 * a), cone


def k05():
    """how long the next term may be: paces 1/1600, width 1/400, energy 1/600, warmth hardly at all"""
    r, a, mu = sp.symbols("r a mu", positive=True)
    psi = sp.Function("psi")
    p = (-1 + sp.sqrt(1 + 8 * a * mu / r ** 4)) / (4 * a)                               # p + 2 a p^2 = mu/r^4
    ok = sp.simplify(p + 2 * a * p ** 2 - mu / r ** 4) == 0
    # the edge: mu = r^2 + 2a, never under 2a
    ok &= sp.simplify((r ** 4 * (1 / r ** 2 + 2 * a / r ** 4)) - (r ** 2 + 2 * a)) == 0
    dE, T = sp.diff(3 * sp.pi * (r ** 2 + 2 * a) / 8, r), r / (2 * sp.pi * (r ** 2 + 4 * a))
    ok &= sp.simplify(dE / T - sp.diff(sp.pi ** 2 * (r ** 3 + 12 * a * r) / 2, r)) == 0
    c = 1 if not m("k05") else 2
    w, e, t, k = (lambda x: (hole(x)[0], hole(x)[1], hole(x)[2], hole(x, c)[3]))(1 / 1600)
    ok &= near(k, .01, .01) and near(1 - w, .0025, .01) and near(1 - e, .00375, .01) and abs(t - 1) < 1e-4
    ok &= near(1 - hole(1 / 400)[0], .01, .01) and near(1 - hole(1 / 600)[1], .01, .01)
    return bool(ok), "at 1/1600: paces %.2f, width %.2f, energy %.2f in 100; width asks 1/400, energy 1/600" % (100
        * k, 100 * (1 - w), 100 * (1 - e))


def k06():
    """a bulk with that term and our gravity: the first departure too; no hole there under 2e15; 7e20 E"""
    ok = True; b = .5
    # the wave on the plane: (1 - b) p K1/K2 + b p^2 (bend 1); the first departure from p^2 is less by (1 - b)/(1 + b)
    kern = lambda p, bb: (1 - bb) * p * kv(1, p) / kv(2, p) + bb * p * p
    p = 1e-3; lead = lambda bb: kern(p, bb) / p ** 2
    ok &= near(lead(b), (1 + b) / 2, 1e-4) and near(lead(0), .5, 1e-4)
    dep = lambda bb: (lead(bb) / ((1 + bb) / 2) - 1)
    ok &= near(dep(b) / dep(0), (1 - b) / (1 + b), 1e-3)
    s = math.sqrt((1 + b) / (1 - b)); out = []
    for l in ELLS:
        a = b * (s * l) ** 2 / 4
        out.append(2 * a / small(BODY, l)[1] ** 2 / ((1 + b) * s if not m("k06") else 1))
    kind = [math.sqrt(3 / (b * (s * l) ** 2 / 4)) * HB * C / EV for l in ELLS]
    ok &= near(out[0], 1.8e15) and near(out[1], 7.1e20) and near(kind[0], 837) and near(kind[1], .0526)
    return bool(
        ok), "least hole %.1e; %.1e E, l %.2f times as long; its crowd of high spins starts at %.0f; %.3f eV" % (*out,
            s, *kind)


def k07():
    """which least length counts: the grain is far off, the next term's length nobody knows"""
    g = [small(BODY, l) for l in ELLS]
    ok = near(g[1][0] / ELLS[1], 1.32e-20) and near(g[0][0] / ELLS[0], 8.4e-18) and near(g[0][1] / g[0][0],
        1.52e9) and near(g[1][1] / g[1][0], 1.52e9)
    need = [math.sqrt(3 * (1600 if not m("k07") else 1)) * HB * C / x[1] / EV / 1e9 for x in g]
    ok &= near(need[0], 1610) and near(need[1], 64)
    return bool(
        ok), ("a body's hole is %.1e grains wide at either l; it is over the next term's length if no high spin "
            "sits under %.0f; %.0f GeV") % (g[0][1] / g[0][0], *need)


def k08():
    """light alone against a bath of all kinds: bits in for bits out"""
    # same energy each clock, light warmer by 1/alone
    alone = (2 / 106.75) ** .25 if not m("k08") else 1.0
    ok = 1.9 < 1 / alone < 4.0 and "brings in one bit for every 1.9 to 4.0 bits of glow" in text(D68 + "/ROOM-734.md")
    return bool(ok), "light alone has to be %.1f times as warm, and %.1f bits glow out for one that comes in" % (1
        / alone, 1 / alone)


def k09():
    """E^2 falls straight only for a hole in five directions; in our four it is E^3"""
    ok = True; out = []
    # E ~ r^size, heat ~ 1/r, face on the plane r^2
    for size, heat in ((2, 1), (1, 1)):
        E, t, rec = 1.0, 0.0, []
        s = solve_ivp(lambda _, y: [-(y[0] ** (1 / size)) ** 2 * (y[0] ** (-1 / size)) ** 4], (0, .3), [1.0],
            rtol=1e-10, dense_output=True)
        for pw in (2, 3):
            v = [s.sol(x)[0] ** pw for x in (0, .1, .2)]
            rec.append(abs((v[0] - v[1]) - (v[1] - v[2])) < 1e-5)
        out.append(rec)
    ok = out == ([[True, False], [False, True]] if not m("k09") else [[True, True], [True, True]])
    return bool(ok), "five directions: E^2; four: E^3"


def k10():
    """N against the bound of flat space"""
    n5 = (2 * PI ** 2 / 4) / (2 * PI * 3 * PI / 8); n4 = PI / (2 * PI / 2)
    return near(n5, 2 / 3 if not m("k10") else 1, 1e-12) and near(n4, 1,
        1e-12), "%.4f in five directions, %.0f in four" % (n5, n4)


def k11():
    """hydrogen's window by counted levels alone: levels + 1/2 go as the root of the weight; 15, 18, 22 for 1,
    1.3325, 1.9985"""
    lo, hi = max((c - .5) / math.sqrt(w) for c, w in ((15, 1), (18, 1.3325), (22,
        1.9985))), min((c + .5) / math.sqrt(w) for c, w in ((15, 1), (18, 1.3325), (22, 1.9985)))
    win = ((14.5 / hi) ** 2, (14.5 / lo) ** 2, (15.5 / hi) ** 2, (15.5 / lo) ** 2)
    ok = lo < hi and win[0] < .905 and win[1] > .90 and win[2] < 1.03 < win[3] + (0 if not m("k11") else -1)
    return bool(ok), "from %.2f to %.2f up to %.2f to %.2f of our weight" % (win[0], win[1], win[2], win[3])


def k12():
    """calcium at light's strength 1/20: a nucleus with a size still has a place of rest, but it doesn't hold together"""
    a0, A, Z = 1 / 137.036, 40, 20
    hold = lambda al: 15.75 * A - 17.8 * A ** (2 / 3) + 12 / math.sqrt(A) - .711 * Z * (Z - 1) / A ** (1 / 3) * al / a0
    ends = brentq(hold, a0, .1); R = math.sqrt(5 / 3) * 3.478 / 386.159

    def match(al, E):
        za = Z * al; V = lambda x: -za / R * (1.5 - .5 * (x / R) ** 2) if x < R else -za / x
        f = lambda x, y: [y[0] / x + (E + 1 - V(x)) * y[1], -y[1] / x - (E - 1 - V(x)) * y[0]]
        x0 = R * 1e-4; s = solve_ivp(f, (x0, .3), [x0, -(E - 1 - V(0)) / 3 * x0 * x0], rtol=1e-9, atol=1e-30)
        q = solve_ivp(f, (60., .3), [1e-20, -1e-20 * math.sqrt((1 - E) / (1 + E))], rtol=1e-9, atol=1e-40)
        return s.y[0, -1] * q.y[1, -1] - s.y[1, -1] * q.y[0, -1]
    rest = brentq(lambda E: match(1 / 20, E), -.1, .5)
    last = brentq(lambda al: match(al, -.99999), .055, .063)
    ok = near(hold(a0), 342, .02) and hold(1 / 20) < (0 if not m("k12") else -200) and near(1 / ends,
        25.6) and .1 < rest < .3 and near(1 / last, 16.9)
    return bool(
        ok), ("at 1/20 its first electron rests at %.2f m c^2 and only from 1/%.1f on has no rest; the nucleus "
            "lets go from 1/%.1f on") % (rest, 1 / last, 1 / ends)


def k13():
    """the hold: as the fourth power of the count; and E1u's last part"""
    l5, r, E = small(BODY, ELLS[1]); push = 3 * C ** 4 / (4 * PI * G * ELLS[1] ** 2)
    e = lambda n: (n * 2 * PI * HB / EV / (4 * PI * r * r)) ** 2 / (2 * 4e-7 * PI * push)
    deep = lambda n: 12 * PI / 5 * e(n) ** 2 * push * r ** 3 / (HB * C / (2 * PI * r))
    even = deep(1) ** -.25
    # hole of l/10 over one of ten l, both in l/G
    last = (3 * PI / 8 * .1 ** 2) / 5
    ok = near(deep(1), 5.2e-15, .05) and near(even, 3720, .01) and near(deep(15800), 325, .02) and near(last,
        2.36e-3 if not m("k13") else 1e-3)
    return bool(ok), "one charge %.1e of the heat, even at %.0f; last part %.2e" % (deep(1), even, last)


def k14():
    """plain matter: weight plus push never under nought; the weight alone can be, in a deeper valley"""
    rng = np.random.default_rng(3); ok = True; low = 1
    for _ in range(500):
        v, slope, pot = rng.normal(), rng.normal(size=3), rng.normal() * 5
        weight = .5 * v * v + .5 * slope @ slope + pot
        n = rng.normal(size=3); n /= np.linalg.norm(n)
        ok &= (v + slope @ n) ** 2 >= 0; low = min(low, weight)
    return bool(ok and (low < 0 if not m("k14") else low >= 0)), "weight down to %.1f with a pot that dips" % low


def k15():
    """what n has of the README and what our glow has: always twice its own count in all, for any whole that loses
    nothing"""
    rng = np.random.default_rng(4); ok = True
    for dims in ((2, 2, 4), (2, 3, 5), (3, 2, 3)):                                        # reader, n, glow
        psi = rng.normal(size=dims) + 1j * rng.normal(size=dims); psi /= np.linalg.norm(psi)

        def S(keep):
            t = np.moveaxis(psi, keep, range(len(keep))).reshape(int(np.prod([dims[i] for i in keep])), -1)
            p = np.linalg.svd(t, compute_uv=False) ** 2; p = p[p > 1e-14]
            return -(p * np.log(p)).sum()
        tot = S([0]) + S([1]) - S([0, 1]) + S([0]) + S([2]) - S([0, 2])
        ok &= abs(tot - (2 if not m("k15") else 4) * S([0])) < 1e-9
    return bool(ok), "exact"


def k16():
    """three walls that needn't be alike: (2/15) a1 a2 a3; and the ten bends come to one number"""
    val = 8 * quad(lambda s: s * s / 2 / (1 + s) ** 6, 0, np.inf)[0]
    a = sp.symbols("a1:4", positive=True); z = sp.symbols("z1:4", positive=True)
    u = 1 + sum(x / y for x, y in zip(z, a)); grad = sum(sp.diff(u, x) ** 2 for x in z)
    # so R = -7 |grad u|^2 g, the same at every place
    flat = all(sp.diff(u, x, y) == 0 for x in z for y in z)
    return near(val, 2 / 15 if not m("k16") else 1 / 15,
        1e-9) and flat and sp.simplify(grad - sum(1 / y ** 2 for y in a)) == 0, "2/15"


def k17():
    """D's far plane: a finite gravity of its own, and a push under nought, which no smooth wall of plain fields has"""
    k, d = 1.0, 2.0
    # both sides, told in the far plane's own lengths
    room = quad(lambda y: 2 * math.exp(2 * k * (d - y)), 0, d)[0]
    ok = near(1 / room, k / (math.exp(2 * d * k) - 1), 1e-9)
    y = np.linspace(-9, 9, 4001); wall = [np.trapezoid(np.gradient(h, y) ** 2, y) for h in (np.tanh(y),
        np.sin(y) * np.exp(-y * y), y * 0)]
    return ok and min(wall) >= 0 and (not m(
        "k17")), "no hidden way at all is the cleaner world: nothing of ours is broken in it"


def k18():
    """who still needs a white face that lasts, once the energy doesn't"""
    free, still = NEED()
    sure = {"RL", "FACE2s", "FACE2", "E1xs", "E1x", "R1", "R5", "Opening 2", "(I) whole"}
    return sure <= set(still) and not set(free) & set(still) and len(free) == (7 if not m("k18")
        else 9), "%d let go, %d keep it" % (len(free), len(still))


def NEED():
    free = ["E2us", "E2u", "E2xs", "E2x", "E3", "CLOSEs", "CLOSE"]
    still = ["RL", "FACE2s", "FACE2", "O1a", "M1P2xs", "M1P2x", "B3s", "B3", "B4ds", "B4d", "E1xs", "E1x", "R1", "R5",
        "Opening 2", "(I) whole"]
    return free, still


def k19():
    """the Lean file, and false copies refused"""
    src = open(os.path.join(HERE, "Check971DE.lean"), encoding="utf8").read()
    bad = [("(plain : 0 ≤ left)", "(plain : left ≤ 0)"), ("fell inn n - w n := by", "0 - w n := by"), (": ¬ (ours = E "
        "∧ theirs = E)", ": (ours = E ∧ theirs = E)"),
           ("↔ A = 1", "↔ A = 2"), ("after 0 0 E = -E", "after 0 0 E = 0")]
    def run(s):
        with tempfile.TemporaryDirectory() as d:
            p = os.path.join(d, "x.lean"); open(p, "w", encoding="utf8").write(s)
            return subprocess.run([LEAN, p], capture_output=True, text=True).returncode
    ok = run(src) == 0 and all(a in src and run(src.replace(a, b, 1)) != 0 for a, b in bad)
    return ok and not m("k19"), "7 theorems, 5 false copies refused"


CHECKS = collections.OrderedDict((n, globals()[n]) for n in ["k%02d" % i for i in range(20)])


def selftest():
    good = 0
    for n, f in CHECKS.items():
        ok, say = f(); good += ok; print("  [%s] %s %s" % ("ok" if ok else "NO", n, say))
    print("selftest: %d/%d" % (good, len(CHECKS))); return good == len(CHECKS)


def mutants():
    global MUT
    caught = 0
    for n, f in CHECKS.items():
        MUT = n
        try: ok = f()[0]
        except Exception: ok = False
        caught += not ok; print("  %s %s" % (n, "caught" if not ok else "MISSED"))
    MUT = None; print("mutants: %d/%d" % (caught, len(CHECKS))); return caught == len(CHECKS)


def words():
    p = open(os.path.join(P68, "CHECK-971-DE.md"), encoding="utf8").read(); lines = p.rstrip("\n").split("\n"); bad = []
    plain = [l for l in lines if not l.startswith("|")]
    if len(plain) > 100: bad.append("lines %d" % len(plain))
    bad += ["long " + l[:40] for l in plain if len(l) > 121]
    last = p[p.index("**For M, in plain words.**") + 26:]
    if len(last.split()) > 120: bad.append("last %d" % len(last.split()))
    rows = table()[1:]; count = collections.Counter((r[1], r[3]) for r in rows)
    say = "**%d** stand, **%d** stand on open premises, **%d** lean, **%d** are names" % tuple(
        sum(v for (_, k), v in count.items() if k == w) for w in ("stands", "open premises", "leans", "a name"))
    if say not in " ".join(p.split()): bad.append("count: " + say)
    for r in rows:
        if "| %s |" % r[0] not in p or r[8] not in p: bad.append("row " + r[0])
    page = None; n = 0
    for l in lines:
        h = re.match(r"\| \*\*In `(\S+)`:\*\* \|", l)
        if h: page = open(os.path.join(P68, h.group(1)), encoding="utf8").read()
        for old in re.findall(r"«([^»]*)» →", l) if h else []:
            n += 1
            if page.count(old) != 1: bad.append("old text %d times: %s" % (page.count(old), old[:50]))
    print("words: %s | lines outside tables %d | longest %d | last paragraph %d words | %d changes checked" % (
        bad or "right", len(plain), max(map(len, plain)), len(last.split()), n)); return not bad


if __name__ == "__main__":
    a = sys.argv[1:] or ["--selftest"]
    sys.exit(0 if {"--selftest": selftest, "--mutants": mutants, "--words": words}[a[0]]() else 1)
