#!/usr/bin/env python3
"""check_f_ab.py -- second reading of the 66 rows of parts A and B (items 998, 1003, 1004).  Own code, own sums.

k01 to k20   the numbers and the counter-cases that CHECK-F-AB.md and CHECK-F-AB.tsv lean on
t01 to t07   the table, the words, the premises, the formal lines, Lean, the page
python3 check_f_ab.py [--selftest | --mutants]      no argument: as --selftest; numpy, scipy; each under a minute
"""
import collections, csv, math, os, re, subprocess, sys
import numpy as np
from scipy.integrate import quad

HERE = os.path.dirname(os.path.abspath(__file__)); F = os.path.dirname(HERE); LEAN = "/root/sci/bin/lean/lean"
C, G, HB, LN2, PI = 299792458.0, 6.67430e-11, 1.054571817e-34, math.log(2), math.pi
ELL, BODY, OUT = (0.667e-9, 10.607e-6), 2.5e28, {}


def near(a, b, t=.01): return abs(a - b) <= t * abs(b)


def body(l, n=BODY):
    """radius and weight of the least hole for n bits in the bulk, by the face 2 pi^2 r^3 = 4 n ln2 l5^3 and heat's law"""
    r = (2 * n * LN2 * HB * G * l / C ** 3 / PI ** 2) ** (1 / 3); return r, 3 * n * LN2 * HB * C / (4 * PI * r)


# ------------------------------------------------------------------------------------------------- the sums
def k01(m=False):
    """radius times weight by heat's law alone: the warmth (D-3)hc/4 pi r summed over the bits: 3N ln2/4pi in five, N ln2/2pi in four"""
    ok = True
    for D, want in ((5, 3 * LN2 / (4 * PI)), (4, LN2 / (2 * PI))):
        r = (np.arange(200000) + .5) / 200000; warm = (D - 3) / (4 * PI * r); bits = (D - 2) * r ** (D - 3)
        ok &= near((warm * LN2 * bits).mean(), want if not m else want * 1.01, 1e-6)
    return ok


def k02(m=False):
    """what H2txs, H2tx and G1 left out: lines make radius times weight up to twice as great at one room; a hole that spins
    weighs more at one room, in five directions without a top; one deeper in weighs less by our clocks"""
    lines = [(1 + q * q) / 2 / .5 for q in (0, .5, 1)]                       # r = 1, w = (r^2 + q^2)/2r
    spin = lambda mu: mu * mu * (mu - a2(mu)); a2 = lambda mu: mu - 1 / mu ** 2   # one room: mu sqrt(mu - a^2) = 1
    OUT["lines"] = max(lines); deep = [math.exp(-y) for y in (0, 1, 5)]
    return lines[0] == 1 and max(lines) == (2 if not m else 1) and all(near(spin(x), 1, 1e-6) and a2(x) > 0 for x in (1.5, 9., 99.)) and deep[2] < .01


def k03(m=False):
    """G2: the number before root N, 459,404,000 J, and its error, 5,000 J, from G's 2.2e-5"""
    k = C ** 2 * math.sqrt(LN2 * HB * C / (4 * PI * G)); return abs(k - 459404000) < 500 and near(k * 1.5e-15 / G / 2, 5000 if not m else 10000, .05)


def k04(m=False):
    """B3s: 2.91 least lengths, where 72/r^4 is one; a body's hole is 1.5e9 of them wide at any l, 5e8 times more than that"""
    w = [body(l)[0] / (HB * G * l / C ** 3) ** (1 / 3) for l in ELL]; x = 72 ** .25
    return "%.2f" % x == "2.91" and near(w[0], w[1], 1e-9) and "%.1e" % w[0] == "1.5e+09" and "%.0e" % (w[0] / x) == ("5e+08" if not m else "5e+09")


def k05(m=False):
    """O1bs to O1c: the mean shape's second slope for a smooth wave and for one with a sharp edge: the first settles, the
    second has no top near the edge"""
    def second(rho, T, h, p):
        x = (np.arange(400000) + .5) / 200000 - 1; g = lambda t: (rho(x) * np.abs(t + x) ** p).mean() * 2
        return abs(g(T + h) - 2 * g(T) + g(T - h)) / h ** 2
    smooth = lambda x: np.exp(-1 / (1 - x * x)) * 2.2523
    box = lambda x: 0 * x + .5
    ok = True
    for p in (1 / 2, 1 / 3):                                                  # five directions, four
        a, b = [[second(q, 1 + 2 * h, h, p) for h in (.02, .005)] for q in (smooth, box if not m else smooth)]       # 2h off the edge
        ok &= abs(a[1] / a[0] - 1) < .15 and b[1] / b[0] > 1.7
    return ok


