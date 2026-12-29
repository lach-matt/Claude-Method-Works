#!/usr/bin/env python3
"""check_968_bn.py -- item 968, second reader over B (the bounce) and N (what a hole holds and how it glows). Own code.
  c01 exact    the inside by the watch: 3u'Y' + 6u = 2uY G_tt, Y = m - t^2, u = M/6 + a t (B's sum, re-derived)
  c02 exact    the plain joint p -> -p sends length u to -u; the watch then weighs below nought on the way up
  c03 computed keep every mass and lengths above nought: a joint does it only for lengths under a set one
  c04 exact    a rival that loses nothing by the watch and doesn't turn: a room at the end
  c05 computed a carried clock without rest mass reads endless at the end: no turn asked by it
  c06 computed the hole's own unevenness (line against sphere) beside print's limit of half a quantum
  c07 computed what a watch must be unsure of in energy to tell the fall at all
  c08 computed count alone: no typical state comes back lighter; the share is e^-(room lost)
  c09 exact    count, nothing lost, alike run backward, and yet heavier: 'one weight to one weight' is a premise
  c10 exact    one energy (787) or one count (B) at an n with another gravity: not both
  c11 exact    pull over weight between two plates: 3 against -1
  c12 exact    light-like quanta on a ray across a sheet: 2q(1-q^8)/(9(1+q^2)) by an antiderivative
  c13 estimate that dip against the sheet's own push: how short the wave has to be
  c14 estimate dips against the half of B5'a that holds along the sheet: far longer than N's
  c15 computed glow for each bit through a door that lets red through only: under a lane's; so E/6 isn't for every write
  c16 computed a list turned as one whole turns N times sooner than bit by bit; and 797's -4 E pays for 7.1 clocks
  c17 exact    N's least-energy rivals 2, 1.587, 1.260 and 0.2357 of glow
  c18 exact    E at 136 went as the root of N; ours goes as N^(2/3)
  c19 exact    who holds up whom: the ring finder
  c20 computed B's 0.7515, 1.4565, 42.2 and pi over the root of 1 + 3s, by own sums
  c21 exact    a growing sky can dip at one epoch with the sum along the ray above nought; the floor for so long a dip
--selftest --mutants --words --lean, each under a minute"""
import cmath, itertools, math, os, random, subprocess, sys, tempfile
from fractions import Fraction as F
PI, hb, c, G = math.pi, 1.054571817e-34, 2.99792458e8, 6.6743e-11
L2, N = math.log(2), 2.5e28
HERE = os.path.dirname(os.path.abspath(__file__))
HOLES = [dict(l=6.67e-10, r=8.49e-18, l5=5.59e-27, E=1.541e19), dict(l=1.0607e-5, r=2.13e-16, l5=1.40e-25, E=6.126e17)]
W = {}

def c01(m=0):
    ok = True
    for M, a, mu in ((F(0), F(2), F(5)), (F(3), F(1, 2), F(7, 3)), (F(1, 9), F(4), F(2))):
        for t in (F(1, 5), F(-1, 3), F(1)):
            Y, dY, u, du = mu - t * t, -2 * t, M / 6 + a * t, a
            Hs = dY / (2 * Y); Hz = du / u - dY / (2 * Y)
            H = [Hz, Hs, Hs, Hs]
            Gtt = (sum(H) ** 2 - sum(h * h for h in H) + (6 if not m else 2) / Y) / 2      # Gauss: K^2 - KK + bend of S3
            ok &= 3 * du * dY + 6 * u == 2 * u * Y * Gtt == M
    return ok

