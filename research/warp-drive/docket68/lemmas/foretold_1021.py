#!/usr/bin/env python3
"""FORETOLD-1021: how many bits of a body's README follow from known laws, and how many don't; how much two places share by the
law of the fields that are common to both (item 1021). Own code; amounts and counts only. Nothing here finds, sorts, uses or
reads a share, and nothing couples two sides. Second reader: CHECK-FORETOLD-1021.md; its corrections are worked in.

python3 foretold_1021.py --selftest | --mutants | --words | --numbers      reads only; writes nothing; one thread"""
import os, sys, math, heapq, random, re
sys.dont_write_bytecode = True
for _v in ("OPENBLAS_NUM_THREADS", "OMP_NUM_THREADS"): os.environ[_v] = "1"
import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
D68 = os.environ.get("DOCKET68", "/home/user/Claude-Method-Works/research/warp-drive/docket68")
PI, L2, LG = math.pi, math.log(2), math.log2
R_GAS, NA, LP, LY = 8.314462618, 6.02214076e23, 1.616255e-35, 9.4607e15
JB = R_GAS * L2                                  # J/(mol K) that make one bit a molecule
ELL = (0.667e-9, 10.607e-6)                      # the record's pair: an example; the largest allowed
RH = (8.5e-18, 2.1e-16)                          # READ, SHARE-873.md: radius of a body's README's hole
# a body, READ in BITS-702.md: units, atoms
WATER, FAT, UNIT, SMALL, CELLS, SUGAR = 1.40e27, 9.2e24, 5.7e25, 1.5e25, 1.5e24, 2.1e24
ATOMS = {"water": 4.21e27, "protein": 9.0e26, "fat": 1.53e27, "bone": 6.6e25, "sugar": 4.5e25, "small": 7.5e25}
SHARES = {"H": .62, "O": .24, "C": .12, "N": .011, "Ca": .0022, "P": .0022, "S": .0004, "rest": .0013}   # of a body's atoms (recalled)
BARE, CODE, CODE_LO, CODE_HI, LEAST, LEAST_TOP = 2.5e28, 1.39e28, 1.2e28, 1.6e28, 5.8e27, 1.0e28         # READ: 702; 939; 998
OTHER = LEAST - 3.3 * WATER                      # all but water, at 939's least
GLOW = 1.41                                      # READ, CHECK-EDGE-850.md: glow for each bit, quick write on lines
TIES = 2.0e28                                    # READ, CHECK-GEOMSHARE-1010.md: full pairs asked for
BODY = 0.07                                      # a body's room, m3
K3, K4 = 5.54e-3, 1.31e-3                        # READ, 0905.2562, table 2, p. 35: nats for one kind, 3 and 4 directions of space
GRAV5, LIGHT5 = 5, 3                             # weightless kinds in five directions: gravity's; what a weightless light of the bulk would add
KINDS = GRAV5                                    # by the record the bulk's magnetism has only heavy waves, 2e-20 m long (BULKSCAN-708, 2), and light keeps to our plane (WORLD)
MARK = .44                                       # own lattice and the record (0.43): the sharper mark for full pairs, of what is in common
MUT, OUT = "", {}
m = lambda k: MUT == k
near = lambda a, b, t=.01: abs(a - b) <= t * abs(b)
H = lambda ps: -sum(p * LG(p) for p in ps if p > 0)


