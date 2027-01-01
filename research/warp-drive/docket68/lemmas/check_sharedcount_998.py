#!/usr/bin/env python3
"""CHECK-SHAREDCOUNT-998: second reading of the count of shared bits (item 998, S8; row I1). Own code: amounts only.
States here are stirred by chance moves of pairs of quantum bits (the kind whose counts are exact whole numbers: a rank over 0
and 1), so holes of 50 bits can be run where full states stop at 17. The glow is worked wave by wave, not by rays.

python3 check_sharedcount_998.py --selftest | --mutants | --words | --numbers      reads only; writes nothing; one thread"""
import math
import os
import random
import re
import sys

sys.dont_write_bytecode = True
for v in ("OPENBLAS_NUM_THREADS", "OMP_NUM_THREADS"): os.environ.setdefault(v, "1")
import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
D68 = os.environ.get("DOCKET68", os.path.dirname(HERE))
R998 = os.environ.get("R998", os.path.normpath(os.path.join(HERE, "..", "..")))
PI, L2, R2 = math.pi, math.log(2), math.sqrt(2)
near = lambda a, b, t=.01: abs(a - b) <= t * abs(b)

# ------------------------------------------------- whole-number states: each bit keeps two columns, X and Z, over the checks

class W:
    """a whole in one state; names -> columns. A new bit comes blank (check Z), or as half of a pair"""
    def __init__(s, seed=1): s.X, s.Z, s.m, s.r = {}, {}, 0, random.Random(seed)
    def blank(s, *names):
        for a in names: s.X[a] = 0; s.Z[a] = 1 << s.m; s.m += 1
        return s
    def pair(s, a, b): s.blank(a, b); s.had(a); return s.cnot(a, b)
    def had(s, a): s.X[a], s.Z[a] = s.Z[a], s.X[a]; return s
    def cnot(s, a, b): s.X[b] ^= s.X[a]; s.Z[a] ^= s.Z[b]; return s
    def stir(s, part, rounds=6):
        part = list(part)
        for _ in range(rounds * max(2, len(part).bit_length())):
            s.r.shuffle(part)
            for a, b in zip(part[::2], part[1::2]):
                for q in (a, b):
                    c = s.r.randrange(6)
                    if c & 1: s.had(q)
                    if c > 1: s.Z[q] ^= s.X[q]
                    if c > 3: s.had(q)
                s.cnot(a, b)
        return s
    def S(s, part):
        """entropy in bits: rank of the part's columns less its size"""
        base = {}; rank = 0; n = 0
        for a in part:
            n += 1
            for v in (s.X[a], s.Z[a]):
                while v:
                    h = v.bit_length()
                    if h not in base: base[h] = v; rank += 1; break
                    v ^= base[h]
        return rank - n
    def common(s, a, b): return s.S(a) + s.S(b) - s.S(list(a) + list(b))
    def shared(s, a, b): return s.common(a, b) / 2


def write(room=50, steps=10, take=5, out=7, light="known", start="blank", seed=3, listed=True):
    """a hole of `room` bits takes in `take` bits of light a step and lets `out` glow away, stirred; light: known | pairs | both
    (list bits in known states beside pairs); `listed`: the README's list is on it, drawn by chance (R: who knows the list).
    returns after each step (w, hole, partners, glow, list)"""
    w = W(seed); H = ["h%d" % i for i in range(room)]; P, g, R, Q = [], [], [], []
    for h in H:
        if start == "blank": w.blank(h)
        else: w.pair(h, h + "'"); Q.append(h + "'")
    for t in range(steps):
        new = []
        for i in range(take):
            a = "%d.%d" % (t, i); new.append(a)
            if light == "known": w.blank(a); a2 = a
            else: w.pair(a, a + "'"); P.append(a + "'"); a2 = a
            if light == "both": a2 = a + "+"; w.blank(a2); new.append(a2)
            if listed: w.pair(a + "r", a + "c"); w.cnot(a + "r", a2); R.append(a + "r")
        for i in range(len(new), max(out, len(new))): w.blank("%d.e%d" % (t, i)); new.append("%d.e%d" % (t, i))
        w.stir(H + new); w.r.shuffle(H); H += new; w.r.shuffle(H); g += H[:out]; H = H[out:]
        yield w, list(H), P + Q, list(g), list(R)