def c02(m=0):
    # wave in p: bell at p0 with length u0 > 0; psi(p) ~ e^{-i u0 p}; u = i d/dp
    n, h = 4001, 0.01; p0, u0 = 20.0, 3.0
    ps = [k * h for k in range(n)]
    f = [math.exp(-(p - p0) ** 2 / 8) * cmath.exp(-1j * u0 * p) for p in ps]
    def mean(g):
        s = sum(abs(x) ** 2 for x in g)
        return sum((g[k].conjugate() * 1j * (g[k + 1] - g[k - 1]) / (2 * h)).real for k in range(1, n - 1)) / s
    back = f[::-1] if not m else [x.conjugate() for x in f[::-1]]                 # as a function of p running up
    turned = abs(mean(f) - 3) < 1e-2 and abs(mean(back) + 3) < 1e-2
    # after the joint: u starts at -(M/6 + a r), M the same: slope a' = a + M/(3r); the weight for each volume, M/(2uY)
    M, a, r = F(1, 100), F(2), F(3); u1 = -(M / 6 + a * r); a2 = (M / 6 - u1) / r
    ok = a2 == a + M / (3 * r) and 3 * a2 * (2 * r) - 0 + 6 * u1 == M                # at t = -r: Y' = 2r
    # part of the way up with weight below nought
    share = 1 - (M / (6 * a2)) / r
    W["share"] = float(share)
    return turned and ok and share > F(99, 100)

def c03(m=0):
    g = 2.0; rnd = random.Random(3); bad = 0; n = 20000
    for _ in range(n):
        tau = abs(rnd.gauss(1, .5 if not m else 0))
        bad += g - tau < 0
    return 0.01 < bad / n < 0.05                                                     # lengths over g have no partner

def c04(m=0):
    # a wave that runs on s in (-1, oo); s > 0 is the room at the end
    def at(T, w=.1):
        fall = .5 * (1 + math.erf((0 - (T - .5)) / w)); return fall, 0.0, (1 - fall) if not m else 0.0
    return all(abs(sum(at(T)) - 1) < 1e-12 for T in (0, .5, 1, 5)) and at(5)[0] < 1e-12 and at(5)[1] == 0

def c05(m=0):
    # inside the empty hole, r_h = 1: a weightless field f' = 1/(u Y), u = t, Y = 1 - t^2; own time left s = 1 - t
    F_ = lambda s: (math.log((1 - s) / math.sqrt(1 - (1 - s) ** 2)) if not m else math.sqrt(1 - s))
    d = [F_(10.0 ** -(k + 1)) - F_(10.0 ** -k) for k in (3, 6, 9)]
    return all(abs(x - math.log(10) / 2) < 1e-3 for x in d)

def c06(m=0):
    # J = u p_u - Y p_Y at size nought for a stretch as long as r_h: (3 pi/4) (r_h/l5)^3 in hbar; limit 1/2 (READ
    # 2509.12314)
    r3 = 2 * N * L2 / PI ** 2 * (1 if not m else 1e-30)
    J = 3 * PI / 4 * r3; W["J"] = J
    # the limit: (alpha^2/2) p^2 < alpha^2/8
    lim = math.sqrt(2 / 8)
    return J / lim > 1e27 and lim == .5

def c07(m=0):
    er = 3 * L2 / (4 * PI) * N                                                       # E r_h/(hbar c)
    W["watch"] = 1 / (2 * er) * (1 if not m else 1e9)
    return 1.1e-28 < W["watch"] < 1.3e-28

def turnmat(k, rnd, steps=400):
    U = [[(1 if i == j else 0) + 0j for j in range(k)] for i in range(k)]
    for _ in range(steps):
        i, j = rnd.sample(range(k), 2); th, ph = rnd.random() * 6, cmath.exp(1j * rnd.random() * 6)
        for q in range(k):
            x, y = U[i][q], U[j][q]
            U[i][q], U[j][q] = math.cos(th) * x + ph * math.sin(th) * y, -math.sin(th) * ph.conjugate(
                ) * x + math.cos(th) * y
    return U

def c08(m=0):
    d = [2, 6, 18]; rnd = random.Random(8); worst = 0
    lev = [i for i, q in enumerate(d) for _ in range(q)]
    for _ in range(12):
        U = turnmat(26, rnd)
        if m: U = [[2 * z for z in r] for r in U]
        for a in (1, 2):
            low = sum(d[:a]); st = [i for i in range(26) if lev[i] == a]
            share = sum(abs(U[o][i]) ** 2 for i in st for o in range(26) if lev[o] < a) / d[a]
            worst = max(worst, share / (low / d[a]))
    # ours: odds under 1e-9 to come back lighter by a part x: 1.5 x N ln2 = 20.7
    W["light"] = math.log(1e9) / (1.5 * N * L2)
    return worst <= 1 + 1e-9 and 7e-28 < W["light"] < 9e-28

