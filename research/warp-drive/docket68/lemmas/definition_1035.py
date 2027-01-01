#!/usr/bin/env python3
"""definition_1035: a README as the definition of what a geometry should look like and how it should behave (item 1035).
Own code. d01 to d21; --selftest, --mutants (one broken copy a check). Second reader: CHECK-DEFINITION-1035.md; its corrections are worked in. Numbers that come from memory are marked
"recalled", those opened at the source "READ". Pairs of numbers by position; nothing here touches how a list is read."""
import math, sys, os
for _v in ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS", "MKL_NUM_THREADS"): os.environ.setdefault(_v, "1")
import numpy as np

MUT = None
def m(k): return MUT == k
def near(a, b, tol=.01): return abs(a - b) <= tol * abs(b)

AL = 7.2973525643e-3; EH = 4.3597447222060e-18; A0 = 5.29177210544e-11; HB = 1.054571817e-34; KB = 1.380649e-23
ME = 9.1093837139e-31; MP = 1.67262192595e-27; C = 299792458.; NA = 6.02214076e23; TA = HB / EH; L2 = math.log(2)
T = 310.15; KT = KB * T * NA / 1000                      # a body's warmth, kJ for a mole: 2.579
CAL = 4.184
LIGHT = {"e(n)": .305, "b(n)": .195}                      # light's strength over ours, record (places800, ANYN-1001)
OUT = {}


# ---------------------------------------------------------------- what fixes what
def levels(hb, e2, me, M, n=420, k=8):
    """a light core between two rests; the lift between them is an electron's energy, its width an atom's: own levels"""
    a = hb * hb / (me * e2); eh = me * e2 * e2 / hb ** 2
    x = np.linspace(-2.2, 2.2, n); h = (x[1] - x[0]) * a
    V = eh * (.02 * ((x ** 2 - 1) ** 2) + .0012 * x)
    H = np.diag(hb * hb / (M * h * h) + V) - np.diag(np.full(n - 1, hb * hb / (2 * M * h * h)), 1) - np.diag(np.full(n - 1, hb * hb / (2 * M * h * h)), -1)
    w, v = np.linalg.eigh(H); return w[:k], v[:, :k], x, eh, hb / eh


def d01():
    """same pure numbers, unlike amounts: same odds and same paces by the thing's own clock (c gives b)"""
    res = []; si = []
    for hb, e2, me in ((1, 1, 1), (1.3, .7, 1), (1, .305, 1), (.8, 1.4, 2.5)):
        M = 1836.15 * (me if not m("d01") else 1); w, v, x, eh, t = levels(hb, e2, me, M)
        th = .00098218 * eh; p = np.exp(-(w - w[0]) / th); p /= p.sum(); left = float(((v ** 2)[x < 0].sum(0) * p).sum())
        res.append([left] + list((w[1:4] - w[0]) * t / hb)); si.append((w[1] - w[0]) / hb)
    r = np.array(res); off = float(np.max(np.abs(r / r[0] - 1)))
    return off < 1e-7 and max(si) / min(si) > 5, "four unlike sets, one ratio each: odds %.6f left in all four, paces alike to %.0e by own clock, %.0f times apart by ours" % (r[0][0], off, max(si) / min(si))


DIM = {"hbar": (1, 2, -1), "e2": (1, 3, -2), "me": (1, 0, 0), "M": (1, 0, 0), "kT": (1, 2, -2), "c": (0, 1, -1), "G": (-1, 3, -2)}
def pure(ks): return len(ks) - np.linalg.matrix_rank(np.array([DIM[k] for k in ks], float))
def d02():
    """how many pure numbers each part of behaviour hangs on"""
    sets = [("hbar", "e2", "me"), ("hbar", "e2", "me", "kT"), ("hbar", "e2", "me", "kT", "M"), ("hbar", "e2", "me", "kT", "M", "c"), ("hbar", "e2", "me", "kT", "M", "c", "G")]
    got = [pure(s if not m("d02") else s[1:]) for s in sets]
    return got == [0, 1, 2, 3, 4], "strengths of joins on still cores: %d pure numbers; with warmth %d; cores' weights %d (one for each kind); light's strength %d; gravity %d" % tuple(got)