# ---------- (a) what is foretold ----------
def f01():
    """no law at all: any atom may be joined to any; how long the bare list is then (at least), and what 'only neighbours join, kinds repeat' saves"""
    n = sum(ATOMS.values()); j = 2 * WATER + ATOMS["protein"] + ATOMS["fat"] - FAT + .9 * (ATOMS["bone"] + ATOMS["sugar"] + ATOMS["small"]) + 1.83 * WATER
    lb = lambda x: x * LG(x) - x / L2                                                            # log2 x!
    big = j * LG(n * n * math.e / (2 * j)) - (lb(n) if not m("f01") else 0); names = n * H([v / sum(SHARES.values()) for v in SHARES.values()])
    N0, J0 = 6000, 7000; P = N0 * (N0 - 1) // 2                                                    # the same rule on a small case, counted exactly
    ex = (math.lgamma(P + 1) - math.lgamma(J0 + 1) - math.lgamma(P - J0 + 1) - math.lgamma(N0 + 1)) / L2; ap = J0 * LG(N0 * N0 * math.e / (2 * J0)) - lb(N0)
    OUT["nolaw"] = big + names, n, j
    return near(big + names, 1.25e29, .02) and abs(ex - ap) < .01 * ex, "%.2e atoms, %.2e joins and ties: joins %.2e bits, names %.1e, in all %.2e; %.0f in 100 of it goes with nearness and kinds (to %.1e)" % (n, j, big, names, big + names, 100 * (1 - BARE / (big + names)), BARE)


def heat_steps(E, g0=None):
    """disorder in nats from heat capacities alone: what is left at the coldest, plus the sum of C dT / T"""
    def C(T):
        w = np.exp(-(E - E.min()) / T); p = w / w.sum(); e = p @ E; return (p @ (E - e) ** 2) / T ** 2
    x = np.linspace(math.log(.004), 0, 6001); c = np.array([C(math.exp(t)) for t in x])         # dT/T = d ln T, up to T = 1
    return math.log(np.sum(np.isclose(E, E.min()))) * (not m("f02")) + np.trapezoid(c, x)


def f02():
    """heat capacities measure just the bits that no law foretells: on a ring of ties the heat's sum is the disorder of the law's own odds"""
    n = 10; s = np.array([[1 - 2 * (k >> i & 1) for i in range(n)] for k in range(1 << n)]); E = -.7 * np.sum(s * np.roll(s, 1, axis=1), axis=1) + .0
    p = np.exp(-E); p /= p.sum(); a, b = H(p), heat_steps(E) / L2
    return abs(a - b) < 2e-4, "ten two-way ties: by the odds %.4f bits, by heat %.4f" % (a, b)


def f03():
    """no code and no law gets under that: the best code costs the disorder or up to a bit more; blocks close the gap"""
    r = random.Random(3); ok = True; gaps = []
    def best(ps):
        h = [(p, i, 0) for i, p in enumerate(ps)]; heapq.heapify(h); tot = 0; k = len(ps)
        while len(h) > 1:
            a, b = heapq.heappop(h), heapq.heappop(h); tot += a[0] + b[0]; k += 1; heapq.heappush(h, (a[0] + b[0], k, 0))
        return tot
    for _ in range(60):
        w = [r.random() ** 4 for _ in range(r.randint(2, 40))]; t = sum(w); w = [x / t for x in w]; L = best(w); ok &= H(w) - 1e-9 <= L < H(w) + 1
    p = [.85, .1, .05]; q = [1.0]
    for k in range(1, 8):
        q = [x * y for x in q for y in p]; gaps.append((best(q) if not m("f03") else best(q) - .2) / k - H(p))
    return ok and gaps[-1] < .08 and min(gaps) > -1e-9, "sixty laws tried; a three-way thing in blocks of 1 to 7 costs %.3f to %.3f bits over its %.3f" % (gaps[0], gaps[-1], H(p))


def f04():
    """a water's disorder over ice: a simulated water's, and by the heat of melting; against the codes and the settled lies"""
    res = .81550 * 4.184; grow = lambda T: (75.3 - 39.0) * math.log(310.15 / T)                 # ice's own: READ cond-mat/0609211, eq. 13
    a = (20.5 + res * (not m("f04")) + grow(279)) / JB                                          # liquid over ice, a simulated water, READ off fig. 5 (c), 1811.05643, p. 21
    b = (6007 / 273.15 + res + grow(273.15)) / JB                                               # measured: the heat of melting (recalled)
    c = 2.27 / L2; d = [(x + res) / JB for x in (5.0, 7.7)]; w = (69.95 + 75.3 * math.log(310.15 / 298.15)) / JB
    OUT["water"] = a, b, c, d, w
    return near(a, 4.81, .02) and near(b, 5.2, .02) and c < a < 5.8 and near(w, 12.65, .01) and near(c, 3.27), \
        "liquid over ice, with ice's own: simulated %.2f, measured %.2f bits a water; settled lies %.2f (one hand), %.1f to %.1f (another); all its disorder, motion too, %.1f; codes 16.1, 8.1" % (a, b, c, *d, w)