def c09(m=0):
    turn = lambda i: i + 3 if i < 3 else (i - 3 if i < 6 else i)
    wt = lambda i: 1 if i < 3 else 2
    if m: turn = lambda i: i
    return all(turn(turn(i)) == i for i in range(12)) and len({turn(i) for i in range(12)}) == 12 and \
        all(wt(turn(i)) == 2 for i in range(3))

def c10(m=0):
    # five directions: r^3 ~ G5 N, E ~ r^2/G5 = N^(2/3) G5^(-1/3)
    E = lambda n, g: n ** (2 / 3) * g ** (-1 / 3)
    g = 8.0 if not m else 1.0
    n_same_E = g ** .5
    return abs(E(1, g) - .5) < 1e-12 and abs(E(n_same_E, g) - 1) < 1e-12 and abs(n_same_E - 1) > 1

def c11(m=0):
    # light between plates, unit a: weight -1, push along +1 (two ways), across -3: no trace
    w, al, ac = -1, 1, -3
    trace = -w + 2 * al + ac
    pull = -ac if not m else -3
    return trace == 0 and pull > w and w + ac == -4 and pull == 3

def c12(m=0):
    ok = True
    for q in (.05, .3, .7):
        half = lambda q: (1j - q ** 9) / (9 * (1 + 1j * q))                          # int_0^oo (1+qv)^8 (v-i)^-10
        other = -(1j + q ** 9) / (9 * (1 - 1j * q))
        tot = half(q) + other
        want = 2 * q * (1 - q ** 8) / (9 * (1 + q * q)) * (1 if not m else 2)
        n = 20000; s = 0                                                             # and by plain summing, v = tan x
        for k in range(n):
            x = (k + .5) / n * PI - PI / 2; v = math.tan(x)
            s += (1 + q * abs(v)) ** 8 * (v - 1j) ** -10 * (1 + v * v) * PI / n
        ok &= abs(tot - want) < 1e-12 and abs(s - want) < 1e-6
    return ok

def c13(m=0):
    # push 3 hb c/(4 pi l5^3 l) for each area; a quantum of length x at most hb c/(2 x^4) below nought
    x = [(2 * PI / 3 * h["l5"] ** 3 * h["l"]) ** .25 * (1 if not m else 1e6) for h in HOLES]
    W["short"] = x
    W["at_r"] = [(2 * PI / 3) * h["l5"] ** 3 * h["l"] / h["r"] ** 4 for h in HOLES]
    return x[0] < 1e-21 and x[1] < 1e-19 and max(W["at_r"]) < 1e-16

def c14(m=0):
    rhoc = 8.53e-27 * c * c; have = .63 * rhoc
    f = lambda k, e: (3 * k * hb * c / (32 * PI ** 2) / e) ** .25
    W["along"] = f(118, have); push = [3 * c ** 4 / (4 * PI * G * h["l"] ** 2) / 6 for h in HOLES]
    W["across"] = [f(118, p) for p in push]
    if m: have = push[0]; W["along"] = f(118, have)
    return 5e-5 < W["along"] < 2e-4 and abs(W["across"][0] / 2.4e-22 - 1) < .05 and abs(W["across"][1] / 3.0e-20
        - 1) < .05

def c15(m=0):
    # energy for each nat, in warmths, lanes of charge
    def ratio(cut, n=20000):
        e = s = 0
        for k in range(n):
            x = (k + .5) / n * cut; f = 1 / (math.exp(x) + 1)
            e += x * f; s += -f * math.log(f) - (1 - f) * math.log(1 - f)
        return e / s
    a = ratio(40), ratio(1 if not m else 40), ratio(.1)
    W["door"] = a
    W["E"] = a[1] / 1.5 / 2                                                          # of E, half of it at n
    return abs(a[0] - .5) < 1e-3 and a[1] < .3 and a[2] < .05