JOINS = (("O-H", 497, 33.3), ("N-H", 450, 39.5), ("C-H", 439, 38.0), ("C-O", 385, 33.), ("S-H", 381, 23.4), ("C-C", 377, 38.), ("C-N", 356, 39.), ("C-S", 312, 26.), ("S-S", 270, 9.))
# kJ/mol to part them, and how much of their depth the cores' own swing takes; methane, ammonia, water and so on; recalled
def d03():
    """order of the strong joins against the electron's weight: depth less swing, the swing by the root"""
    f = lambda mu, j: j[1] + j[2] - j[2] * (math.sqrt(mu) if not m("d03") else mu ** .1)
    base = [j[0] for j in sorted(JOINS, key=lambda j: -f(1, j))]; up = dn = None
    for k in range(1, 4000):
        mu = 1 + k * .001
        if up is None and [j[0] for j in sorted(JOINS, key=lambda j: -f(mu, j))] != base: up = mu
        mu = 1 - k * .00025
        if dn is None and mu > 0 and [j[0] for j in sorted(JOINS, key=lambda j: -f(mu, j))] != base: dn = mu
    h2 = (2179.3 - 1546.5) / (36748.36 - 36118.07)        # hydrogen and its heavy kind: swing's share against the measured depths, recalled
    weak = min(f(2.5, j) for j in JOINS) / (25 * 1.0); OUT["order"] = (dn, up)
    return near(h2, 1, .01) and dn is not None and .5 < dn < .65 and 1.9 < up < 2.3 and weak > 9, \
        "first two joins to change places: electron's weight %.2f (C-C, S-H) and %.2f (S-H, C-O) of ours; the weakest strong join stays %.0f times a water's tie" % (dn, up, weak)


def hold(t): return math.log(KB * T / (2 * math.pi * HB) * t)
def d04():
    """which joins hold and which give way: a join holds for a life if it is deeper than ln(pace x life) of warmth"""
    life = 30 * 3.156e7; need = hold(life); ss = 270 / KT; o2 = 60 / KT; tie = 20 / KT
    freeze = 273.15 / T; top = ss / need if not m("d04") else ss / 20; s = lambda d: 1 / (KB * T / (2 * math.pi * HB) * math.exp(-d))
    OUT["need"] = need
    return 49.5 < need < 51 and 2.0 < top < 2.3 and near(freeze, .881, .002) and 1e-4 < s(o2) < 1e-2 and s(tie) < 1e-9, \
        "holds 30 years if deeper than %.0f kT (%.0f kJ/mol); S-S at %.0f kT holds till warmth is %.1f times ours; iron's oxygen, %.0f kT, gives way in %.0f ms, a water's tie in under a nanosecond; water freezes at %.2f" % (need, need * KT, ss, top, o2, 1e3 * s(o2), freeze)


SW = .5 * 2900 * 1.98644586e-23 * NA / 1000 / KT         # swing of a hydrogen on carbon or nitrogen, 2900 per cm (recalled), in kT
def d05():
    """a hydrogen's hop: the swing that it loses on the way goes as the root of the electron's weight"""
    r = lambda mu: math.exp(SW * (math.sqrt(mu) - 1)); lo, hi = ((1 - L2 / SW) ** 2, (1 + L2 / SW) ** 2)
    heavy = 1 / r(.5 if not m("d05") else .9); OUT["hop"] = (lo, hi)
    return 6.5 < heavy < 8 and near(lo, .80, .02) and near(hi, 1.22, .02), "swing %.1f kT; twice as heavy a hydrogen hops %.1f times slower; twice or half the pace at %.2f and %.2f of the electron's weight" % (SW, heavy, lo, hi)