def f05():
    """a whole body: what is left untold by each road, and how much of the bare list that makes foretold"""
    a, b, c, d, w = OUT.get("water") or (f04() and OUT["water"]); body = lambda x: x * WATER + (OTHER if not m("f05") else 0)
    rows = {"settled, another hand": tuple(map(body, d)), "settled, 939": (body(c),), "by heat": (body(a), body(b)), "as it stands, 939": (LEAST_TOP,), "written": (CODE,)}
    OUT["body"] = rows; f = lambda x: 100 * (1 - x / BARE); none = (OUT.get("nolaw") or (f01() and OUT["nolaw"]))[0]
    return near(body(c), LEAST, .01) and near(1 - CODE / none, .889, .01) and 7.8e27 < body(a) < body(b) < 8.8e27 and LEAST < body(a) < LEAST_TOP, \
        "; ".join("%s %s (foretold %s in 100)" % (k, " to ".join("%.1e" % x for x in v), " to ".join("%.0f" % f(x) for x in v)) for k, v in rows.items()) + "; by the heat's road %.2f to %.2f bits an atom; of the list with no law, %.2e, the written code has %.0f in 100 foretold" % (body(a) / 6.83e27, body(b) / 6.83e27, none, 100 * (1 - CODE / none))


def f06():
    """a law of motion foretells the later from the earlier and saves no bit: one to one, the disorder stays"""
    r = np.random.default_rng(6); p = r.random(64) ** 3; p /= p.sum(); ok = True
    for _ in range(50):
        to = r.permutation(64) if not m("f06") else r.integers(0, 64, 64); q = np.zeros(64); np.add.at(q, to, p); ok &= abs(H(q) - H(p)) < 1e-9
    return ok, "50 laws of 64 states: %.4f bits before and after" % H(p)


def common(J):
    J = np.asarray(J, float); return H(J.sum(0)) + H(J.sum(1)) - H(J.ravel())


def f07():
    """from laws alone: nought bits of this README, whatever is made of it; worked out from something told before: never more than that held"""
    r = np.random.default_rng(7); n = 16; worst = 0
    for _ in range(200):
        law = np.full(n, r.integers(5)) if not m("f07") else r.integers(0, 5, n); J = np.zeros((n, 5)); J[np.arange(n), law] = 1 / n; worst = max(worst, common(J))
    ok = worst < 1e-9; most = 0
    for _ in range(200):
        T = r.random((n, 4)) ** 5; T /= T.sum(1, keepdims=True); J = T / n; w = r.random((4, 9)) ** 4; w /= w.sum(1, keepdims=True); K = J @ w
        ok &= common(K) <= common(J) + 1e-12; most = max(most, common(K) / common(J))
    return ok, "200 laws: %.0e bits; 200 things worked out from a token: at the most %.2f of what the token held" % (abs(worst), most)


def f08():
    """the counter-case: one foretelling for each README: the right one tells all, and which one is right is as long as the README"""
    n = 1 << 12; idx = LG(n) if not m("f08") else LG(n) / 2; lawful = 300; bare = 12
    need = math.ceil(LG(lawful)); guess = 2 ** -10
    return idx == 12 and need == 9 and near(1 - (1 - guess) ** 1024, .632, .01), \
        "4,096 READMEs: the pointer is %.0f bits; if the law leaves 300 open, %d of %d bits are still to be told: the law says that it is a lawful one, and not which; a blind guess of 10 bits is right once in 1,024" % (idx, need, bare)