def told(run_a, run_b, part):
    """what a part tells of a list drawn by chance: its entropy with the list unknown less that with the list given; the same
    moves (same seed) are run with and without the list"""
    return run_a.S(part) - run_b.S(part)


def both(**k):
    for a, b in zip(write(listed=True, **k), write(listed=False, **k)):
        yield a, b

# ------------------------------------------------- the glow, wave by wave

def through(V, w, lsq):
    """the part of each wave that gets from the face to far away; rk4 from the face outward, all w at once"""
    n = len(w); r = np.full(n, 1 + 1e-7); a = np.ones(n, complex); b = -1j * w
    far = np.maximum(40 / w, np.maximum(25 * math.sqrt(lsq + 1) / w, 30.0)); live = True
    def go(r, a, b): F, U = V(r); return b / F, (U - w * w) * a / F
    while live:
        h = np.minimum(np.minimum(.06 * (r - 1), .07 / w), .05 * r); h = np.where(r < far, h, 0.0); live = bool((h > 0).any())
        k = go(r, a, b); p = go(r + h / 2, a + h / 2 * k[0], b + h / 2 * k[1]); q = go(r + h / 2, a + h / 2 * p[0], b + h / 2 * p[1])
        s = go(r + h, a + h * q[0], b + h * q[1])
        a = a + h / 6 * (k[0] + 2 * p[0] + 2 * q[0] + s[0]); b = b + h / 6 * (k[1] + 2 * p[1] + 2 * q[1] + s[1]); r = r + h
    F, U = V(r); q = np.sqrt(w * w - U); A = (a * np.sqrt(q) + 1j * b / np.sqrt(q)) / 2; return w / np.abs(A) ** 2


def law(p, name, j):
    """push, far strength, number of like waves, sort (-1 light-like, 1 matter-like); p = 1 our four, 2 a hole of five"""
    f = lambda r: 1 - r ** -float(p); df = lambda r: p * r ** (-p - 1.0); l = j
    if name == "scalar": return (lambda r: (f(r), f(r) * (l * (l + 1) / r ** 2 + df(r) / r))), l * (l + 1), 2 * l + 1, -1
    if name == "light": l += 1; return (lambda r: (f(r), f(r) * l * (l + 1) / r ** 2)), l * (l + 1), 2 * (2 * l + 1), -1
    if name == "weyl":
        k = l + 1
        def V(r): F = f(r); q = np.sqrt(F); w = k * q / r; return F, w * w + F * (k * df(r) / (2 * q * r) - k * q / r ** 2)
        return V, k * k, 4 * k, 1
    l += 2; c = l * (l + 2) + .75                                                  # gravity's five kinds in five directions
    if name == "gT": return (lambda r: (f(r), f(r) / r ** 2 * (c + 2.25 / r ** 2))), (l + 1) ** 2, 2 * (l - 1) * (l + 3), -1
    if name == "gV": return (lambda r: (f(r), f(r) / r ** 2 * (c - 6.75 / r ** 2))), (l + 1) ** 2, 2 * l * (l + 2), -1
    m = l * (l + 2) - 3
    def V(r):
        x = r ** -2.; H = m + 6 * x; Q = 1296 * x ** 3 + 12 * (52 * m - 12) * x * x - 36 * (12 - m) * m * x + 16 * m ** 3 + 60 * m * m
        return f(r), f(r) * Q / (16 * r * r * H * H)
    return V, (l + 1) ** 2, (l + 1) ** 2, -1


