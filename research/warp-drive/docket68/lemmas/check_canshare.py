#!/usr/bin/env python3
"""Second reader's own code for CANSHARE-1030 (item 1030): amounts, counts and logic only. Nothing is taken from the page's program.
Units: a hole with room for just N bits has room, radius and weight 1. Lanes: charges that run along the hole's magnetic lines.
Free waves: every known kind of wave that no line leads; light proper (electromagnetic waves) is 2 kinds of some 107.
exact: k01 to k05, k07, k08, k14, k15   run: k06, k08   computed: k09 to k12   estimate: k13
python3.11 -B check_canshare.py --selftest | --mutants | --lean | --words"""
import math, os, random, re, subprocess, sys, tempfile
from fractions import Fraction as F
for v in ("OPENBLAS_NUM_THREADS", "OMP_NUM_THREADS"): os.environ.setdefault(v, "1")
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__)); UP = os.path.join(HERE, "..")
D68 = os.environ.get("DOCKET68") or ("/home/user/Claude-Method-Works/research/warp-drive/docket68" if not os.path.exists(os.path.join(UP, "STATEMENT-998.md")) else UP)
LEAN = "/root/sci/bin/lean/lean"; L2, PI = math.log(2), math.pi
near = lambda a, b, t=.01: abs(a - b) <= t * max(abs(a), abs(b), 1e-300)


# ---------------------------------------------------------------- small whole states, by full matrices
def haar(n, r):
    q, t = np.linalg.qr(r.normal(size=(n, n)) + 1j * r.normal(size=(n, n))); return q * (np.diag(t) / abs(np.diag(t)))


def dis(rho):
    w = np.linalg.eigvalsh(rho); w = w[w > 1e-13]; return float(-(w * np.log2(w)).sum())


def books(states, dims, keep):
    """told by the kept parts, and the mean disorder of the rest given the README; states: one pure state a README"""
    mean, given, out = 0, 0, 0
    for psi in states:
        t = np.moveaxis(psi.reshape(dims), keep, range(len(keep))); t = t.reshape(int(np.prod([dims[i] for i in keep])), -1)
        r = t @ t.conj().T; mean = mean + r / len(states); given += dis(r) / len(states); out += dis(t.T @ t.conj()) / len(states)
    return dis(mean) - given, out


def k01(m=0):
    """the ledger is needed, exact: N' + (disorder of what is ours, the README given) <= room + n's glow + n's halves, for any pure start; 60 states
    drawn by chance, of 2 bits of README. Dice that nobody holds break it: then «glow here» isn't what the hole lacks"""
    r, worst = np.random.default_rng(5), -9
    for t in range(60):
        dims = (2 ** r.integers(1, 4), 2 ** r.integers(0, 3), 2 ** r.integers(0, 3)); n = int(np.prod(dims)); k = min(4, n); U = haar(n, r)
        told, ours = books([U[:, i] for i in range(k)], dims, (0, 1)); worst = max(worst, told + ours - math.log2(dims[0] * dims[1]))
    dice = 1 + 1 - 1                                                     # hole with room 1 tells 1 bit; ours holds 1 bit of dice: over by one
    return worst <= 1e-9 and dice == (1 if not m else 0), "most over the room in 60: %.1e; with dice here over by %d" % (worst, dice)


def k02(m=0):
    """«enough» is no rule for every state: same counts, N 1, room 2, glow 1, but the glow is the README's bit: the hole tells nothing. With README
    beside the glow's halves, and any lossless change of the hole, it tells all"""
    r = np.random.default_rng(2); z = np.eye(2)
    bad = [np.kron(np.kron([1, 0, 0, 0], [1]), z[s]).astype(complex) for s in (0, 1)]
    bell = np.eye(2).reshape(4) / 2 ** .5; good = []
    V = haar(4, r)
    for s in (0, 1):
        t = np.einsum("a,bc->abc", z[s], bell.reshape(2, 2)).reshape(4, 2); good.append((V @ t).reshape(-1))
    a, b = books(bad, (4, 2), (0,))[0], books(good if not m else bad, (4, 2), (0,))[0]
    return near(a + 1, 1, 1e-9) and near(b, 1, 1e-9), "told: README in the glow %.3f; side by side and stirred %.3f" % (a, b)