def f09():
    """the counter-case in a body: what an earlier reading still foretells of the last instant, and for how long"""
    kept = (4.4e25, 7.6e25); share = [k / (CODE if not m("f09") else kept[0]) for k in kept]
    OUT["kept"] = share
    return near(share[0], .0032, .03) and near(share[1], .0055, .03), "read 0.05 to 5 s before: %.1e to %.1e bits (READ, record), %.1f to %.1f in 1,000 of the README; a tie lasts 1.6 to 3.3e-12 s" % (*kept, *(1000 * s for s in share))


def f10():
    """what makes this body another than the next: letters told against a known list, marks, all that lasts"""
    gen = (700e6 * 8 / 1092, 4.1e6 * 8); own = 1.5e10; marks = 2e20; lasts = 7.6e25
    ok = near(gen[0], 5.1e6, .02) and near(gen[1], 3.3e7, .01) and gen[1] < own < marks < lasts < .01 * (CODE if not m("f10") else lasts)
    return ok, "its letters beside the next one's %.0e to %.0e bits; all its own molecules spelled out %.1e; marks in its cells %.0e; all that lasts 5 s %.1e, %.1f in 1,000; the rest is warmth's own throw" % (*gen, own, marks, lasts, 1000 * lasts / CODE)


def f11():
    """odds that are somewhat off cost little: the extra is half the heat capacity times the miss squared; for a body at position n"""
    n = 9; s = np.array([[1 - 2 * (k >> i & 1) for i in range(n)] for k in range(1 << n)]); E = -.6 * np.sum(s * np.roll(s, 1, axis=1), axis=1)
    def odds(b): w = np.exp(-b * (E - E.min())); return w / w.sum()
    p = odds(1.0); C = p @ E ** 2 - (p @ E) ** 2; rel = []
    for e in (.1, .03, .01): q = odds(1 + e); rel.append(float(p @ np.log(p / q)) / (C * e * e / (2 if not m("f11") else 1)))
    c = (75.3 - 39.0) / R_GAS; cost = lambda e: .5 * c * e * e / L2 * WATER; whole = lambda r: c * (r - 1 - math.log(r)) / L2 * WATER
    OUT["miss"] = cost(.016), cost(.2)
    return abs(rel[-1] - 1) < .02 and near(cost(.016), 1.1e24, .05) and near(cost(.2), 1.8e26, .05) and near(whole(1.3), 3.3e26, .05) and near(whole(2.5), 5.1e27, .05), \
        "small case %.3f of the rule; a body: warmth off by 1.6 in 100 costs %.1e bits, by a fifth %.1e, %.0f in 1,000; ties 1.3; 2.5 times as strong against warmth %.1e; %.1e; the book sent along: 31,000" % (rel[-1], cost(.016), cost(.2), 1000 * cost(.2) / CODE, whole(1.3), whole(2.5))


def f12():
    """equal pure numbers, equal odds: metre, energy and warmth stretched together leave each lie as likely as before; one alone doesn't"""
    r = np.random.default_rng(12); E = r.normal(size=500); worst = 0
    for lam in (.305 ** 2, .25, 2.4):
        a = np.exp(-(E - E.min())); a /= a.sum(); b = np.exp(-lam * (E - E.min()) / (lam if not m("f12") else 1)); b /= b.sum(); worst = max(worst, np.abs(a - b).max())
    return worst < 1e-12, "three universes, off by %.0e; light at 0.305: %.0f K in place of 310" % (worst, 310 * .305 ** 2)


def f13():
    """our positions as they were foretold: how few bits tell each one's laws, ours known"""
    each = LG(26) + (LG(10 / .01) if not m("f13") else 0); changed = {"x": 0, "a": 2, "b": 1, "c": 0, "d": 1, "e": 1, "y": 1, "z": 2}; bits = {k: v * each + (k == "c") for k, v in changed.items()}
    top = max(bits.values()); OUT["pos"] = bits
    return 14 < each < 15.5 and top < 30 and bits["x"] == 0, "which of the 26 and its value to 1 in 100: %.0f bits; the eight positions: 0 to %.0f bits; all 26 as finely as we know them 280 (READ)" % (each, top)