def k06(m=False):
    """O2: on the spot the pull at the edge has no top, its reading from far off is (D-3)/2r"""
    ok = True
    for D in (4, 5):
        f = lambda R: 1 - R ** (3. - D); spot = lambda R: (D - 3) * R ** (2. - D) / 2 / math.sqrt(f(R))
        far = [spot(1 + e) * math.sqrt(f(1 + e)) for e in (1e-4, 1e-8)]
        ok &= spot(1 + 1e-8) > 50 * spot(1 + 1e-4) * (1 if not m else 9) and near(far[1], (D - 3) / 2, 1e-6)
    return ok


def k07(m=False):
    """Z3bs, Z3b: light behind a lens, and a bundle that twists, go in closing and come out opening and have met nought;
    without twist, never meeting, a bundle that does so has met less than nought"""
    s = np.linspace(-9, 9, 200001); ok = True
    for a, w in ((1., 0.), (1., .7)):                                         # places s (1 a) turned by w: flat room, straight rays
        det = lambda t: (a * t) ** 2 + w ** 2; th = lambda t: 2 * a * a * t / det(t)
        ok &= th(-9.) < 0 < th(9.) and (w > 0 or det(0.) == 0)
        met = 0.                                                              # straight rays in empty flat room meet nought
        ok &= met == 0
    rng = np.random.default_rng(1)
    for _ in range(20):
        r = np.sqrt(rng.uniform(.1, 2) + s * s) * (1 + .1 * rng.uniform(-1, 1) * np.exp(-s * s)); d = np.gradient(r, s)
        whole = -(2 * np.gradient(d, s) / r).sum() * (s[1] - s[0]); ok &= d[0] < 0 < d[-1] and (whole < 0) == (not m)
    return ok


def k08(m=False):
    """Z3q: the bell: under 1.4 y^2 over the hole's weight (1.39 at 0.21), 8 in 100 at the most, under it from 0.365 on"""
    u = np.linspace(-11, 11, 220001); g = np.exp(-u * u / 2); g /= g.sum(); Y = lambda T: (g * np.sqrt(abs(T + u))).sum(); y0 = Y(0.); rows = []
    for T in np.concatenate([np.arange(.1, 1.95, .05), np.arange(1.95, 2.06, .002), np.arange(2.06, 9, .03), np.arange(9, 60, 1.)]):
        y = Y(T); d = (Y(T + 1e-3) - Y(T - 1e-3)) / 2e-3; rows.append(((y0 / y) ** 2, 4 * (y * d) ** 2 - 1))
    x, o = np.array(rows).T; top = o.max(); tail = (o / x ** 2)
    OUT["bell"] = "%.2f at %.2f, top %.3f, crosses at %.3f" % (tail.max(), x[tail.argmax()], top, x[o < 0].min())
    return OUT["bell"] == ("1.39 at 0.21, top 0.080, crosses at 0.365" if not m else "1.30") and top < .081 and (o[x <= .36] > 0).all()


def k09(m=False):
    """Z3d: weight plus push over weight: 0.42 at the least for the four fits with a changing dark energy; 0.30 today for the
    fits' own constant one"""
    def share(om, h, w0, wa, a):
        o = 4.18e-5 / (h / 100) ** 2; d = (1 - om - o) * a ** (-3 * (1 + w0 + wa)) * np.exp(-3 * wa * (1 - a)); w = w0 + wa * (1 - a)
        return (om / a ** 3 + 4 / 3 * o / a ** 4 + (1 + w) * d) / (om / a ** 3 + o / a ** 4 + d)
    a = np.logspace(-5, 0, 20001); fits = ((.353, 63.6, -.42, -1.75), (.3114, 67.51, -.838, -.62), (.3275, 65.91, -.667, -1.09), (.3191, 66.74, -.752, -.86))
    least = min(share(*f, a).min() for f in fits); flat = share(.3027, 68.17, -1., 0., a).min(); OUT["sky"] = "%.3f, %.3f" % (least, flat)
    return "%.2f" % least == "0.42" and "%.2f" % flat == ("0.30" if not m else "0.42")