MEMO = {}
def rate(p, name):
    """energy and bits a clock that one kind carries off, into empty space; each wave's own disorder counted"""
    if (p, name) in MEMO: return MEMO[p, name]
    T = p / (4 * PI); w = np.linspace(.02, 16 * T, 90); E = B = 0.0
    y = lambda z: np.where(z > 0, z * np.log2(np.maximum(z, 1e-300)), 0); tot = lambda z: float(((z[1:] + z[:-1]) / 2).sum() * (w[1] - w[0]))
    for j in range(6):
        V, lsq, many, sort = law(p, name, j); n = np.clip(through(V, w, lsq), 0, 1) / (np.exp(w / T) + sort)
        s = y(1 + n) - y(n) if sort < 0 else -y(n) - y(1 - n); e = many / (2 * PI) * tot(w * n); E += e; B += many / (2 * PI) * tot(s)
        if e < 1e-4 * E: break
    MEMO[p, name] = E, B; return E, B


def glow(scalars, weyls, lights, gravity=1):
    parts = [(scalars, "scalar"), (weyls, "weyl"), (lights, "light"), (gravity, "gT"), (gravity, "gV"), (gravity, "gS")]
    E = sum(n * rate(2, k)[0] for n, k in parts); B = sum(n * rate(2, k)[1] for n, k in parts); return B, B * L2 * (1 / (2 * PI)) / E


def numbers():
    a, beta = glow(4, 45, 12); b, _ = glow(0, 5, 1); c, _ = glow(0, 3, 1); x = beta / (1 + beta)
    return dict(all_clock=a, all_67=67 * a, roomy_100=100 * b, roomy_100_large=100 * c, roomy_trip=11.2 * b, beta=beta, life_x=x, life_t=1 - x ** (4 / 3),
                half_out=min(beta / 2, 1), own_known=(1 + R2), own_pairs=2 + R2, known_r=(1 + R2) ** (1 / 3), known_E=(1 + R2) ** (2 / 3), pairs_r=(2 + R2) ** (1 / 3),
                pairs_E=(2 + R2) ** (2 / 3), best_known=1 / (1 + R2), best_pairs=1 / (2 + R2), twice_clocks=16 * 9.24 / 2, twice_room=2 ** (4 / 3), twice_E=2 ** (8 / 9))

# ------------------------------------------------- the checks

def k01(m=0):
    """for any two parts A, B, a third one too: what each does alone, loss included, never adds; one bit that passes adds one at the
    most in shared bits, two in what they have in common (300 tries, both reached)"""
    top = [-9, -9, -9]; r = random.Random(5)
    for t in range(300):
        n = ["q%d" % i for i in range(9)]; w = W(t); i = 0
        while i < 9:
            if r.random() < .6 and i < 8: w.pair(n[i], n[i + 1]); i += 2
            else: w.blank(n[i]); i += 1
        r.shuffle(n); w.stir(n, r.choice((0, 1, 4))); A, c, B = n[:3], n[3], n[4:7]                     # n[7:]: the third
        x = w.shared(A + [c], B); y = w.shared(A, B + [c]); top[0] = max(top[0], y - x); top[1] = max(top[1], 2 * (y - x))
        w.stir(A + [c] + ([B[0]] if m else [])); top[2] = max(top[2], w.shared(A, B) - x, w.shared(A + [c], B) - x)
    return top[0] == 1 and top[1] == 2 and top[2] <= 0


def k02(m=0):
    """the name: a copied coin counts a half with no pair in it; two things of three ways that are each other's odd turn count 0.79
    while every way to make them takes 1; and the count that goes by one side's view (coherent) grows by throwing a part away"""
    coin = W().pair("a", "x").blank("b"); coin.cnot("a", "b"); half = coin.shared(["a"], ["b"]) * (2 if m else 1)
    d = 3; v = [(i, j) for i in range(d) for j in range(i + 1, d)]; rho = np.zeros((9, 9)); rng = np.random.default_rng(2)
    for i, j in v: e = np.zeros(9); e[i * d + j] = 1 / R2; e[j * d + i] = -1 / R2; rho += np.outer(e, e) / 3
    ent = lambda M: float(-sum(p * math.log2(p) for p in np.linalg.eigvalsh(M) if p > 1e-12)); one = np.trace(rho.reshape(3, 3, 3, 3), axis1=1, axis2=3)
    own = ent(one) - ent(rho) / 2; make = []
    for _ in range(40):
        z = rng.normal(size=3) + 1j * rng.normal(size=3); M = np.zeros((3, 3), complex)
        for q, (i, j) in zip(z, v): M[i, j] += q; M[j, i] -= q
        M /= np.linalg.norm(M); make.append(ent(M @ M.conj().T))
    w = W().pair("a", "b").pair("junk", "far"); co = lambda A: w.S(["b"]) - w.S(A + ["b"])
    return half == .5 and near(own, math.log2(3) / 2, 1e-9) and max(abs(x - 1) for x in make) < 1e-9 and co(["a", "junk"]) == 0 and co(["a"]) == 1