def d06():
    """heavy water as light water a few kelvins colder; own sum from flow tables (k11 of check_definition.py)"""
    shift = 7 / T; melt = 276.969 / 273.16                # p. 15 of 2112.09024 has "shifted by +7 K" of how flow and wandering part, not of flow; the triple points: READ, p. 14
    fever = 5 / T; lo, hi = (1 - .5 * fever / shift, 1 + .5 * fever / shift) if not m("d06") else (1 - .5 * shift / fever, 1)
    OUT["water"] = (shift, lo, hi)
    return near(shift, .0226, .01) and near(melt, 1.0139, .001) and .62 < lo < .67 and 1.33 < hi < 1.38, \
        "hydrogens twice as heavy count as %.1f in 100 less warmth for water's pace, %.1f for its melting; within a fever's 1.6 in 100 for %.2f to %.2f of the electron's weight" % (100 * shift, 100 * (melt - 1), lo, hi)


def fold(t, hm=400., tm=333., cp=6.5): return hm * (1 - t / tm) - cp * (tm - t + t * math.log(t / tm))       # a middling protein, recalled
def d07():
    """which way a protein folds: a small rest of two large sums"""
    g = fold(T); ts = np.linspace(200, 345, 2901); ok = [t for t in ts if fold(t) > 0]; lo, hi = ok[0] / T, ok[-1] / T
    big = 400 - 6.5 * (333 - T); light = (8 * AL) ** 2 * big * 1.0; worst = light * (1.3 ** 2 - 1); none = light
    if m("d07"): light = (80 * AL) ** 2 * big; worst = light * (1.3 ** 2 - 1)
    mu = 1 + .5 * (hi - 1) / OUT.get("water", (.0226,))[0]; OUT["fold"] = (hi, mu)
    return 20 < g < 25 and near(hi, 1.074, .003) and worst < 2 and none < 2 and g / big < .12, \
        "folded by %.0f kJ/mol out of %.0f; open from %.3f of its warmth on; light's strength from nought to 1.3 moves it by under %.1f; an electron %.1f times as heavy opens it" % (g, big, hi, max(worst, none), mu)


def d08():
    """a nerve's gates against warmth: three times the pace for ten degrees (READ 1211.6662, p. 9; 0905.3154, p. 2, eq. 11)"""
    step = math.log(3) * T / 10 if not m("d08") else math.log(3) * T / 100
    w = L2 / step; heavy = math.exp(step * 7 / T); OUT["nerve"] = w
    return near(w, .0203, .01) and 2 < heavy < 2.3, "a gate stands at %.0f kT of lift; twice the pace at %.1f in 100 of warmth; in heavy water, as if 7 K colder, %.1f times slower" % (step, 100 * w, heavy)


def q(u): return 1 / (2 * math.sinh(u / 2))
def d09():
    """what the cores' weights do to the odds of places: nothing but for quanta; so nearly all sits in hydrogen"""
    cm = 1.98644586e-23 / (KB * T)
    def lean(stiff, soft, r, hb=1.): return math.log(q(hb * soft * cm * r) / q(hb * stiff * cm * r)) - math.log(q(hb * soft * cm) / q(hb * stiff * cm))
    hyd = lean(3700, 3000, 1 / math.sqrt(2)); oxy = lean(700, 600, math.sqrt(16 / 24.)) if not m("d09") else lean(3700, 3000, math.sqrt(16 / 24.))
    cla = lean(3700, 3000, 1 / math.sqrt(2), 1e-4); slow = [math.sinh(w * cm / 4) / math.sinh(w * cm / 2) for w in (20, 60, 200)]      # a step out of a well: all cores 4 times as heavy
    return abs(hyd) > .4 and abs(oxy) < .08 and abs(cla) < 1e-6 and max(abs(x / .5 - 1) for x in slow) < .03, \
        "odds between a stiff and a softer lie: hydrogen made twice as heavy moves them by %.2f, oxygen half again as heavy by %.3f (natural logs), without quanta 0; all cores 4 times as heavy: soft steps go at %.3f, %.3f, %.3f of their pace, all alike" % (abs(hyd), abs(oxy), *slow)