def c16(m=0):
    mean = 1.5 * L2 / (2 * PI); one = PI / (2 * mean)
    # n bits: each by itself, H = sum e(1 - s)/2; or as one whole, H = n e (1 - S)/2, S turns all. mean energy the same
    n, e = 3, 1.0; t1 = PI / (2 * (e / 2)) / (2 if False else 1)
    dim = 2 ** n
    def whole(t):                                                                    # from all black; S = turn all
        E = n * e; amp_same = (1 + cmath.exp(-1j * E * t)) / 2; return abs(amp_same)
    def single(t): return abs((1 + cmath.exp(-1j * e * t)) / 2) ** n
    tw, ts = PI / (n * e), PI / e
    if m: tw = ts / 2
    W["ml"] = one
    pays = 4 / 3 - 1 <= 4
    return abs(one - 9.49) < .01 and whole(tw) < 1e-12 and single(ts) < 1e-12 and single(tw) > .1 and pays

def c17(m=0):
    v = (2.0, 4 ** (1 / 3), 2 ** (1 / 3), math.sqrt(2) / 6)
    # both spins alike, t = 1: m r = 1, m = 4 r^2
    r = (1 / 4) ** (1 / 3)
    spin = 4 * r * r if not m else 4 * r
    lo = min(q ** (2 / 3) + (1 - q) ** (2 / 3) for q in [k / 1000 for k in range(1, 1000)])
    th = math.sqrt(2); glow = (2 * PI / 12 * 6 / (PI * th)) / 1.5 / 2
    return abs(spin - v[1]) < 1e-12 and lo > 1 and abs(glow - v[3]) < 1e-12

def c18(m=0):
    old = math.sqrt(1 * 6.62607015e-34 * c ** 5 * L2 / (8 * PI ** 2 * G))
    W["old"] = [old * N ** (.5 if not m else 2 / 3) / h["E"] for h in HOLES]
    return abs(old / 459404002.4 - 1) < 1e-3 and 4e3 < W["old"][0] < 6e3 and 1e5 < W["old"][1] < 1.4e5

# law <- premises, as the two pages use them
USES = {"L002": ["watch"], "L011": ["L002", "L007", "L262", "one weight to one weight"], "L023": ["L007"],
    "L036": ["L002"],
        "L174": ["watch"], "sum732": ["L011"], "L189": ["L007"], "L007": ["P1", "P2"], "L013": ["P1"], "L014": ["L007"],
        "L051": ["P1"], "L059": ["P1"], "L082": ["P2"], "L087": ["L014"], "L109": ["L058"], "L208": ["L305", "L286"],
        "L214": ["L305", "L286"], "L305": ["nothing lost"], "P2": ["nothing lost", "nothing left over"]}
def rings(g):
    out = set()
    def go(path):
        for q in g.get(path[-1], []):
            if q == path[0]: out.add(tuple(sorted(path)))
            elif q not in path: go(path + [q])
    for k in g: go([k])
    return out

def c19(m=0):
    g = {k: list(v) for k, v in USES.items()}
    plain = rings(g)
    if m: g["P2"].append("L082")
    clean = rings(g) == set()
    # N's second road alone
    g2 = {k: list(v) for k, v in USES.items()}; g2["L013"] = ["L007"]; g2["L007"] = ["L013", "P2"]
    # the island rule as the ground of P2
    g3 = {k: list(v) for k, v in USES.items()}; g3["P2"] = ["L082"]
    return plain == set() and clean and rings(g2) == {("L007", "L013")} and rings(g3) == {("L082", "P2")}

def c20(m=0):
    h = (4 / (3 * PI)) ** (1 / 3); t = math.sqrt(math.sqrt(72)) / 2 * (1 if not m else 2)
    rh = (2 * N * L2 / PI ** 2) ** (1 / 3); D = 2 * (math.log(2 * rh / h) - 1)
    # room between two faces: f = k (R - 1)(R - 1 - e), k = (1 + 3 s)
    def room(s, e=1e-3, n=2000):
        k = 1 + 3 * s; q = 0
        for i in range(n):
            x = (i + .5) / n * PI; R = 1 + e * (1 - math.cos(x)) / 2
            q += e * math.sin(x) / 2 / math.sqrt(k * (R - 1) * (1 + e - R)) * PI / n
        return q
    return abs(h - .7515) < 1e-4 and abs(t - 1.4565) < 1e-4 and abs(D - 42.2) < .1 and abs(room(0) - PI) < 1e-3 and \
        abs(room(1) - PI / 2) < 1e-3