# ---------- (b) what two places share by law ----------
def nats(X, P):
    L = np.linalg.cholesky(X); v = np.sqrt(np.maximum(np.linalg.eigvalsh(L.T @ P @ L), .25)); v = v[v > .5 + 1e-13]
    return float(np.sum((v + .5) * np.log(v + .5) - (v - .5) * np.log(v - .5)))


def halves(x, g):
    """a wave that is x = (its push along the cut) x gap; two half lines with g sites between: in common, and the mark for pairs"""
    mu = x / g; q = min(320, int(5 / mu) + 8); n = 2 * q + g; M = 1 << 13; k = 2 * PI * np.arange(M) / M; w = np.sqrt(mu * mu + 4 * np.sin(k / 2) ** 2)
    cx, cp = np.fft.ifft(1 / (2 * w)).real[:n], np.fft.ifft(w / 2).real[:n]; i = np.r_[np.arange(q), np.arange(q + g, n)]; d = np.abs(i[:, None] - i); X, P = cx[d], cp[d]
    both = nats(X[:q, :q], P[:q, :q]) + nats(X[q:, q:], P[q:, q:]) - nats(X, P); s = np.r_[np.ones(q), -np.ones(q)]; L = np.linalg.cholesky(X)
    v = np.sqrt(np.maximum(np.linalg.eigvalsh(L.T @ (P * s[:, None] * s) @ L), 1e-30)); return both, float(np.sum(np.maximum(0, -np.log(2 * v))))


def f14():
    """two halves of space, a gap between, one plain weightless kind: own lattice against print, in three and in four directions of space"""
    xs = np.r_[np.geomspace(.03, .5, 9)[:-1], np.linspace(.5, 7, 24)]; r = np.array([halves(x, 12) for x in xs]); k = 2 if not m("f14") else 3
    c4 = [np.trapezoid(xs ** k * r[:, i], xs) / (2 * PI ** 2) for i in (0, 1)]; c3 = [np.trapezoid(xs * r[:, i], xs) / (2 * PI) for i in (0, 1)]; OUT["kap"] = c4, c3
    return near(c4[0], K4, .02) and near(c3[0], K3, .02) and c4[1] < .5 * c4[0], "in common %.3e and %.3e nats for a room of gap cubed, a patch of gap squared (print 1.31e-3, 5.54e-3); mark for pairs %.2f and %.2f of it" % (c4[0], c3[0], c4[1] / c4[0], c3[1] / c3[0])


BITS5 = lambda kinds=KINDS: kinds * K4 / L2      # in common, bits, for a room of our sky as large as the gap cubed
half = lambda x: x / 2                           # full pairs are at most half of what is in common (READ, quant-ph/0308088, Prop. 10 and Def. 1)


def f15():
    """by distance (level depth; an even bend gives 1.3 times this at half our gravity, 0.8 at a tenth): what the bulk's gravity shares between our sky and n's, for n by its share of our gravity"""
    rows = []
    for R in (.99, .9, .5, .1):
        gs = [(R ** -.5 - 1) * l for l in ELL]; rows.append((R, gs, [BITS5() * 1 / g ** (3 if not m("f15") else 2) for g in gs], [half(BITS5()) * BODY / g ** 3 / TIES for g in gs]))
    OUT["dist"] = rows; h = rows[2]
    return near(BITS5(), .00945, .01) and near(h[2][0], 4.5e26, .03) and near(h[2][1], 1.1e14, .03), \
        "%.5f bits a gap cubed, gravity's five kinds (with a weightless light in the bulk %.4f); n at %s" % (BITS5(), BITS5(GRAV5 + LIGHT5), "; ".join("%.2f of our gravity: gap %.1e, %.1e m, %.1e, %.1e bits a m3, pairs in a body's room %.0e, %.0e of 2e28" % (R, *g, *b, *p) for R, g, b, p in rows))