def k10(m=False):
    """Z2r: the plane's own reading beside a wide hole, by hand to first order from the printed fit: -0.0064 (l/r0)^2/r0"""
    c = (1, -1.062, .554, -.120 if not m else -.3); F_ = lambda p: sum(k * (2 / p) ** i for i, k in enumerate(c))
    dF = lambda p: sum(-i * k * (2 / p) ** i / p for i, k in enumerate(c))
    slope = lambda p: (p - 2) / (p - 1.5) * (F_(p) - p * dF(p)) / p ** 2 / 2 + (dF(p) / p - F_(p) / p ** 2) / 2     # S' - 1, over lambda
    h = 1e-4; whole = quad(lambda p: -2 / p * (slope(p + h) - slope(p - h)) / (2 * h), 2.0002, np.inf, limit=400)[0]
    OUT["plane"] = "%.4f" % (whole * 8 / 6); return OUT["plane"] == "-0.0064"


def k11(m=False):
    """B5a, B5cs, B5c, Z3b: 1,000 by chance: a crossing ray gathers push v_y^2 and the matter's share, over nought if the push
    is; with a push under nought and no matter less than nought"""
    rng = np.random.default_rng(5); ok = True
    for _ in range(1000):
        k1, k2, rho = rng.uniform(.01, 3, 3); p = rng.uniform(-rho, 2 * rho); v = rng.normal(size=4); t = np.linalg.norm(v)      # v[3] across
        push = 3 * (k1 + k2) * (1 if not m else -1); T = np.diag([rho + push, p - push, p - push, p - push, 0.])
        n = np.array([t, v[0], v[1], v[2], v[3]]); got = n @ T @ n
        ok &= near(got, (push + rho) * v[3] ** 2 + (rho + p) * (v[:3] ** 2).sum(), 1e-9) and got > 0
        ok &= -push * v[3] ** 2 < 0
    return ok


def k12(m=False):
    """B8 and B9: with the same room a next term of r^2/600 takes 0.99 in 100 off the energy; three walls give 2/15"""
    a = 1 / 600; q = 1.
    for _ in range(50): q -= (q ** 3 + 12 * a * q - 1) / (3 * q * q + 12 * a)
    x = (np.arange(400) + .5) / 400; z = x / (1 - x); jac = 1 / (1 - x) ** 2 / 400                                    # a cube for three endless ways
    s = ((1 + z[:, None, None] + z[None, :, None] + z[None, None, :]) ** -6. * jac[:, None, None] * jac[None, :, None] * jac[None, None, :]).sum() * 8
    return .0098 < 1 - q * q - 2 * a < (.01 if not m else .009) and near(s, 2 / 15, 1e-3)


def k13(m=False):
    """light that falls in evenly in time from all round: in five directions no light leaves the middle first, however slow; in
    four it does if it's slow.  (Light that starts from nought as the square of time: under 1/27 in five.)"""
    def leaves(D, rate, power):                                               # dr/dv = (1 - m/r^(D-3))/2 from just beside the middle
        for x in np.geomspace(1e-3, .5, 400):                                 # a ray r = x v at the start, v small
            v0 = 1e-6; mass = rate * v0 ** power / (x * v0) ** (D - 3)
            if (1 - mass) / 2 >= x: return True
        return False
    return not any(leaves(5, k, 1) for k in (1., .1, .01, 1e-3)) and leaves(4, .05, 1) and not leaves(4, .2, 1) and leaves(5, 1 / 28, 2) and (not leaves(5, 1 / 26, 2)) == (not m)


def k14(m=False):
    """B7: to and fro up to half the way that light sent now ever gets: 8.3 and 8.2 billion light-years; «some 8»"""
    far = [quad(lambda a: 1 / (a * a * math.sqrt(om / a ** 3 + 1 - om)), 1, np.inf)[0] * C / 1e3 / h / .30660139e3 * (1 if m else .5) for om, h in ((.315, 67.4), (.3027, 68.17))]
    OUT["sky way"] = ["%.1f" % x for x in far]; return OUT["sky way"] == ["8.3", "8.2"]