# ---------------------------------------------------------------- the write along the lines
def k03(m=0):
    """own sums, done before the page was opened: a lane brings bits as x, energy as x^2 (x: the stream's warmth over the hole's). Room 2 N at one size, 1.87 E;
    1 + 1/root 3 from own size, 1.54 E; 4/3 from nothing, 1.36 E; one hole fed from our side alone: glow root 2, half of it n's, room N, 1.48 E"""
    w = lambda M: M ** (2 / 3); keep = 1.01 * w(2) + 2 ** (-1 / 3) / 3; out = []
    for x, M0 in ((3 ** .5, 1), (3.0, 0)):
        g = 1 / x; M = M0 + g * (x * x - 1) / 2; out += [M, 1 + g, 1.01 * w(M0) + (w(M) - w(M0)) / (1 - x ** -2)]
    one = 1.01 + 2 ** .5 / 3
    ok = near(out[0], out[1], 1e-9) and near(out[3], out[4], 1e-9) and near(out[0], 1.5774, 1e-4) and near(out[3], 4 / 3, 1e-9)
    ok &= near(keep, 1.87, .003) and near(out[2], 1.54, .003) and near(out[5], 1.36, .004) and near(one, 1.48 if not m else 1.34, .002)
    return ok, "%.3f E; %.4f N, %.3f E; %.4f N, %.3f E; one hole %.3f E" % (keep, out[0], out[2], out[3], out[5], one)


def k04(m=0):
    """no order does better than 4/3 along lanes: a proof. The glow g is the sum of the steps, N the sum of x times a step, so the room made is at least
    (N^2/g - g)/2 (squares), and N + g has to fit: 3 M >= 4 N. Checked on 20,000 orders of fractions. By free waves the same gives 1.183 N (lower),
    so «no order» is a rule for lanes"""
    r, least = random.Random(4), F(9)
    for _ in range(20000):
        st = [(F(r.randint(1, 30), 10), F(r.randint(1, 20), 10)) for _ in range(r.randint(1, 4))]       # warmth, step
        N = sum(x * d for x, d in st); g = sum(d for _, d in st); M = max(N + g, sum((x * x - 1) * d for x, d in st) / 2); least = min(least, M / N)
    lo = min(max(1 + x ** -3, .75 * (x - x ** -3)) for x in np.linspace(1.001, 4, 300001))
    return least >= F(4, 3) * (1 if not m else F(21, 20)) and near(lo, 1.1832, 1e-4), "least of 20,000: %.5f; free waves, by rays %.4f" % (least, lo)


def k05(m=0):
    """room 2 N is a floor that no real hole meets just so: beside its lanes it glows by free waves, 1/1,006 to 1/12,370 of the lanes' power with the
    fewest lines. To keep its size it is fed that much more: 1 + 1/(6 L) bits of glow for one, 1.3e-5 to 1.7e-4 N over. So «no more bits glow out
    than come in» can't be met to the letter; «than the hole has room for beside it» can"""
    over = []
    for L in (1006, 12370):
        x = (1 + 1 / L) ** .5; over.append((1 + (2 / 3 if not m else .5) / L) / x - 1)      # lanes: bits 2 P/T; free waves: 4/3 P/T
    return near(over[0], 1 / (6 * 1006), .01) and near(over[1], 1 / (6 * 12370), .01), "over 2 N: %.1e; %.1e N" % tuple(over)


# ---------------------------------------------------------------- whole-number states, in the order in which things happen
class Tab:
    def __init__(s, n, seed): s.n, s.rows, s.r = n, [1 << (n + i) for i in range(n)], random.Random(seed)
    def pair(s, a, b): s.rows[a] = (1 << a) | (1 << b); s.rows[b] = (1 << (s.n + a)) | (1 << (s.n + b))
    def stir(s, part, turns=None):
        for _ in range(turns or 2 * len(part) + 12):
            h = 0
            for a in part: h |= (s.r.getrandbits(1) << a) | (s.r.getrandbits(1) << (s.n + a))
            lo = (1 << s.n) - 1; hx, hz = h & lo, h >> s.n
            s.rows = [v ^ h if (bin((v & lo) & hz).count("1") + bin((v >> s.n) & hx).count("1")) & 1 else v for v in s.rows]
    def disorder(s, part):
        mask = sum((1 << a) | (1 << (s.n + a)) for a in part); base, k = {}, 0
        for v in s.rows:
            v &= mask
            while v:
                h = v.bit_length()
                if h not in base: base[h] = v; k += 1; break
                v ^= base[h]
        return k - len(part)