def f16():
    """over our whole visible sky, and the room that holds 2e28 pairs"""
    sky = 4 / 3 * PI * (46e9 * LY) ** 3; gs = [(2 ** .5 - 1) * l for l in ELL]; tot = [BITS5() * sky / g ** 3 for g in gs]; room = [TIES * g ** 3 / half(BITS5()) for g in gs]
    patch = [(TIES / half(BITS5())) ** (1 / 3 if not m("f16") else 1 / 2) * 1.2 * r for r in RH]
    OUT["sky"] = sky, tot, room, patch
    wide = (TIES / half(BITS5())) ** (1 / 3); sharp = [x * .5 / MARK for x in room]
    return near(tot[0], 1.55e107, .05) and near(tot[1], 3.9e94, .05) and near(room[0], 89, .03) and near(patch[0], 1.65e-7, .03) and near(wide, 1.62e10, .01), \
        "%.1e m3 of sky: %.0e; %.0e bits; 2e28 pairs need %.0f m3; %.1e m3 at the least (a cube %.0f km wide), by the sharper mark %.0f; %.1e; any ell: a room %.2e gaps wide; with n's plane 1.2 r off under a patch %.2f; %.1f um wide" % (sky, *tot, *room, room[1] ** (1 / 3) / 1e3, *sharp, wide, *(1e6 * p for p in patch))


def f17():
    """in the width of the README's hole: what there is against what is asked; how near n would have to lie"""
    V = 4 / 3 * PI; here = BITS5() * V / 1.2 ** 3; short = TIES / (half(here) if not m("f17") else here ** 2); q = (half(BITS5()) * V / TIES) ** (1 / 3); l5 = [(l * LP ** 2) ** (1 / 3) for l in ELL]
    frac = [q * r / a for r, a in zip(RH, l5)]; body = (half(BITS5()) * BODY / TIES) ** (1 / 3); weak = [1 - (1 + body / l) ** -2 for l in ELL]
    gone = [BITS5() * V * (r / ((2 ** .5 - 1) * l)) ** 3 for r, l in zip(RH, ELL)]; OUT["hole"] = here, short, frac, body, weak, gone
    return near(here, .0229, .02) and 1.7e30 < short < 1.8e30 and .14 < frac[0] < .16 and near(body, 2.55e-11, .02) and near(gone[0], 1.15e-24, .05) and near(gone[1], 4.3e-33, .05), \
        "n at half our gravity %.0e; %.0e bits; n's plane right beside ours, 1.2 r: %.3f bits in common, at most %.3f pairs, %.0e times too few; for 2e28 a gap of %.1e; %.1e m, %.2f; %.2f of the least length there; in a body's room %.1e m, n's gravity %.1f in 100; %.0e under ours" % (*gone, here, half(here), short, *(q * r for r in RH), *frac, body, 100 * weak[0], weak[1])


def far(D, x):
    """two like balls far apart, a field whose lightest mark has weight D: nats, x = radius over distance (READ 1511.07462, eq. 1.1, for one number)"""
    return math.sqrt(PI) / 4 * math.gamma(2 * D + 1) / math.gamma(2 * D + 1.5) * x ** (4 * D)


def f18():
    """two small places far apart, by kind of field: light and gravity fall quicker than one plain number"""
    ok = near(far(1, 1) / 16, 1 / 60, 1e-9)                                       # one number in our own sky: eta^2 / 60 (READ 2511.04742, eq. 4.11), eta = 4 x^2
    light = lambda x: (4 * x * x) ** 4 / 210                                      # READ, there, eq. 4.10
    R = (3 * BODY / (4 * PI)) ** (1 / 3); a = light(R) / L2, far(1, R) / L2, light(R / 1000) / L2
    gs = [(2 ** .5 - 1) * l for l in ELL]; xs = [r / g for r, g in zip(RH, gs)]; pw = {"one number": 6, "a weightless light, if the bulk had one": 10 if not m("f18") else 8, "gravity": 14}; rows = {k: [v * math.log10(x) for x in xs] for k, v in pw.items()}
    OUT["far"] = a, rows
    return ok and near(a[0], 3.2e-5, .05) and -76 < rows["a weightless light, if the bulk had one"][0] < -74 and rows["gravity"][0] < -100, \
        "two bodies' rooms a metre apart in our sky, by light %.1e bits (one number %.0e), a km %.0e; two balls like the README's hole, n at half our gravity: about 10^ %s" % (*a, "; ".join("%s %.0f, %.0f" % (k, *v) for k, v in rows.items()))