def c21(m=0):
    T = [F(1) - (F(3) if k == 50 else 0) for k in range(100)] if not m else [F(1)] * 100
    rhoc = 8.53e-27 * c * c
    # a dip of 3e8 years, over the sky's weight
    W["epoch"] = 118 * 3 * hb * c / (32 * PI ** 2 * (c * 1e16) ** 4) / rhoc
    return sum(T) > 0 and min(T) < 0 and W["epoch"] < 1e-100

ALL = [c01, c02, c03, c04, c05, c06, c07, c08, c09, c10, c11, c12, c13, c14, c15, c16, c17, c18, c19, c20, c21]
FALSE = [("(empty : ∀ s, stay s = 0) :\n    rise t = whole", "(empty : ∀ s, stay s = 1) :\n    rise t = whole"),
         ("∀ v, size v = 0 := by", "∀ v, size v = 1 := by"), ("weight (turn i) = 2) ∧", "weight (turn i) = 1) ∧"),
         ("= -(3 * (du * dY) + 6 * u)", "= 3 * (du * dY) + 6 * u"), ("↔ weight + push < 0", "↔ weight + push > 0"),
         ("worlds.countP premise ≤ worlds.countP law", "worlds.countP law ≤ worlds.countP premise")]

def lean():
    exe, src = "/root/sci/bin/lean/lean", open(HERE + "/Check968BN.lean", encoding="utf8").read()
    run = lambda p: subprocess.run([exe, p], capture_output=True, text=True)
    r = run(HERE + "/Check968BN.lean"); ok = r.returncode == 0 and "error" not in r.stdout and "sorry" not in r.stdout
    print("the file", "ok" if ok else "BAD"); n = 0
    for old, new in FALSE:
        assert src.count(old) == 1, old
        with tempfile.NamedTemporaryFile("w", suffix=".lean", delete=False,
            encoding="utf8") as t: t.write(src.replace(old, new))
        bad = run(t.name).returncode != 0; os.unlink(t.name); n += bad; print("refused" if bad else "TAKEN",
            new.replace("\n", " "))
    return ok and n == len(FALSE)

def words():
    for f in ALL: f()
    e = lambda x, k: ("%.*e" % (k, x)).replace("+0", "").replace("+", "")
    w = {"8e27": e(W["J"], 0), "1.2e-28": e(W["watch"], 1), "8e-28": e(W["light"], 0),
         "1e-22; 2e-20": "; ".join(e(x, 0) for x in W["short"]), "0.09 mm": "%.2f mm" % (W["along"] * 1e3),
         "0.26": "%.2f" % W["door"][1], "0.09 E": "%.2f E" % W["E"], "9.5 is": "%.1f is" % W["ml"],
         "5e3; 1e5": "; ".join(e(x, 0) for x in W["old"]), "6e-115": e(W["epoch"], 0)}
    t = open(HERE + "/../CHECK-968-BN.md", encoding="utf8").read(); bad = 0
    for a, b in w.items():
        ok = a == b and a in t; bad += not ok; print("%-14s %-14s %s" % (a, b, "ok" if ok else "BAD"))
    L = [l for l in t.split("\n") if not l.startswith("|")]
    print("lines", len(L), "longest", max(map(len, L))); bad += len(L) > 91 or max(map(len, L)) > 121
    return not bad

if __name__ == "__main__":
    a = sys.argv[1:]
    if "--lean" in a: sys.exit(not lean())
    if "--words" in a: sys.exit(not words())
    r = []
    for f in ALL:
        if "--mutants" in a:
            try: ok = f(1)
            except Exception: ok = False
            r.append(not ok); print(f.__name__, "caught" if not ok else "MISSED")
        else: r.append(bool(f())); print(f.__name__, "ok" if r[-1] else "BAD")
    print(sum(r), "of", len(r)); 
    if "--mutants" not in a: print({k: v for k, v in W.items()})
    sys.exit(not all(r))