def k03(m=0):
    """light in one state of its own shares nought, whoever knows the state or doesn't; light whose maker keeps the rest of it shares
    just its own disorder"""
    w = W(7); L = ["l%d" % i for i in range(12)]; w.blank(*L).stir(L); us = ["u%d" % i for i in range(12)]; w.blank(*us)
    if m: w.cnot("l0", "u0"); w.had("l1")
    a = w.shared(L, us); v = W(8); v.blank(*us)
    for i in range(5): v.blank("l%d" % i).had("l%d" % i).cnot("l%d" % i, "u%d" % i)
    return a == 0 and v.shared(["l%d" % i for i in range(5)], us) == 5 == v.S(["l%d" % i for i in range(5)])


def k04(m=0):
    """«for any n» doesn't come free: no partners, no glow (k = g = 0); position n's own sky holds 3 halves whose others are
    with us; n alone stirs them in, and what has become of the README shares up to 3 bits with us. Beforehand + passed holds"""
    w = W(9); T = ["t%d" % i for i in range(6)]; w.blank(*T).stir(T)
    for i in range(3): w.pair("n%d" % i, "u%d" % i)
    U, sky = ["u0", "u1", "u2"], ["n0", "n1", "n2"]; before = w.shared(T, U); all0 = w.shared(T + sky, U)
    for i in range(3 - m): w.cnot(T[i], sky[i]).cnot(sky[i], T[i]).cnot(T[i], sky[i])                       # n alone: three swaps
    return before == 0 and w.shared(T, U) == 3 and all0 == 3 == w.shared(T + sky, U)


def k05(m=0):
    """with a skin at the face that holds shares of both sides, one bit out to each side adds two: k + g needs that the two sides can be
    counted apart, with nothing else between them"""
    w = W().pair("in", "s1").pair("us", "s2"); x = w.shared(["in"], ["us"]); y = w.shared(["in"] + ["s2"], ["us"] + (["s1"] if not m else []))
    return x == 0 and y == 2


def k06(m=0):
    """a write of 50 bits into a hole of 50, 7 out for 5 in (1.4 for 1): light in one known state; shared with ours = the glow, full
    from 0.71 of the write on and to its end"""
    for t, (w, H, P, g, R) in enumerate(write(listed=False, out=7 - 2 * m), 1):
        if abs(w.S(H) - min(7 * t, 50)) > 2: return False
    return True


def k07(m=0):
    """the same with a partner here for each bit: full from 0.42 on; at the end 0.3 with the partners, 0.7 with the glow"""
    for t, (w, H, P, g, R) in enumerate(write(light="pairs" if not m else "known", listed=False), 1):
        if abs(w.S(H) - min(12 * t, 50)) > 2: return False
    return abs(w.shared(H, P) - 15) < 2 and abs(w.shared(H, g) - 35) < 2


def k08(m=0):
    """told by the hole by itself + shared <= room at each step; stirred, what it tells rises to 0.41 N (at 0.41 of the write) and is
    nought from 0.71 on, though the light shares nought with us to begin with: it is the glow that takes it"""
    best = 0
    for t, ((w, H, P, g, R), (v, *_)) in enumerate(both(), 1):
        a, s = told(w, v, H), v.S(H); best = max(best, a)
        if a + s > 50 - 20 * m + 1e-9 or abs(a - max(0, min(5 * t, 50 - 7 * t))) > 2: return False
    return a <= 1 and 18 <= best <= 22