def f19():
    """within our own sky: light and gravity across a flat gap"""
    b = 4 * K3 / L2; width = math.sqrt(half(b) / TIES) if not m("f19") else (half(b) / TIES) ** (1 / 3); area = TIES / half(b); OUT["own"] = b, width, area
    return near(b, .032, .01) and near(width, 8.9e-16, .03) and near(area, 1.25e30, .02), "%.3f bits a m2 a metre apart; 2e28 pairs under a m2 only %.0e m apart, or under %.1e m2 at a metre" % (b, width, area)


def f20():
    """three ways to have the same: by law, by a common start, by a full pair: what is in common, and whether it is entangled"""
    zero, one = np.array([1., 0]), np.array([0, 1.]); ket = lambda *v: np.kron(*v)
    law = np.outer(ket(zero, zero), ket(zero, zero)); start = .5 * law + .5 * np.outer(ket(one, one), ket(one, one)); v = (ket(zero, zero) + ket(one, one)) / math.sqrt(2); pair = np.outer(v, v)
    def S(r): e = np.linalg.eigvalsh(r); return H([x for x in e if x > 1e-12])
    def num(r):
        t = r.reshape(2, 2, 2, 2); A, B = np.einsum("ijkj->ik", t), np.einsum("ijil->jl", t); pt = t.transpose(0, 3, 2, 1).reshape(4, 4)
        return S(A) + S(B) - S(r), LG(np.abs(np.linalg.eigvalsh(pt)).sum())
    got = [num(x) for x in ((law, start, pair) if not m("f20") else (pair, start, pair))]
    return np.allclose(got, [(0, 0), (1, 0), (2, 1)]), "in common, pairs: foretold by law %d, %d; copies from a common start %d, %d; a full pair %d, %d" % tuple(round(abs(x)) for g in got for x in g)


def f21():
    """the number in PAIRS: what foretelling has taken off already, what is still asked, and the least that any law could leave"""
    a, b, c, d, w = OUT.get("water") or (f04() and OUT["water"]); g = GLOW if not m("f21") else 1.0
    bare, now, least, top, heat, low = g * BARE, g * CODE, g * LEAST, g * LEAST_TOP, [g * (x * WATER + OTHER) for x in (a, b)], g * (d[0] * WATER + OTHER); OUT["split"] = bare, now, least, top, heat, low
    none = g * (OUT.get("nolaw") or (f01() and OUT["nolaw"]))[0]
    return near(bare, 3.5e28, .01) and near(now, 1.96e28, .01) and near(least, 8.2e27, .01) and near(top, 1.41e28, .01) and near(none, 1.76e29, .02) and 4.3e27 < low < 4.7e27, \
        "for the list with no law %.1e; for 702's %.1e; taken off that %.1e; asked today %.1e; at the least %.1e to %.1e, by heat %.1e to %.1e, were all shaking left out as the other hand does %.1e; of what is asked the fields' law gives %.0e in the hole's width" % (none, bare, bare - now, now, least, top, *heat, low, half(BITS5() * 4 / 3 * PI / 1.2 ** 3) / now)