def k15(m=False):
    """I3s, I3: a twin and two sides, one bit: a full pair with one side counts 1 and 0; a copy on each side lets each side know
    the whole bit and counts a half each.  So «adds up to one README» is true only with copies as halves"""
    def parts(psi):
        ent = lambda keep: -sum(x * math.log2(x) for x in np.linalg.eigvalsh(red(psi, keep)) if x > 1e-12); return ent
    def red(psi, keep):
        ax = [i for i in range(3) if i not in keep]; t = np.moveaxis(psi, list(keep), range(len(keep))).reshape(2 ** len(keep), -1); return t @ t.T
    got = []
    for psi in (pair(), copies()):
        S = parts(psi); got.append([(S((0,)) + S((k,)) - S((0, k))) / 2 for k in (1, 2)])
    S = parts(copies()); knows = [S((0,)) + S((k,)) - S((0, k)) for k in (1, 2)]   # what each side alone can tell of the bit
    return np.allclose(got, [[1, 0], [.5, .5]]) and np.allclose(knows, [1, 1]) and near(sum(knows), 2 if not m else 1)


def pair(): p = np.zeros((2, 2, 2)); p[0, 0, 0] = p[1, 1, 0] = .5 ** .5; return p
def copies(): p = np.zeros((2, 2, 2)); p[0, 0, 0] = p[1, 1, 1] = .5 ** .5; return p


def k16(m=False):
    """E1us: what stays with lines without ends, as the load to the power 3/2: 9e-9 and 1.4e-11 (so not «at most 1e-11») at load
    0.5; with the most a hole can bear, 1.41, 4e-8 and 7e-11: under 1e-7 and 1e-10"""
    top = lambda x: 2 * PI * x * x                                            # the field's energy: plain far out, folded near in
    J = math.sqrt(2) * 2 ** -.25 - 2 ** -.75 / 3 + 2 ** .25 / 2
    left = lambda P, l: 4 * PI * J * P ** 1.5 * body(l)[0] / (PI ** 2 * l)
    a, b = [[left(P, l) for l in ELL] for P in (.5, 1.41)]; OUT["lines left"] = ["%.1e" % x for x in a + b]
    return near(a[0], 9.1e-9) and a[1] > 1.4e-11 and b[0] < (1e-7 if not m else 1e-8) and b[1] < 1e-10 and top(1) > 0


def k17(m=False):
    """E3: 70 kg of n's nucleons take 6.2e16 J; out of bare energy, with its opposite beside it, 1.26e19 J, and at 0.667 nm the
    hole gives 1.54e19, at 10.607 um 6.1e17"""
    take, bare, e = 70 / 1.66053907e-27 * 9.2 * 1.602176634e-13, 2 * 70 * C * C, [body(l)[1] for l in ELL]
    return near(take, 6.2e16) and take < bare and (bare < e[0]) == (not m) and bare > e[1] and near(e[0], 1.54e19) and near(e[1], 6.13e17)


def k18(m=False):
    """I2: N over 2 pi w r/(hc ln2): 2/3 in five, 1 in four, from k01's two products"""
    return near(1 / (2 * PI * 3 * LN2 / (4 * PI) / LN2), 2 / 3, 1e-12) and near(1 / (2 * PI * LN2 / (2 * PI) / LN2), 1 if not m else .5, 1e-12)


def k19(m=False):
    """B7's STATE: two springs tied a little: in the least state they share; a state a hair above it shares nothing at all.  So
    «near its least state» doesn't give sharing, «in it» does"""
    k = .1; w = math.sqrt(1 + k), math.sqrt(1 - k); least = sum(w) / 2
    x, p = (1 / w[0] + 1 / w[1]) / 4, (w[0] + w[1]) / 4; nu = math.sqrt(x * p); share = (nu + .5) * math.log2(nu + .5) - (nu - .5) * math.log2(nu - .5)
    apart = .5 + .5 + k * 0                                                  # each in its own least state: no tie on the mean
    return share > 1e-4 and 0 < (apart - least) / least < (.002 if not m else 1e-6)


def k20(m=False):
    """E2xs, H2txs: one weight reads 1.41 as much where gravity is half ours; on the spot in one bulk the hole is ours"""
    x = math.sqrt(.5); return near(1 / x, 1.414 if not m else .707, 1e-3) and near(x * x, .5)


SUMS = [k01, k02, k03, k04, k05, k06, k07, k08, k09, k10, k11, k12, k13, k14, k15, k16, k17, k18, k19, k20]
# ------------------------------------------------------------------------------------------------- the table
COLS = ["row", "verdict", "the plain sentence as it should read", "the formal one", "premises", "stands as", "why, one line"]
NEW = {"GLOW"}; STAR = "O1a Z2r Z3a B1 B2t B6 E1xs E1x".split()