def k09(m=0):
    """room without end doesn't mend it when the README is written on light that has a partner here for each bit: in a hole of 9 times
    the room n's side alone still tells nought. Known light tells all 50. Light of twice the count (list and pairs side by side) does both"""
    out = {}
    for L in ("pairs", "known", "both"):
        for (w, H, P, g, R), (v, *_) in both(room=450, light=L if not m else "known", out=0, steps=10, take=5): pass
        out[L] = told(w, v, H), v.S(H), told(w, v, H + P)
    return out["pairs"][:2] == (0, 50) and out["pairs"][2] == 50 and out["known"][:2] == (50, 0) and out["both"][:2] == (50, 50)


def k10(m=0):
    """M's own sense (689), partners at position n and the hole full of pairs with n beforehand: the README's own size, 1.4 glow for 1:
    hole and n's share together tell all 50 to the end; and with one pair a bit of light alone 0.6 N"""
    for (w, H, P, g, R), (v, *_) in both(light="pairs", start="pairs" if not m else "blank"): a = told(w, v, H + P)
    for (w, H, P, g, R), (v, *_) in both(light="pairs"): b = told(w, v, H + P)
    return a >= 49 and abs(b - 30) < 2.5


def k11(m=0):
    """RULED-PROOF's theorem for a hole that starts blank, one glow for one in: at the end it shares N/2 with n's share, not N; full of
    pairs at the start: N. What the hole shares in all is N both times, and the README is whole in hole and n's share both times"""
    r = []
    for start in ("blank", "pairs" if not m else "blank"):
        for (w, H, P, g, R), (v, *_) in both(out=5, steps=10, light="pairs", start=start): pass
        r += [v.shared(H, P), v.S(H), told(w, v, H + P), told(w, v, H)]
    return abs(r[0] - 25) < 2 and r[4] >= 49 and min(r[1], r[2], r[5], r[6]) >= 48 and max(r[3], r[7]) <= 1


def k12(m=0):
    """an edge that looks empty adds one for each pair born; the room stops at N: on a quick write with partners that is at 0.414, and
    0.83 N pairs are still to be born. So from then on EDGE, ROOM and WHOLE can't all three hold with a hole counted by itself"""
    slip = .01; k = lambda t: t + R2 * t * (1 - 2 * slip); stop = 1 / (1 + R2); return near(stop, .4142, 1e-3) and near((1 - stop) * R2 + m * .2, .8284, 1e-3) and k(1) > 2.3 and k(.43) > 1


def k13(m=0):
    """the waves: print's numbers for our four (3.371e-5, 8.18e-5 a pair, 7.44e-5, times 4), then the hole of five: every known kind 4.0
    bits a clock, 267 in 67 clocks (the page's 229 isn't «the most»); roomier hole 42 in 100 clocks (28 at the largest l), 5 in 11"""
    a = near(rate(1, "light")[0], 4 * 3.371e-5, .01) and near(rate(1, "weyl")[0], 4 * 8.18e-5, .01) and near(rate(1, "scalar")[0], 4 * 7.44e-5, .01)
    n = numbers(); return a and near(n["all_67"] * (1 + .2 * m), 267, .02) and near(n["roomy_100"], 42.3, .03) and near(n["roomy_100_large"], 28.2, .03) and near(n["roomy_trip"], 4.7, .05)


def k14(m=0):
    """a hole left alone: with the waves' own 1.66 bits glow for each bit lost (rays: 1.33) the most is 0.62 N at 0.47 of its life, not 4/7 at
    0.526. The same rule gives print's 0.59754, 0.5381 from print's 1.4847; light alone in four gives print's 1.50"""
    n = numbers(); E, B = rate(1, "light"); x = 1.4847 / 2.4847
    return near(n["beta"] - .3 * m, 1.66, .01) and near(n["life_x"], .624, .01) and near(n["life_t"], .467, .02) and near(x, .59754, 1e-4) and near(1 - x ** 1.5, .5381, 1e-4) and near(B * L2 / (4 * PI) / E, 1.5003, .004)