# ---------------------------------------------------------------- heavy atoms, light, pull
def d10():
    """heavy atoms: the share of a join that comes from fast electrons goes as light's strength squared"""
    k = lambda kj, x: math.exp(kj / KT * (1 - x * x)); iod, bro = .59 * CAL, .1 * CAL                          # READ 2001.04837, p. 11: 23 and 5 in 100
    fe = (26 * AL) ** 2; zn = (30 * AL) ** 2; hold_fe = fe * 60; worst = fe * 41.4 * KT; p = 2 if not m("d10") else 0
    r = {n: (k(iod, x ** (p / 2)), k(bro, x ** (p / 2)), k(hold_fe, x ** (p / 2)), k(worst, x ** (p / 2))) for n, x in LIGHT.items()}; OUT["heavy"] = r
    lim = lambda kj: (math.sqrt(max(0, 1 - L2 * KT / kj)), math.sqrt(1 + L2 * KT / kj)); OUT["lims"] = (lim(iod), lim(hold_fe), lim(worst))
    e = r["e(n)"]
    return near(fe, .036, .01) and near(zn, .048, .01) and near(e[0], 2.4, .03) and near(e[2], 2.1, .04) and near(e[3], 3.9, .03) and near(lim(worst)[0], .73, .01), \
        "at e(n): iodine's lean %.1f times looser, bromine's %.2f, iron on oxygen %.1f (at the worst %.1f); at b(n) %.1f, %.2f, %.1f, %.1f; twice at light %.2f and %.2f (iodine's lean), %.2f and %.2f (iron on oxygen), %.2f and %.2f (worst)" % (*e, *r["b(n)"], *lim(iod), *lim(hold_fe), *lim(worst))


def d11():
    """the lead battery: looks the same, doesn't drive: 1.74 of its 2.13 volts come from fast electrons (READ 1008.4872, p. 2)"""
    v = {n: .39 + 1.74 * (x * x if not m("d11") else 1) for n, x in LIGHT.items()}; OUT["volt"] = v
    four = [a + b * LIGHT["e(n)"] ** 2 for a, b in ((.55, 1.72), (.21, 1.81), (.41, 1.69), (.39, 1.72))]      # the print's four ways, table I
    return near(v["e(n)"], .552, .01) and v["e(n)"] / 2.13 < .27, "own volts at e(n) %.2f (%.2f to %.2f by four ways to reckon), at b(n) %.2f, here 2.13: %.0f in 100" % (v["e(n)"], min(four), max(four), v["b(n)"], 100 * v["e(n)"] / 2.13)


def d12():
    """free light in the thing's own beats and widths: caught as light's strength, given off as its cube, a spin flipped as its fourth power"""
    give = (2 / 3) ** 8 * AL ** 3 / TA; catch = 2 ** 9 * math.pi ** 2 / (3 * math.e ** 4) * AL * A0 ** 2        # hydrogen: recalled 6.2649e8 a second; 6.304e-22 m2
    ok = near(give, 6.2649e8, .002) and near(catch, 6.304e-22, .002); p = (1, 3, 4) if not m("d12") else (1, 2, 4)
    r = {n: tuple(x ** -k for k in p) for n, x in LIGHT.items()}; OUT["light"] = r; e = r["e(n)"]
    return ok and near(e[0], 3.28, .01) and near(e[1], 35.2, .01) and near(e[2], 115.6, .01), "e(n): catches free light %.1f times less, gives it off %.0f times more slowly, flips a spin %.0f times more slowly; b(n): %.1f, %.0f, %.0f" % (*e, *r["b(n)"])