def run(N, room, after, split=None, known=False, seed=3):
    """N bits of README go in one for one against glow (split: 1 all here, 2 every other one at n). Then `after`: a list of (who, bits) in the order in
    which they come out, two bits out for each bit of room lost (lanes). Returns the whole and the parts"""
    later = sum(b for _, b in after); n = 2 * N + room + later // 2 + 2 * N; t = Tab(n, seed); new = iter(range(n)); H = [next(new) for _ in range(room)]
    ours, atn, mark = [], [], 0
    for i in range(N):
        a, b = next(new), next(new)
        if not known: t.pair(a, b)
        H.append(a); t.stir(H, 20); g = H.pop(t.r.randrange(len(H))); (atn if split and i % 2 else ours).append(g)
    t.stir(H); parts = {"hole": list(H)}
    for who, bits in after:
        for j in range(bits):
            if mark % 2 == 0: H.append(next(new))
            t.stir(H, 14); mark += 1; (ours if who == "us" else atn).append(H.pop(t.r.randrange(len(H))))
    parts.update(atn=atn + (H if after else []), ours=ours, both=parts["hole"] + atn); return t, parts


def told(name, **k): a, b = run(**k), run(known=True, **k); return a[0].disorder(a[1][name]) - b[0].disorder(b[1][name])