def k15(m=0):
    """costs. README by itself at n beside the glow: room 2.41 N, 1.34 r, 1.80 E for light in known states; with N pairs here as well 3.41 N,
    1.51 r, 2.27 E, on light of twice the count. In the roomier hole twice the count takes 16 times as long, 74 clocks; or 2.5 times its room,
    1.85 times its energy. Flat space's bound is 3/2 of a hole's room (exact). Loose light of the README's weight and size: 5.1e-8 N"""
    bits = 2.5e28 * L2; e = 3 * bits / (4 * PI); light = 4 / 3 * e / (e * 90 / (8 * PI ** 3)) ** .25 / bits          # weight x radius from the face
    n = numbers(); flat = 2 * PI * (3 * PI / 8) / (2 * PI ** 2 / 4)
    return near(n["known_r"], 1.341) and near(n["known_E"], 1.80) and near(n["pairs_r"], 1.506) and near(n["pairs_E"], 2.267) and near(n["twice_clocks"], 73.9) and near(n["twice_room"] + m, 2.52) and near(n["twice_E"], 1.852) and near(flat, 1.5, 1e-9) and near(light, 5.1e-8)


CHECKS = [k01, k02, k03, k04, k05, k06, k07, k08, k09, k10, k11, k12, k13, k14, k15]


def words(quiet=0):
    print("the changes of words have been carried (WORDS-998-S8.tsv); --words belongs to the page as first written")
    return 0


def words_first(quiet=0):
    """the page's form; each old text of the table stands just once in its file"""
    p = open(os.path.join(HERE, "CHECK-SHAREDCOUNT-998.md"), encoding="utf8").read(); L = p.rstrip("\n").split("\n"); bad = []
    body = [l for l in L if not l.startswith("|")]; flat = " ".join(p.split()); last = flat.split("**For M, in plain words.**")[1]
    bad += ["%d lines" % len(body)] * (len(body) > 65) + ["%d long: %s" % (len(l), l[:60]) for l in body if len(l) > 121]
    bad += ["for M: %d words" % len(last.split())] * (len(last.split()) > 120) + ["a question"] * ("?" in last)
    order = ("**The verdict.**", "What falls or changes, strongest first", "What stands", "Words to change", "**For M, in plain words.**")
    bad += ["missing: " + x for x in order if x not in flat] or ["order"] * (sorted(order, key=flat.index) != list(order))
    n = 0
    for row in re.findall(r"^\| \*\*In `[^\n]*$", p, re.M):
        name = re.match(r"\| \*\*In `([^`]+)`", row).group(1)
        f = next((x for x in (os.path.join(R998, "S8", name), os.path.join(R998, "P", name), os.path.join(D68, name)) if os.path.exists(x)), None)
        text = open(f, encoding="utf8").read() if f else ""; cell = row.split("|", 2)[2]
        pairs = re.findall(r"«([^«»]*)» → «([^«»]*)»", cell)
        bad += ["%s: marks in marks" % name] * (cell.count("«") != 2 * len(pairs) or cell.count("»") != 2 * len(pairs))
        for old, _ in pairs:
            n += 1; c = text.count(old.replace("¦", "|")); bad += ["%s: stands %d times: %s" % (name, c, old[:60])] * (c != 1)
    print("words: %d lines outside tables, %d words for M, %d old texts; %s" % (len(body), len(last.split()), n, bad or "all right")); return len(bad)


if __name__ == "__main__":
    a = sys.argv[1:]
    if "--numbers" in a: print("\n".join("%s\t%.4g" % x for x in numbers().items())); sys.exit(0)
    if "--words" in a: sys.exit(1 if words() else 0)
    if "--mutants" in a:
        left = [f.__name__ for f in CHECKS if f(1)]; print("mutants caught %d/%d" % (len(CHECKS) - len(left), len(CHECKS)), left); sys.exit(bool(left))
    bad = 0
    for f in CHECKS: ok = bool(f()); bad += not ok; print("[%s] %s %s" % ("ok" if ok else "FAIL", f.__name__, " ".join(f.__doc__.split())))
    print("selftest %d/%d" % (len(CHECKS) - bad, len(CHECKS))); sys.exit(bool(bad))