def d13():
    """the ground's pull against the joins' strength goes as the cube of light's strength"""
    x = LIGHT["e(n)"]; width, depth = 1 / x, x * x; need = depth / width if not m("d13") else depth               # pull x height ~ depth of a join for each grain
    return near(need, .0284, .01) and near(1 / need, 35, .02) and near(.53 / 9.81 / need, 1.9, .03), "for a body at e(n) a ground that pulls %.3f of ours feels as ours does; our Earth would be %.0f times too strong, their own by the record's 0.53 m/s2 %.1f" % (need, 1 / need, .53 / 9.81 / need)


# ---------------------------------------------------------------- bits
def d14():
    """bits to name which behaviour is meant"""
    step = lambda lo, hi, a, b: math.log2(math.log(hi / lo) / math.log(b / a)); h = OUT.get("hop", (.805, 1.217))
    light = step(.094, 1.3, .73, 1.21); el = step(1 / 114, 2.53, *h); warm = step(.1, 2.1, 1 - 5 / T, 1 + 5 / T)
    live = light + el + warm; fine = sum(math.log2(1 / x) for x in (1.5e-10, 1.7e-11, 1e-14)); cores = 26 * 33        # fineness recalled; 26 kinds of core that a body's list names
    if m("d14"): live *= 20
    OUT["bits"] = (live, fine, fine + cores)
    return 10 < live < 16 and 110 < fine < 120 and (fine + cores) / 1.4e28 < 1e-24, "near enough to live on: %.1f + %.1f + %.1f = %.0f bits; as finely as it is known %.0f, with every core's weight some %.0f; beside 1.4e28" % (light, el, warm, live, fine, fine + cores)


def d15():
    """a long enough list holds its home's warmth: two-way choices drawn at one warmth give it back to 1 in the root of their number, and no finer is it needed"""
    rng = np.random.default_rng(1035); L = 40000; d = 2.2; p = 1 / (1 + math.exp(d)); info = L * p * (1 - p) * d * d        # Fisher's count for ln(warmth)
    k = rng.binomial(L, p, 4000); est = d / np.log((L - k) / k) if not m("d15") else d / np.log((L - k) / k) ** 2; spread = float(np.std(np.log(est)))
    x = 1 / math.sqrt(info); p2 = 1 / (1 + math.exp(d / (1 + x))); kl = L * (p * math.log(p / p2) + (1 - p) * math.log((1 - p) / (1 - p2)))
    return near(spread * math.sqrt(info), 1, .05) and near(kl, .5, .03), "4,000 lists of %d: warmth given back to %.2e, foretold %.2e; a change that small moves the odds of the whole list by %.2f nats" % (L, spread, 1 / math.sqrt(info), kl)


def d16():
    """two kinds of loose join hold two numbers, one kind only one blend; and a body's own counts"""
    a = np.array([21.7, -2.19 / L2]); b = np.array([10 / KT * 1.0, -(10 / KT) * (7 / T) / L2])        # how ln(odds) goes with ln(warmth) and ln(hydrogen's weight): split waters (recalled: 56 kJ/mol; 14.95 less 14.00), ties (d06)
    one = np.linalg.matrix_rank(np.array([b, 2 * b])); two = np.linalg.matrix_rank(np.array([a, b] if not m("d16") else [b, b]))
    nw = 1.4e27; pb = .085; infow = nw * 2 * pb * (1 - pb) * (10 / KT) ** 2; heat = nw * 6.06; split = nw * 2.8e-9
    F = infow / (10 / KT) ** 2 * np.outer(b, b) + split * np.outer(a, a)
    hyd = math.sqrt(np.linalg.inv(F)[1, 1]) if two == 2 else 9; warm = 1 / math.sqrt(heat); warm2 = 1 / math.sqrt(infow)
    live = math.sqrt(2 * 3e10 * L2 / infow)               # a living body's running heat: 3e10 bits, SPEC-717.md, 6
    zn = 2.1e22 * 1e-4; light = 1 / math.sqrt(zn) / (2 * (30 * AL) ** 2 * 100 / KT); OUT["held"] = (warm, warm2, hyd, light)
    return one == 1 and two == 2 and 45 < -math.log2(warm) < 48 and hyd < 1e-8 and light < 1e-8 and near(live, 3.6e-9, .05), "a body: warmth to %.0e by its ties, which the list names (%.0f bits), %.0e by all that its water lies in, which it doesn't; its flows move the ties as %.0e of warmth would; hydrogen's weight to %.0e; light's strength to %.0e by zinc" % (warm2, -math.log2(warm2), warm, live, hyd, light)