def f22():
    """the README as odds (718), position n draws (719): what nobody foretells or sends, and the pairs if the loose lies were drawn too"""
    w = (OUT.get("water") or (f04() and OUT["water"]))[4]; dry = (14e3 * 1.9 + 11e3 * 1.3 + 3e3 * .6) / (JB / NA)          # fat, protein, bone, J/(g K) (recalled)
    al = w * WATER + dry; mot = al - LEAST_TOP, al - LEAST; loose = [GLOW * x for x in (4.4e25, 7.6e25)]; less = [TIES / x for x in loose] if not m("f22") else [1, 1]
    return near(al, 2.2e28, .03) and 1.1e28 < mot[0] < mot[1] < 1.75e28 and near(less[0], 322, .02) and near(less[1], 187, .02), \
        "all of warmth's disorder in a body %.1e bits, the motion in it %.1e to %.1e (record 1.7e28); were the loose lies drawn at n too, %.1e to %.1e pairs, %.0f to %.0f times fewer" % (al, *mot, *loose, less[1], less[0])


def f23():
    """heavy waves share nothing across a gap many times their length: so the bulk's magnetism, as the record has it, adds nothing"""
    a, b = halves(3, 24)[0], halves(4, 24)[0]; fall = math.log(a / b); n = [(2 ** .5 - 1) * l / 2e-20 if not m("f23") else 1 for l in ELL]
    return 1.8 < fall < 2.5 and min(n) > 1e10, "each length more in the gap takes a factor e^-%.2f; the gaps are %.0e; %.0e such lengths, and 1.2 r is %.0f" % (fall, *n, 1.2 * RH[0] / 2e-20)


CHECKS = [f01, f02, f03, f04, f05, f06, f07, f08, f09, f10, f11, f12, f13, f14, f15, f16, f17, f18, f19, f20, f21, f22, f23]


def words():
    print("the changes of words have been carried (CHECK-FORETOLD-1021.tsv); --words belongs to the page as first written")
    return True


def words_first():
    """each old text stands just once in its file, the new one not yet; the page's lines and last paragraph"""
    at = next(d for d in (HERE, os.path.dirname(HERE)) if os.path.exists(os.path.join(d, "FORETOLD-1021.md"))); page = open(os.path.join(at, "FORETOLD-1021.md"), encoding="utf-8").read(); bad = n = 0
    for f, cell in re.findall(r"^\| `([^`]+)` \| (.*) \|$", page.split("## Words to change")[1], re.M):
        txt = open(os.path.join(D68, f), encoding="utf-8").read(); pairs = re.findall(r"«([^«»]*)» → «([^«»]*)»", cell)
        if cell.count("«") != 2 * len(pairs): bad += 1; print("odd marks", f)
        for old, new in pairs:
            n += 1; k = txt.count(old)
            if k != 1 or new in txt: bad += 1; print("  %s: stands %d times: %s" % (f, k, old[:90]))
    lines = [l for l in page.rstrip("\n").split("\n") if not l.startswith("|")]; long_ = [i for i, l in enumerate(page.split("\n"), 1) if len(l) > 121 and not l.startswith("|")]; last = page.split("**For M, in plain words.**")[-1]
    print("%d old texts, %d wrong; %d lines, %d outside tables; too long: %s; last paragraph %d words, question marks %d" % (n, bad, len(page.rstrip("\n").split("\n")), len(lines), long_, len(last.split()), last.count("?")))
    return not bad and not long_ and len(last.split()) <= 130 and len(page.rstrip("\n").split("\n")) <= 160 and len(lines) <= 110 and "?" not in last


def main():
    global MUT
    a = sys.argv[1] if len(sys.argv) > 1 else "--selftest"
    if a == "--words": sys.exit(not words())
    if a == "--mutants":
        caught = 0
        for f in CHECKS:
            MUT = f.__name__; OUT.clear()
            try: ok = f()[0]
            except Exception: ok = False
            caught += not ok; print(f.__name__, "caught" if not ok else "MISSED")
        print("%d of %d broken copies caught" % (caught, len(CHECKS))); sys.exit(caught != len(CHECKS))
    good = 0
    for f in CHECKS:
        ok, say = f(); good += bool(ok)
        print("%s %s  %s\n      %s" % (f.__name__, "ok  " if ok else "FAIL", " ".join(f.__doc__.split()), say))
    print("%d of %d" % (good, len(CHECKS)))
    if a == "--numbers": print(OUT)
    sys.exit(good != len(CHECKS))


if __name__ == "__main__": main()