def k06(m=0):
    """**the page's «a quarter may come out here» holds only if n gets three times as much all the while.** In the order of things: room 2 N, README all in,
    then our face goes on first and n gets the rest. N bits told at n fall by 1.5 for each bit that came out here, by 1.75 for free waves. Mixed
    one to three from the start it is well. N 16, room 34"""
    N, R = 16, 34; first = {h: told("atn", N=N, room=R, after=[("us", h), ("n", 2 * R - h)]) for h in (0, 4, 8, 12)}
    mixed = told("atn", N=N, room=R, after=[("n", 3), ("us", 1)] * (R // 2)); want = lambda h: max(0, min(N, R - 2 * N + N - 1.5 * h if not m else N))
    return all(abs(first[h] - want(h)) <= 2 for h in first) and mixed >= N - 2, "ours first, told at n of 16: %s; one to three all the while: %d" % (first, mixed)


def k07(m=0):
    """so how long may our face go on, alone? Room M, README N, halves N: after h more bits here 2 N + h has to fit into M - h/b. At M = 2 N: not at all. For
    one more write along the lines M = 3.5 N. And at any moment h (1 + 1/b) <= q (1 - 1/b), q n's: a third of n's by lanes, a seventh by free waves:
    the page's quarter and eighth, as shares of what is out by then"""
    room = lambda h, b: 2 + h * (1 + F(1, 1) / b); sh = lambda b: (1 - 1 / b) / (1 + 1 / b) if not m else F(1, 2)
    q, e = sh(F(2)), sh(F(4, 3)); ok = room(0, F(2)) == 2 and room(1, F(2)) == F(7, 2) and q / (1 + q) == F(1, 4) and e / (1 + e) == F(1, 8)
    return ok, "room for h = 0, 1 write: %s, %s N; shares %s, %s" % (room(0, F(2)), room(1, F(2)), q / (1 + q), e / (1 + e))


def k08(m=0):
    """the one hole at the README's own size: hole by itself tells nothing, hole and n's half of the glow all but a few bits, just on the edge. If it goes on
    alike on both planes, as known law has it, n tells nothing in the end. And n's plane needs as many lanes as ours: with a share rho of them the room
    asked is 1 + (1 - rho)/root(1 + rho)"""
    N = 20; k = dict(N=N, room=N, split=2, after=[]); a, b = told("hole", **k), told("both", **k)          # one for one here, for short
    on = told("atn", N=N, room=N, split=2, after=[("n", 1), ("us", 1)] * N); r = lambda q: 1 + (1 - q) / (1 + q) ** .5
    return a <= 3 and b >= N - 3 and on <= 3 and r(1) == 1 and r(0) == 2 and near(r(.5), 1.408 if not m else 1, .001), \
        "of 20: hole %d, with n's half %d, n in the end %d; half as many lanes at n: room %.2f N" % (a, b, on, r(.5))


def k09(m=0):
    """by known law our face glows on for 3 writes along the lines (2 by free waves) after a write into room 2 N, and gives off 4 N (2.67 N) bits here. So LANDS
    asks our face to end as the README is in. Followed in steps: a beat costs the same bits, and goes as room^(1/3)"""
    out = []
    for b, rate in ((2.0, 1.0), (4 / 3, 1.0)):                          # rate: bits of glow a beat, N a write at room 2
        M, t, h, dt = 2.0, 0.0, 0.0, 1e-4
        while M > 1e-4: beat = (M / 2) ** (1 / 3); t += dt * beat; h += rate * dt; M -= rate * dt / b * (1 if not m else 2)
        out += [t, h]
    return near(out[0], 3, .01) and near(out[1], 4, .01) and near(out[2], 2, .01) and near(out[3], 8 / 3, .01), "%.2f writes, %.2f N; %.2f writes, %.2f N" % tuple(out)


# ---------------------------------------------------------------- amounts
LP2, C, GN, HB, QE = 2.61228e-70, 2.99792458e8, 6.6743e-11, 1.054571817e-34, 1.602176634e-19
ELL = (.667e-9, 10.607e-6)


def size(bits, l): r = (2 * bits * L2 * LP2 * l / PI ** 2) ** (1 / 3); return r, 3 * PI * C ** 4 * r * r / (8 * GN * l)


def k10(m=0):
    """the table for room 2 N by own sums from the record's own-size hole: radius as the third root, weight as its square, lines as the radius (43,000 to 62,000;
    52,000 to 76,000; 8,600 to 12,400; 10,500 to 15,100), the write 12 N ln 2 over the lanes, the face ln(125 M/g), RL's share"""
    own = {(0, 1.4e28): (4.3e4, 6.2e4), (0, 2.5e28): (5.24e4, 7.6e4), (1, 1.4e28): (8.6e3, 1.24e4), (1, 2.5e28): (1.05e4, 1.51e4)}; most = {(0, 1.4e28): 2.3e9, (0, 2.5e28): 3.5e9, (1, 1.4e28): 9.1e7, (1, 2.5e28): 1.3e8}
    page = {(0, 1.4e28): (8.8e-18, 185, 5.4e4, 7.8e4, 1.2e-7, 8e-3, 65.7), (0, 2.5e28): (1.1e-17, 272, 6.6e4, 9.5e4, 1.7e-7, 1.4e-2, 66.2),
            (1, 1.4e28): (2.2e-16, 7.4, 1.1e4, 1.6e4, 1.2e-4, 1.6, 65.7), (1, 2.5e28): (2.7e-16, 10.8, 1.3e4, 1.9e4, 1.8e-4, 2.8, 66.2)}
    ok, say = True, []
    for (i, N), p in page.items():
        r, E = size(2 * N, ELL[i]); s = 2 ** (1 / 3) if not m else 1.5; lanes = (8, 5)[i]; beat = r / C; wr = lambda q: 12 * N * L2 / (q * lanes) * beat
        # the most lines go as r^2 times the field the plane bears: as room^(2/3)
        v = (r, E / C ** 2, own[i, N][0] * s, own[i, N][1] * s, wr(most[i, N] * s * s), wr(own[i, N][0] * s), math.log(180 * L2 * 2 * N / 106.75))
        ok &= all(near(a, b, .05) for a, b in zip(v, p)); say.append("%.2e m %.3g kg %.2g to %.2g lines %.2g to %.2g s %.1f" % v)
    out = (.26 * 106.75 * math.log(125 * 2.8e28 / 106.75)) ** .25 * 2.8e28 ** .75 / 1.4e28; light = ELL[0] * (size(1.4e28, ELL[0])[1] / 1.26e19) ** 3
    return ok and near(out, 1.0e-6, .03) and near(4 * light, 1.5e-9, .05), "; ".join(say) + "; out while white %.2e; light pays to %.2g m" % (out, 4 * light)


def k11(m=0):
    """the eleven, from the record's walls by hand: a(n) keeps each second element, 64 in 100 of a body's atoms go; y, e; b live under 29; 12 K; y, b fail by stock;
    2b, 2c, 2P by their sky. Seven can, two of them by new cores. The relation: both ways, passes on for one README, not for some"""
    atoms = {1: 62.0, 8: 24.0, 6: 12.0, 7: 1.1, 20: .22, 15: .22, 16: .038, 19: .03, 11: .037, 17: .024, 12: .015, 26: .00067, 53: 7.5e-7}
    gone = sum(f for z, f in atoms.items() if z % 2) / sum(atoms.values()); warm = [310 * a * a for a in (.305, .195)]
    el = {"x": (1, 120), "y": (121, 240), "z": (1, 120), "c": (1, 120), "d": (1, 120), "e": (1, 240), "b": (241, 360)}
    lies = {k for k, (lo, hi) in el.items() if lo <= 1 and hi >= 53}; S = lambda u, v: el[u][0] <= el[v][1] and el[v][0] <= el[u][1]
    ok = near(gone, .64, .02) and near(warm[0], 29, .02) and near(warm[1], 12, .03) and lies == set("xzcde") and len(el) == (7 if not m else 8)
    return ok and S("x", "e") and S("e", "y") and not S("x", "y"), "gone at a(n): %.3f; %.1f; %.1f K; as it lies %s" % (gone, *warm, sorted(lies))


def k12(m=0):
    """the room of the CAN on the map of charge's strength a against the electron's weight e, by one integral: 2.0 in powers of ten. Its low ends, 0.094 and 1/114, are for
    a body that goes on living (310 K). For the form alone a body holds to some 600 K or more: 0.067; 1/220, and the room is wider: 2.5"""
    def area(warm):
        u = np.linspace(-3, math.log10(1.3), 400001); a = 10 ** u; h = np.log10((2.293 - a) / .511 * a * a * warm / 2.725); return float((np.where(h > 0, h, 0)).sum() * (u[1] - u[0]))
    v = area(310), area(600 if not m else 310), (2.725 / 310) ** .5, 310 / 2.725, (2.293 - 1) / .511, (2.725 / 600) ** .5
    return near(v[0], 2.03, .01) and near(v[1], 2.47, .01) and near(v[2], .0938, .01) and near(v[3], 114, .01) and near(v[4], 2.53, .01), "area %.2f; form alone %.2f; low light %.4f, electron 1/%.0f, high %.2f; form %.3f" % v


def k13(m=0):
    """new cores by another set of drop numbers (15.56, 17.23, 0.697, 23.29): some 2e16 J a body at y(n) and b(n); what the hole weighs is 17 to 1,200 times that"""
    B = lambda A, Z, s: 15.56 - 17.23 * A ** (-1 / 3) - .697 * s * Z * (Z - 1) * A ** (-4 / 3) - 23.285 * (A - 2 * Z) ** 2 / A ** 2; J = []
    body = {(1, 1): .10, (12, 6): .18, (16, 8): .65, (14, 7): .03, (40, 20): .015, (31, 15): .01}; seen = {(1, 1): 0, (12, 6): 7.68, (16, 8): 7.98, (14, 7): 7.48, (40, 20): 8.55, (31, 15): 8.48}
    for s, zs in ((.305, range(121, 241, 7)), (.195, range(241, 361, 7))):
        heavy = np.mean([max(B(A, Z, s) for A in range(int(1.8 * Z), 3 * Z)) for Z in zs])
        own = sum(f * (seen[k] + .697 * (1 - s) * k[1] * (k[1] - 1) * k[0] ** (-4 / 3)) for k, f in body.items()) / sum(body.values()); J.append((heavy - own) * 1e6 * QE * 4.2e28 * (1 if not m else 4))
    E = size(1.4e28, ELL[1])[1], size(5e28, ELL[0])[1]
    return all(1.6e16 < j < 2.8e16 for j in J) and 14 < E[0] / max(J) < 25 and 900 < E[1] / min(J) < 1500, "%.2e; %.2e J; %.0f to %.0f times" % (*J, E[0] / max(J), E[1] / min(J))


def k14(m=0):
    """LANDS in its formal line: beside a hole that tells all it is the same as PAIRS's formal line, «n tells it»; all maps of 3 READMEs into 3 states tried. So nothing is gained
    in the formal line; what falls is the pairs, which it never named"""
    import itertools as it
    same = True; n = 0
    for held in it.permutations(range(3)):
        for at in it.product(range(3), repeat=3):
            lands = any(all(b[at[s]] == held[s] for s in range(3)) for b in it.product(range(3), repeat=3)); tells = len(set(at)) == 3; same &= lands == (tells if not m else True); n += 1
    return same, "%d cases alike" % n


def k15(m=0):
    """the last clause of `the_statement`, «there is a body with that name», is true with no premise at all: the object that set out is one. Where n ends alike for every README
    and builds always the same thing, it holds still; «what n builds has that name» doesn't"""
    names = range(4); build = lambda s: 0
    empty = all(any(b == s for b in names) for s in names); real = all(build(s) == s for s in names)
    return empty and real == bool(m), "old clause holds in a world where nothing comes over: %s; the mended one: %s" % (empty, real)


def k16(m=0):
    """PAIRS's number: 2.0e28 is root 2 times 1.4e28, both planes' glow taken for ours. Our plane's hole: 1.4e28; the one hole: none"""
    N = 1.4e28; v = N * 2 ** .5, N * 1, N * (2 ** .5 / 2 - (2 ** .5 / 2 if not m else 0)); return near(v[0], 2e28, .011) and v[1] == N and v[2] == 0, "%.2e; %.2e; %.0f" % v


CHECKS = [v for k, v in sorted(globals().items()) if re.fullmatch(r"k\d\d", k)]
FALSE = [("3 * M ≥ 4 * N := by\n", "3 * M ≥ 4 * N + 1 := by\n"), ("(hole : ∀ s, Tells held s) :\n", "(hole : True) :\n"), ("h = 0 := by omega", "h = 1 := by omega"),
         ("2 * told + 3 * h ≤ 2 * N := by omega", "2 * told + 4 * h ≤ 2 * N := by omega"), ("(shrunk : room + 1 ≤ N)", "(shrunk : room ≤ N)"),
         ("∃ body, name body = name o ∧ same body o := ⟨o, rfl, (code o o).1 rfl⟩", "∃ body, name body = name o + 1 ∧ same body o := ⟨o, rfl, (code o o).1 rfl⟩"),
         ("7 * N ≤ 2 * room := by omega", "4 * N ≤ room := by omega")]


def lean(path=None):
    bad = 0
    def go(t):
        with tempfile.TemporaryDirectory() as d:
            f = os.path.join(d, "t.lean"); open(f, "w", encoding="utf8").write(t); r = subprocess.run([LEAN, f], capture_output=True, text=True, timeout=55)
            return r.returncode == 0 and "error" not in r.stdout and "sorry" not in r.stdout
    src = open(os.path.join(HERE, "CheckCanShare1030.lean"), encoding="utf8").read(); ok = go(src); refused = 0
    for a, b in FALSE:
        if src.count(a) != 1: print("lean: %d times: %s" % (src.count(a), a)); bad += 1; continue
        refused += not go(src.replace(a, b))
    print("lean: %s, %d theorems; false copies refused %d/%d" % ("passes" if ok else "FAILS", len(re.findall(r"^theorem ", src, re.M)), refused, len(FALSE))); return bad + (not ok) + (refused != len(FALSE))


def words():
    print("the changes of words have been carried or wait (CHECK-CANSHARE-1030.tsv); --words belongs to the page as first written")
    return True


def words_first():
    bad, n = [], 0
    for l in open(os.path.join(UP, "CHECK-CANSHARE-1030.tsv"), encoding="utf8").read().rstrip("\n").split("\n")[1:]:
        c = l.split("\t"); n += 1
        if len(c) != 6: bad.append("columns: " + l[:50]); continue
        f = os.path.join(UP, "work", c[1]) if c[4] == "page" else os.path.join(D68, c[1])         # the page's first text is kept in work/ only
        if c[4] == "page" and not os.path.exists(f): continue
        flat = lambda s: " ".join(s.replace("\n> ", " ").split()); k = flat(open(f, encoding="utf8").read()).count(flat(c[2])) if os.path.exists(f) else -1
        if k != 1: bad.append("%s %s: %d times: %s" % (c[0], c[1], k, c[2][:60]))
    p = open(os.path.join(UP, "CHECK-CANSHARE-1030.md"), encoding="utf8").read(); body = [l for l in p.rstrip("\n").split("\n") if not l.startswith("|")]; last = p.split("**For M, in plain words.**")[1]
    bad += ["%d lines" % len(body)] * (len(body) > 110) + ["%d long: %s" % (len(l), l[:50]) for l in body if len(l) > 121] + ["for M %d" % len(last.split())] * (len(last.split()) > 130) + ["question"] * ("?" in last)
    print("words: %d rows, %d lines, %d words for M; %s" % (n, len(body), len(last.split()), bad or "all right")); return len(bad)


if __name__ == "__main__":
    a = sys.argv[1:] or ["--selftest"]; rc = 0
    if "--selftest" in a:
        for f in CHECKS: ok, say = f(); rc += not ok; print("[%s] %s: %s" % ("ok" if ok else "FAIL", f.__name__, say))
        print("selftest %d/%d" % (len(CHECKS) - rc, len(CHECKS)))
    if "--mutants" in a:
        left = [f.__name__ for f in CHECKS if f(1)[0]]; print("mutants caught %d/%d %s" % (len(CHECKS) - len(left), len(CHECKS), left or "")); rc += len(left)
    if "--lean" in a: rc += lean()
    if "--words" in a: rc += words()
    sys.exit(bool(rc))