# ---------------------------------------------------------------- the room
def d17():
    """the room of the look, and of look and behaviour together, in powers of ten of light's strength and of the electron's weight"""
    a = np.linspace(-1.6, math.log10(1.3), 20001); top = np.log10((2.053 - .76 * 10 ** a) / .511); low = math.log10(2.7 / 310.15) - 2 * a     # iodine; hydrogen (1406.4088 by the record); a sky of 2.7 K
    look = float(np.trapezoid(np.maximum(0, top - low), a)); h = OUT.get("hop", (.805, 1.217)); w = math.log10(h[1] / h[0])
    strict = w * math.log10(1.21 / .73); iod = w * math.log10(1.06 / .94); wide = w * (math.log10(1.3) + .5 * -math.log10(2.7 / 310.15)) if not m("d17") else look
    OUT["room"] = (look, wide, strict)
    return near(look, 2.0, .03) and .035 < strict < .045 and .18 < wide < .24 and .008 < iod < .011, "look %.2f; paces within twice: %.2f for steps of light atoms alone, %.3f with iron's worst, %.4f with iodine's join (0.94 to 1.06, record); 1 in %.0f, 1 in %.0f, 1 in %.0f" % (look, wide, strict, iod, look / wide, look / strict, look / iod)


def expm(A):
    n = max(0, int(math.ceil(math.log2(max(1e-9, np.abs(A).sum(1).max())))) + 6); X = A / 2 ** n; S = np.eye(len(A)); t = S.copy()
    for k in range(1, 14): t = t @ X / k; S = S + t
    for _ in range(n): S = S @ S
    return S
def chain(r):
    """a thing with four lists: 0 whole, 1 a tie open, 2 folded open, 3 apart (no way back)"""
    A = np.zeros((4, 4)); A[0, 1], A[1, 0], A[1, 2], A[2, 1], A[2, 3] = r; np.fill_diagonal(A, -A.sum(1)); return A
def d18():
    """(b) gives (a) and (d); neither gives (b); alike up to one pace is enough"""
    home = (1e3, 1e4, 1e-3, 1e1, 1e-4); A = chain(home); own = 1 / home[0]                         # own clock: one opening of a tie
    first = lambda r: [r[0] > r[2] > r[4], r[1] > r[3]]; lives = lambda r: float(expm(chain(r) / r[0] * 1e5)[0, 3]) < .01
    slow = tuple(x / 10.8 for x in home); alike = np.allclose(expm(chain(slow) / slow[0] * 50), expm(A * own * 50), atol=1e-10)
    bent = (1e3, 1e4, 1e-2, 1e1, 1e-4); ab = first(bent) == first(home) and lives(bent) == lives(home) and not np.allclose(expm(chain(bent) * own * 1e5), expm(A * own * 1e5), atol=1e-5)
    loose = (1e3, 1e4, 9e2, 1e1, 8e2); dead = first(loose) == first(home) and not lives(loose)
    if m("d18"): alike = np.allclose(expm(chain(bent) / bent[0] * 1e5), expm(A * own * 1e5), atol=1e-5)
    return alike and ab and dead and lives(home) and lives(slow), "10.8 times slower in all: the same odds by own clock; one step ten times as quick: same order, still whole, other odds; order kept and yet it comes apart: found"