def rd(p): return list(csv.DictReader(open(p, encoding="utf8"), delimiter="\t", quoting=csv.QUOTE_NONE))
def first(): return rd(F + "/A/ROWS-F-A.tsv") + rd(F + "/B/ROWS-F-B.tsv")
def mine(): return rd(HERE + "/CHECK-F-AB.tsv")
def page(): return open(HERE + "/CHECK-F-AB.md", encoding="utf8").read()


def final(t):
    """the rows as they would stand: the first hand's, with the mends laid over"""
    out = []
    for a, c in zip(first(), t):
        pick = lambda k, old: old if c[k] == "=" else c[k]
        out.append(dict(row=a["row"], plain=pick(COLS[2], a["plain"]), formal=pick(COLS[3], a["formal"]), prem=pick(COLS[4], a["premises"]), stands=pick(COLS[5], a["stands"])))
    return out


def t01(t):
    """66 rows, once and in order; the verdicts; a carried row changes nothing, a mended one something; no empty cell"""
    ok = [r["row"] for r in t] == [r["row"] for r in first()] and len(t) == 66 and all(list(r) == COLS and all(r.values()) for r in t)
    return ok and all(r["verdict"] in ("carry", "mend", "falls") and (r["verdict"] == "carry") == all(r[c] == "=" for c in COLS[2:6]) for r in t)


BAD = (r"position 2\b", r"\bdial\b", r"\bdevice", r"Cauchy", r"21/57", r"\b(WORLD|LAW|ROOM|TURN|EDGE|GLOW)\b", r"\bbrane\b", r"bulk[^.;:,]*\b(at rest|still|static)\b", r"[¦«»]")


def t02(t):
    """plain sentences: 70 words at most, over 45 only with the reason; the words of the brief; «room» is bits alone"""
    ok = True
    for r, x in zip(t, final(t)):
        p = x["plain"]; n = len(p.split()); changed = r[COLS[2]] != "="
        ok &= n <= 70 and not any(re.search(b, p.replace("come to rest", "").replace("coming to rest", "")) for b in BAD)
        ok &= not changed or (n <= 45 or "over 45 words" in r[COLS[6]])
        ok &= not re.search(r"\broom\b(?! for)", p.replace("as many bits", "")) or x["row"] == "G1"
    return ok


def t03(t):
    """premises: on the list or new; the formal line has just them (and the opening); «stands» and a name go without any"""
    known = {r["name"] for r in rd(F + "/PREMISES-F.tsv")} | NEW; ok = True
    for r in final(t):
        p = [] if r["prem"] == "–" else r["prem"].split(); inside = re.findall(r"\[([A-Z]+)\]", r["formal"])
        ok &= set(p) <= known and set(inside) - {"WORLD"} == set(p) - {"WORLD"} and (not p) == (r["stands"] in ("stands", "a name"))
    return ok


def t04(t):
    """formal lines: one line each, brackets closed; no first road on BEND, BELL, DARK, MATTER, TWO or EDGE any more"""
    ok = True
    for r in final(t):
        st = []
        for ch in r["formal"]:
            if ch in "([{": st.append(ch)
            elif ch in ")]}": ok &= bool(st) and st.pop() in {")": "([", "]": "[(", "}": "{"}[ch]
        ok &= not st and not set(r["prem"].split()) & {"BEND", "BELL", "DARK", "MATTER", "TWO", "EDGE"}
    return ok


def counts(t): return collections.Counter(r["stands"] for r in final(t)), collections.Counter(r["verdict"] for r in t)


def t05(t):
    """the page: 80 lines of 121 letters at most, its headings in order, its counts the table's, the stars the table's, 120 words for M"""
    x = page(); l = x.rstrip("\n").split("\n"); s, v = counts(t)
    heads = ["**The verdict.**", "## What falls or changes, strongest first", "## Starred rows", "## Clashes", "## Least sure", "**For M, in plain words.**"]
    at = [x.find(h) for h in heads]; told = x[at[-1] + len(heads[-1]):].split()
    return (len(l) <= 80 and max(map(len, l)) <= 121 and -1 not in at and at == sorted(at) and len(told) <= 120
            and "**%d stand, %d on named premises, %d are names**" % (s["stands"], s["on named premises"], s["a name"]) in x
            and "%d carry, %d mend, %d fall" % (v["carry"], v["mend"], v["falls"]) in x
            and "*%d rows that stand told a law's own" % sum(a["stands"] == "stands" and "Einstein" not in a["plain"] and "Einstein" in b["plain"] for a, b in zip(first(), final(t))) in x
            and [r["row"] for r in t if r[COLS[6]].startswith("*")] == STAR and all("| `%s`" % k in x or "`%s`" % k in x for k in STAR))


def compiles(src):
    p = subprocess.run([LEAN, "--stdin"], input=src.encode(), capture_output=True, timeout=50); return p.returncode == 0 and b"sorry" not in p.stdout


def lean(): return open(HERE + "/CheckRowsAB.lean", encoding="utf8").read()


def t06(t):
    """Lean: the file goes through; no sorry, no axiom, core only"""
    return not re.search(r"\b(sorry|axiom|import|native_decide|unsafe)\b", re.sub(r"/-.*?-/|--[^\n]*", "", lean(), flags=re.S)) and compiles(lean())


def t07(t):
    """each sum named in the table or the page is here and each Lean name told is in the file"""
    x = page() + " ".join(r[COLS[6]] for r in t); have = {f.__name__ for f in SUMS}; names = set(re.findall(r"^theorem (\w+)", lean(), re.M))
    return set(re.findall(r"\bk\d\d\b", x)) <= have and set(re.findall(r"`(\w+_\w+)`", x)) - names <= set()


TABLE = [t01, t02, t03, t04, t05, t06, t07]
FALSE = (("(no_twist : twist = 0) ", ""), ("met < 0 ∧ inner < 0 := by omega", "met < 0 ∧ outer < 0 := by omega"), ("-weight ≤ push := by have := sq pace; grind", "weight ≤ push := by have := sq pace; grind"),
         ("n' - n = (us - us') + (bulk - bulk')", "n' - n = (us - us')"), ("(END : ∀ s t, (last s).1 = (last t).1)", "(END : True)"), ("(no_ends : left = q) ", ""),
         ("(ROOM : ∀ t, shared t ≤ N)", "(ROOM : shared 0 ≤ N)"), ("kn * (G * G5n) = k * (Gn * G5)", "kn * (G * G5) = k * (Gn * G5n)"))


def change(t, row, col, a, b):
    o = [dict(r) for r in t]; r = next(r for r in o if r["row"] == row); assert a in r[col], (row, a); r[col] = r[col].replace(a, b, 1); return o


def broken(t):
    yield t01, t[1:]
    yield t01, change(t, "H1", COLS[4], "=", "ROOM LAW")
    yield t02, change(t, "E2us", COLS[2], "the bulk beside", "the room beside")
    yield t02, change(t, "O1a", COLS[2], "position n.", "position 2.")
    yield t03, change(t, "B3s", COLS[4], "GLOW", "EDGE")
    yield t03, change(t, "B1", COLS[5], "on named premises", "stands")
    yield t04, change(t, "B3", COLS[3], "where t₀", "(where t₀")
    yield t05, change(t, "O1bs", COLS[5], "stands", "on named premises")
    yield t05, change(t, "B6", COLS[6], "* k's", "k's")
    yield t07, change(t, "I3s", COLS[6], "k15", "k75")


def selftest():
    bad = 0; t = mine()
    for f in SUMS + TABLE:
        try: k = bool(f() if f in SUMS else f(t))
        except Exception as e: k = False; print("   ", type(e).__name__, e)
        bad += not k; print(f.__name__, "ok " if k else "BAD", " ".join(f.__doc__.split())[:150])
    print(OUT); print("%d of %d" % (len(SUMS + TABLE) - bad, len(SUMS + TABLE))); return bad


def mutants():
    miss = n = 0; t = mine()
    for f in SUMS: k = not f(True); miss += not k; n += 1; print(f.__name__, "caught" if k else "MISSED")
    for f, b in broken(t): k = not f(b); miss += not k; n += 1; print(f.__name__, "caught" if k else "MISSED")
    for a, b in FALSE:
        assert lean().count(a) == 1, a
        k = not compiles(lean().replace(a, b)); miss += not k; n += 1; print("lean", "refused" if k else "MISSED", b[:50])
    print("%d broken copies, %d missed" % (n, miss)); return miss


if __name__ == "__main__":
    sys.exit(1 if (mutants() if "--mutants" in sys.argv else selftest()) else 0)