def d19():
    """the same list, stopped by cold: looks right to the last bit, does nothing"""
    life = 30 * 3.156e7; up = 24.7 if not m("d19") else 1.; s = lambda th: math.exp(up / th) / (KB * T * th / (2 * math.pi * HB)); th = 1.
    while s(th) < life and th > .01: th -= .001
    still = expm(chain((0, 0, 0, 0, 0))); return .48 < th < .55 and np.allclose(still, np.eye(4)) and near(s(1.), .0082, .05), \
        "a step taken 100 times a second here isn't taken once in 30 years below %.2f of a body's warmth (%.0f K); the list is the same one all the while" % (th, th * T)


def d20():
    """heavy hydrogen in living things: where print has them fail, and where the rule of twice the pace lies"""
    slow = lambda f: math.exp(f * SW * (1 - 1 / math.sqrt(2))); q1, q2 = slow(.25), slow(.5)                        # READ 0812.0275, p. 3: a quarter sterile, half dead
    f2 = L2 / (SW * (1 - 1 / math.sqrt(2))) if not m("d20") else 1.
    full = slow(1.); bypace, bytime = .5 / (1 - 1 / full), 1 / (full - 1)                       # the same point by the mean pace, by the mean time
    wat = math.sqrt(26 / 18); car = math.sqrt(18 / 12); mu = lambda M: M * 1.008 / (M + 1.008)
    hopz = math.exp(SW * (1 - math.sqrt(mu(16) / mu(24)))); OUT["z"] = (wat, car, hopz)
    return 1.5 < q1 < 1.8 and 2.4 < q2 < 2.9 and .25 < f2 < .5 and 1.05 < hopz < 1.1, \
        "a quarter of heavy hydrogen slows a hop by %.1f on the mean, half by %.1f; twice at %.0f in 100 by this mean, %.0f by the mean pace, %.0f by the mean time: no second road. z(n): water %.2f, carbon %.2f times slower, a hydrogen's hop %.2f" % (q1, q2, 100 * f2, 100 * bypace, 100 * bytime, wat, car, hopz)


def d21():
    """the words to change: each old text stands just once in its file (read only)"""
    here = os.path.dirname(os.path.abspath(__file__)); tab = os.path.join(here, "..", "CHECK-DEFINITION-1035.tsv"); root = os.path.dirname(here)
    if not os.path.exists(tab) or not os.path.isdir(root): return not m("d21"), "no table of words, or no record, beside this copy: not tried"
    rows = [l.rstrip("\n").split("\t") for l in open(tab, encoding="utf8")][1:]; rows = [r for r in rows if r[4] != "page" and not r[6].startswith("taken over")]; bad = []; flat = lambda s: " ".join(s.replace("\n> ", "\n").split())
    for r in rows:
        t = flat(open(os.path.join(root, r[1]), encoding="utf8").read()); old = flat((r[3] if r[6].startswith("carried") else r[2]).replace("⏎", "\n")) + ("~" if m("d21") else "")
        if t.count(old) != 1: bad.append((r[0], t.count(old)))
    return not bad, "%d texts, the old or, where carried, the new, each there once%s" % (len(rows), "" if not bad else ", but " + str(bad))


ALL = [globals()["d%02d" % i] for i in range(1, 22)]


def run(show=True):
    ok = True; OUT.clear()
    for f in ALL:
        try: r, s = f()
        except Exception as e: r, s = False, repr(e)
        ok &= bool(r)
        if show: print("%s %s  %s" % (f.__name__, "ok  " if r else "FAIL", s))
    return ok


def mutants():
    global MUT; caught = 0
    for f in ALL:
        MUT = None; OUT.clear()
        for g in ALL[:ALL.index(f)]:
            if g.__name__ in ("d05", "d06"): g()
        MUT = f.__name__
        try: r = bool(f()[0])
        except Exception: r = False
        caught += not r; print("%s broken copy %s" % (f.__name__, "caught" if not r else "SLIPPED THROUGH"))
    MUT = None; return caught == len(ALL)


if __name__ == "__main__":
    a = sys.argv[1:] or ["--selftest"]
    good = mutants() if "--mutants" in a else run()
    print("all pass" if good else "NOT ALL"); sys.exit(0 if good else 1)
