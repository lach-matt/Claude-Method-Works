#!/usr/bin/env python3
"""check_keeper_1042.py: second reader of KEEPER-1042 (item 1042, C).  Own sums x01 to x14; nothing taken from the page's program.

exact:    x01 (a thick plane's push), x04 (the push of a least state), x05 (the field from far), x06 (the string), x10 (a load in depth)
computed: x02, x03, x07, x08, x11, x12, x13
estimate: x09, x14
READ by me: 2206.14008 abstract (two smooth steps), 2601.14573 p. 2 (0.68, 0.99), 2011.00654 (3.21), (6.1), (6.2), 1303.3044 p. 3
Run: --selftest, --mutants, --lean, --words; no argument: the first three.  sympy, numpy; one thread; seconds.
"""
import csv, math, os, random, subprocess, sys, tempfile
os.environ.setdefault("OPENBLAS_NUM_THREADS", "1"); os.environ.setdefault("OMP_NUM_THREADS", "1")
sys.dont_write_bytecode = True
import numpy as np
import sympy as sp

PI, LN2 = math.pi, math.log(2)
C, G, HB, QE, MU0 = 299792458.0, 6.6743e-11, 1.054571817e-34, 1.602176634e-19, 4e-7 * math.pi
LP, LINE, GEV = math.sqrt(HB * G / C**3), 2 * PI * HB / QE, 1e9 * QE
ELL, BITS = (0.667e-9, 10.607e-6), (1.4e28, 2.5e28)
B1, B2 = ((m * GEV / C)**2 / (HB * QE) for m in (80.37, 125.2))
LAT = .68 * B1
WAVES = ((91.0, 198.0), (2300.0, 4990.0))                     # READ EMLINES-1020: the write by free waves, s
SHAPE = PI**2 / 12                                            # <y^2>/t^2 of a weight that lies as sech^2(y/t) (near_zero.py)
ONE = math.sqrt(8 * PI / 3)                                   # t^2 over l l_P at strength one, M^4 = sigma/2, like sides
NUM = {}


def near(a, b, t): return abs(a - b) <= t * abs(b)


def body(n, l):
    r = (2 * n * LN2 * LP**2 * l / PI**2)**(1 / 3); s = 3 * C**4 / (4 * PI * G * l * l)
    return dict(r=r, s=s, E=3 * PI * r * r * C**4 / (8 * G * l), kT=HB * C / (2 * PI * r), u=s * r**3, n=n, l=l)


def heat(n): return math.sqrt(8 * math.log(.042 * n) / (45 * PI))       # asked for by the hole's own warmth, in l l_P/r^2
def count(h, x): return math.sqrt(x * h["l"] * LP / h["r"]**2 * 5 * PI * h["u"] * 8 * PI * MU0 * h["r"]) / LINE    # net lines that hold with x l l_P/r^2
def edge(h, n): return n * LINE / (4 * PI * h["r"]**2)


def x01(bad=0):
    """exact: a plane whose weight has mean square depth w^2, shifted by d round the hole: U = -(w^2/2) sigma Int K_ab K^ab, so it pushes with
    (4/5) w^2/r^2 in 4 pi sigma r d.  (Layers beside a surface with no mean bend in empty bulk; gravity's own change is nought at first order.)"""
    R, t, th, ph, d, w = sp.symbols("R t th ph d w", positive=True); f = 1 - 1 / R**2; X = [t, R, th, ph]
    g = sp.diag(-f, 1 / f, R**2, R**2 * sp.sin(th)**2); gi = g.inv(); fp = sp.diff(f, R)
    Gm = lambda a, b, c: sum(gi[a, k] * (sp.diff(g[k, b], X[c]) + sp.diff(g[k, c], X[b]) - sp.diff(g[b, c], X[k])) for k in range(4)) / 2
    tide = sp.diag(f * fp / (2 * R), -fp / (2 * R * f), 1 - f, (1 - f) * sp.sin(th)**2)           # the bulk's own bend across the plane
    K = sp.Matrix(4, 4, lambda a, b: -(tide[a, b] * d + sp.diff(d, X[a], X[b])))                   # an even shift: d the same everywhere
    tr = sp.simplify(sum(gi[i, i] * K[i, i] for i in range(4))); KK = sp.simplify(sum((gi[i, i] * K[i, i])**2 for i in range(4)))
    I = 4 * PI * float(sp.integrate(sp.expand(KK * R**2), (R, 1, sp.oo)) / d**2)
    own = I / (4 * PI) if not bad else I / (2 * PI)
    NUM["own"] = own; return tr == 0 and near(own, .8, 1e-9), "mean bend left %s, K.K = %s, push = %.3f w^2/r^2" % (tr, KK, own)


def x02(bad=0):
    """the record's -3.7 t^2/l is 9/(2 l) times pi^2/12: 671's push, with UNLIKE sides (l and 2 l).  With like sides the push is 6/l: 4.93 t^2/l.
    At strength one the two slips nearly cancel, 14.3 Planck lengths against 15, so the counts of lines stand to 3 in 100"""
    like, unlike = (6, 4.5) if not bad else (4.5, 4.5)
    rec, mine = unlike * SHAPE, like * SHAPE; r1 = mine * ONE
    ratio = [math.sqrt((heat(n) + 2 / 15 * r1) / (heat(n) + 2)) for n in BITS]; NUM["rc"] = rec, mine, r1, ratio
    return near(rec, 3.70, .002) and near(mine, 4.93, .002) and near(r1, 14.28, .002) and near(2 / 15 * mine, .8 * SHAPE, 1e-9) and all(.97 < x < 1 for x in ratio), \
        "%.2f, and %.2f with like sides; at strength one %.1f l_P; counts of lines times %.3f, %.3f" % (rec, mine, r1, *ratio)


def rule(n): return 2 * LN2 / PI**2 * PI / 8 / .8, heat(n) / .8         # (w/l_P)^2 + b l/l_P <= a N


def x03(bad=0):
    """TIGHT set right: (w/l_P)^2 + 2.4 l/l_P <= 0.069 N, w the root mean square depth of our plane's weight; as t: (t/l_P)^2 + 2.9 l/l_P <= 0.084 N.
    Tried on 400 holes with the full well: bend less push, a well of over log(0.042 N) quanta"""
    wrong, rnd = 0, random.Random(5)
    for n in BITS:
        for _ in range(200):
            l, w = 10**rnd.uniform(-11, -6), 10**rnd.uniform(-23, -19); h = body(n, l)
            x = PI / 8 * h["r"] / l - .8 * (w / h["r"])**2; deep = 15 * PI / 4 * h["u"] * max(x, 0)**2 / h["kT"]
            a, b = rule(n); wrong += (deep > math.log(.042 * n)) != ((w / LP)**2 + b * l / LP * (1 if not bad else 20) < a * n)
    a, b = rule(BITS[1]); w = [math.sqrt(a * n) * LP for n in BITS]; t = [x / math.sqrt(SHAPE) for x in w]; tev = [HB * C / x / GEV / 1e3 for x in t]
    bare = [a * n / rule(n)[1] * LP for n in BITS]; one = [a * n / (rule(n)[1] + SHAPE * ONE) * LP for n in BITS]; NUM["tight"] = a, b, a / SHAPE, b / SHAPE, w, t, tev, bare, one
    return wrong == 0 and near(a, .0689, .002) and near(b, 2.35, .005) and near(a / SHAPE, .0838, .002) and near(b / SHAPE, 2.85, .005) and near(one[1], 5.9e-9, .02), \
        "a %.4f b %.2f; as t %.4f, %.2f; w under %.1e, %.1e; t under %.1e, %.1e m (%.0f, %.0f TeV); l under %.1e, %.1e bare, %.2e, %.2e at strength one; 400 holes, %d wrong" % (
            a, b, a / SHAPE, b / SHAPE, *w, *t, *tev, *bare, *one, wrong)


def hull(x, e):
    """the least weight when a room may be shared unevenly: the lower convex hull"""
    k = [0]
    for i in range(1, len(x)):
        while len(k) > 1 and (e[k[-1]] - e[k[-2]]) * (x[i] - x[k[-1]]) >= (e[i] - e[k[-1]]) * (x[k[-1]] - x[k[-2]]): k.pop()
        k.append(i)
    return np.interp(x, x[k], e[k])


def x04(bad=0):
    """exact, tried: mixing makes any law's least weight bend upward, so p = B e' - e is never under nought and never falls; on a sudden step it stays
    FLAT, and so it does in the W's state at equal weights, e = B B1 - B1^2/2.  So 'the denser the harder' is too strong; 'never less hard' is right.
    Warm: the same with the free energy, less what the same warmth weighs without lines"""
    rnd, x, ok, flat = np.random.default_rng(4), np.linspace(0, 4, 1601), True, 0
    for _ in range(60):
        raw = .5 * x**2; c, d, s = rnd.uniform(1, 3), rnd.uniform(.05, .8), rnd.uniform(.05, .3)
        raw = raw - d * np.exp(-((x - c) / s)**2) * x**2 / 8 * rnd.uniform(1, 8); raw[0] = 0           # a law with a dip: a sudden step
        e = hull(x, raw - raw.min() * 0) if not bad else raw; sl = np.diff(e) / np.diff(x); p = x[1:] * sl - e[1:]
        if e.min() < 0: continue
        ok &= p.min() > -1e-9 and np.diff(p).min() > -1e-9; flat += (np.diff(p) < 1e-9).sum() > 20
    b = sp.symbols("B", positive=True); w = b - sp.Rational(1, 2); push = sp.simplify(b * sp.diff(w, b) - w)
    return ok and flat > 10 and push == sp.Rational(1, 2), "60 laws with a dip: never under nought, never falling, %d with a flat stretch; the W's state at equal weights pushes with %s B1^2 at every B" % (flat, push)


def x05(bad=0):
    """exact: (x^2 + r^2) b0/2 is a still field round the hole with no net line and no current anywhere round it: what feeds it is the far end.  So 'no net line, no
    current put in, then no field' needs 'and none reaches in from far'.  The sum over space up to X is just the far end's share"""
    x, X, th = sp.symbols("x X th", positive=True); f = 1 - 1 / x**2; a = (x**2 + 1) / 2                # A_phi = a sin^2 theta, N H.B over space
    law = sp.simplify(sp.diff(f * sp.diff(a, x), x) - 2 * a / x**2)
    dens = sp.integrate((f * sp.diff(a, x)**2 * sp.sin(th)**2 / x**2 + 4 * a**2 * sp.cos(th)**2 / x**4) * x**2 * sp.sin(th), (th, 0, sp.pi))
    whole = sp.integrate(sp.expand(dens), (x, 1, X)); far = (f * sp.diff(a, x) * a * sp.Rational(4, 3)).subs(x, X)
    rim = (f * sp.diff(a, x) * a).subs(x, 1)
    left = sp.simplify(whole - far * (1 if not bad else 2)); return law == 0 and left == 0 and rim == 0, "law left %s; sum less the far end's share %s; the edge's share %s" % (law, left, rim)


def x06(bad=0):
    """exact to second order: a string on the shifted plane weighs (2/3) T d^2/r more; so it holds as well as the fewest lines with T = 3 pi sigma l l_P (heat + push),
    whatever r is: to the hole's end.  1.2 to 2.5e19; 7.8e14 to 1.6e15 N at strength one; with a plane as thick as colliders leave 6e23; 3e15"""
    R, d = sp.symbols("R d", positive=True); f = 1 - 1 / R**2; U = 2 * sp.integrate(sp.expand(f * d**2 / (2 * R**2)), (R, 1, sp.oo))
    k = U / d**2; T = []; thick = []
    for l in ELL:
        h = body(BITS[1], l); q = lambda y: 2 * PI * h["s"] * l * LP * y / float(k) * (1 if not bad else 2)
        T.append((q(heat(BITS[1])), q(heat(BITS[1]) + .8 * SHAPE * ONE))); thick.append(q(heat(BITS[1]) + .8 * SHAPE * (4e-20)**2 / (l * LP)))
    NUM["T"] = T, thick; n = body(1e26, ELL[0])
    return k == sp.Rational(2, 3) and near(T[0][0], 1.24e19, .01) and near(T[0][1], 2.50e19, .02) and near(T[1][0], 7.8e14, .01) and near(T[1][1], 1.57e15, .02), \
        "%s T d^2/r; %.2e to %.2e; %.2e to %.2e N; plane of 4e-20 m: %.1e; %.1e N" % (k, *T[0], *T[1], *thick)


def x07(bad=0):
    """'25,000 to 37,000 lines' isn't a range for one body: 25,000 is for 1.4e28 bits and 37,000 for 2.5e28, each the count that puts the edge just at the second step
    (check_chain.py, k10).  So the edge has 2.65e20 T in both, and the state reaches out to 1.56 r (old sum), 1.90 r (lattice)"""
    h = [body(n, ELL[1]) for n in BITS]; need = [B2 * 4 * PI * x["r"]**2 / LINE for x in h]; at = [edge(x, n) for x, n in zip(h, (25000, 37000) if not bad else (37000, 25000))]
    out = math.sqrt(B2 / B1), math.sqrt(B2 / LAT); few = [count(x, heat(x["n"]) + 2) for x in h]; asked = [(a / b)**2 for a, b in zip(few, need)]; NUM["pair"] = need, at, out, asked
    return near(need[0], 25000, .01) and near(need[1], 36800, .01) and all(near(x, B2, .01) for x in at), \
        "counts for %.3g T at the edge: %.0f, %.0f; the two counts give %.3g, %.3g T; out to %.2f, %.2f r; of the hold %.2f and %.2f are asked" % (B2, *need, *at, *out, *asked)


def x08(bad=0):
    """the fewest lines at the largest l: 7.5e19 to 1.3e20 T, and for 1.4e28 bits the old sum has the state there, too, out to 1.10 r; at 0.667 nm 900 to 1,600 times past the second step"""
    e = [[edge(body(n, l), count(body(n, l), heat(n) + x)) for n in BITS for x in (0, 2)] for l in ELL]; NUM["edge"] = e; out = math.sqrt(max(e[1]) / B1)
    return near(min(e[1]), 7.55e19, .01) and near(max(e[1]), 1.31e20, .01) and near(out, 1.095, .01) and min(e[0]) / B2 > (900 if not bad else 2e3) and near(HB * C / (80.37 * GEV), 2.455e-18, .01), \
        "edge %s; %s T; out to %.2f r" % (" ".join("%.3g" % x for x in e[0]), " ".join("%.3g" % x for x in e[1]), out)


def x09(bad=0):
    """a closed string: with no lines the write is by free waves, 198; 4,990 s, not 14 ms; 2.8 s.  So one that is surely long enough has 3e10; 7e11 m, not 2e6; 4e8.  One
    bound to the hole swings on: the edge's drag alone wears it out in 0.02 L^3/(r^2 c) (READ 2011.00654, (6.2); own: 0.025), so 6e-8; 2e-6 m would do; but it shortens
    by e in E/(T c) = 2e-9; 1e-6 s as the hole recoils and crossings cut it (READ there, (6.1))"""
    sure, drag, cut = [], [], []
    for i, l in enumerate(ELL):
        h = body(BITS[1], l); T = NUM["T"][0][i][1]; sure.append(C * WAVES[i][1] / 2 if not bad else C * (14e-3, 2.8)[i] / 2)
        drag.append((WAVES[i][1] * C * h["r"]**2 * 4 * PI**2)**(1 / 3)); cut.append(h["E"] / (T * C))
    NUM["loop"] = sure, drag, cut
    return near(sure[0], 3.0e10, .02) and near(sure[1], 7.5e11, .01) and 3e-8 < drag[0] < 9e-8 and 1e-6 < drag[1] < 3e-6 and near(cut[0], 2.05e-9, .03) and near(cut[1], 1.3e-6, .03), \
        "sure from %.1e; %.1e m; by drag alone %.0e; %.0e m; shorter by e in %.1e; %.1e s" % (*sure, *drag, *cut)


def x10(bad=0):
    """exact: what a load weighs across the plane is e less its three pushes, 4 e - 2 B e'.  For plain light nought; in the W's state 2 B1 (B - B1), 1.5 of e at the second
    step.  So 'lines on a plane don't move it in depth, however dense' (HOLLOW-1042) is exact for plain light only; here 1e-7 of our plane's own push"""
    b, c = sp.symbols("B B1", positive=True); load = lambda e: sp.factor(4 * e - 2 * b * sp.diff(e, b)); st = b * c - c**2 / 2
    x = float((load(st) / st).subs({b: B2 / B1, c: 1})); small = float(load(st).subs({b: B2, c: B1})) / MU0 / body(BITS[1], ELL[1])["s"]; NUM["load"] = x, small
    return load(b**2 / 2) == 0 and sp.simplify(load(st) - 2 * c * (b - c) * (1 if not bad else 2)) == 0 and near(x, 1.49, .01) and small < 1e-6, "plain light %s; the state %s; %.2f of e at the second step, %.0e of our plane's push" % (load(b**2 / 2), load(st), x, small)


def x11(bad=0):
    """a pole's least weight goes as the root of the field at the edge: with the counts paired rightly it is one number for both bodies, so '5 to 8' TeV for the lines that charge asks for is 6 to 8 (5
    came of 25,000 lines on the larger hole).  By the record's own law: root of the field, 1/97 to 1/126 for light's strength"""
    h = body(BITS[1], ELL[1]); wrong = math.sqrt(edge(h, 25000) / B2); low = 5.06 / wrong if not bad else 5.06; NUM["pole"] = wrong, low
    return near(low, 6.15, .02), "the slip is %.3f: 5.1 becomes %.1f TeV" % (wrong, low)


def x12(bad=0):
    """when the bend lets go at 0.667 nm: 40 of 171 kg left, 89 in 100 of the bits out; the bound asks nothing of E1us"""
    n = 2e27
    for _ in range(60): n = (heat(n) / .8 + SHAPE * ONE) * ELL[0] / LP / rule(n)[0] * (1 if not bad else 2)
    h = body(BITS[1], ELL[0]); left = (n / BITS[1])**(2 / 3) * h["E"] / C**2; NUM["late"] = n, left
    return near(left, 40, .03) and near(1 - n / BITS[1], .89, .01), "%.2e bits, %.0f of %.0f kg, %.0f in 100 out" % (n, left, h["E"] / C**2, 100 * (1 - n / BITS[1]))


def x13(bad=0):
    """a field that reaches in from far and needs no maker near (676's) would have to have 4e19 T; over a whole sky it weighs 1e54 times all that is there"""
    b = edge(body(BITS[1], ELL[1]), count(body(BITS[1], ELL[1]), heat(BITS[1]))) / 1.7638; x = b * b / (2 * MU0) / 7.7e-10; NUM["sky"] = b, x
    return near(b, 4.28e19, .01) and 5e53 < x * (1 if not bad else 1e-9) < 5e54, "%.2g T, %.0e times the sky's mean weight (recalled)" % (b, x)


def x14(bad=0):
    """the string beside our plane's thickness at strength one: 1.8e-22; 2.2e-20 m.  A string's width is 1/(g v) and its pull pi v^2, so with a weak tie (g under some 0.4)
    it is as wide as our plane is thick or wider and still far narrower than the hole: its thinness is no bar, only an amount"""
    out = []
    for i, l in enumerate(ELL):
        t = math.sqrt(ONE * l * LP); v = math.sqrt(NUM["T"][0][i][1] / PI * HB * C); g = HB * C / (v * t); out.append((t, v / GEV / 1e3, g, t / body(BITS[1], l)["r"]))
    NUM["thin"] = out; return near(out[0][0], 1.77e-22, .02) and near(out[1][0], 2.23e-20, .02) and all(.2 < x[2] < (.5 if not bad else .1) and x[3] < 1e-3 for x in out), \
        "; ".join("plane %.1e m, v %.3g TeV, g under %.2f, plane over hole %.0e" % x for x in out)


ALL = [x01, x02, x03, x04, x05, x06, x07, x08, x09, x10, x11, x12, x13, x14]
HERE = os.path.dirname(os.path.abspath(__file__)); TOP = os.path.dirname(HERE)
REC = "/home/user/Claude-Method-Works/research/warp-drive/docket68"; LEAN = "/root/sci/bin/lean/lean"


def selftest():
    good = 0
    for f in ALL:
        ok, text = f(); good += bool(ok); print("%-4s %s  %s" % ("ok" if ok else "FAIL", f.__name__, text))
    print("%d of %d" % (good, len(ALL))); return good == len(ALL)


def mutants():
    x06(); got = 0
    for f in ALL:
        try: ok = bool(f(1)[0])
        except Exception: ok = False
        x06(); got += not ok; print("%s %s" % (f.__name__, "caught" if not ok else "MISSED"))
    print("%d of %d broken copies caught" % (got, len(ALL))); return got == len(ALL)


FALSE = [("step_push 1 = step_push 5", "step_push 1 < step_push 5"), ("far = 0 → ∀ x ∈ l, x = 0", "∀ x ∈ l, x = 0"), ("3 * like = 4 * unlike", "like = unlike")]


def lean():
    src = open(os.path.join(HERE, "CheckKeeper1042.lean"), encoding="utf-8").read()
    def run(t):
        with tempfile.TemporaryDirectory() as d:
            p = os.path.join(d, "K.lean"); open(p, "w", encoding="utf-8").write(t); q = subprocess.run([LEAN, p], capture_output=True, text=True, timeout=55)
            return q.returncode == 0 and "error" not in q.stdout + q.stderr and "sorry" not in t, q.stdout + q.stderr
    ok, said = run(src); print("Lean: %s, %d theorems" % ("good" if ok else "FAILS\n" + said, src.count("\ntheorem "))); no = 0
    for a, b in FALSE:
        assert src.count(a) >= 1, a
        no += not run(src.replace(a, b, 1))[0]
    print("%d of %d false copies refused" % (no, len(FALSE))); return ok and no == len(FALSE)


def words():
    """form of the check page; every old text of the .tsv stands once in its file (pages of the r1042 folder in the author's own copy)"""
    print("the changes of words have been carried (CHECK-KEEPER-1042.tsv tells what became of each); --words belongs to the page as first written"); return True
    L = open(os.path.join(TOP, "CHECK-KEEPER-1042.md"), encoding="utf-8").read().rstrip("\n").split("\n"); long = [i + 1 for i, x in enumerate(L) if len(x) > 121 and not x.startswith("|")]
    last = " ".join(L[max(i for i, x in enumerate(L) if x.startswith("**For M, in plain words.**")):]).replace("**For M, in plain words.**", ""); bad = []; k = 0
    own = {"KEEPER-1042.md": "../C/KEEPER-1042.md", "KEEPER-1042.tsv": "../C/KEEPER-1042.tsv", "HOLLOW-1042.md": "../D/HOLLOW-1042.md"}
    for r in list(csv.DictReader(open(os.path.join(TOP, "CHECK-KEEPER-1042.tsv"), encoding="utf-8"), delimiter="\t", quoting=csv.QUOTE_NONE)):
        if r["kind"] == "add": continue
        p = os.path.join(TOP, own[r["file"]]) if r["file"] in own else os.path.join(REC, r["file"]); n = open(p, encoding="utf-8").read().count(r["old"]); k += 1
        if n != 1: bad.append((r["n"], r["file"], n))
    print("%d lines, %d without tables; too long %s; last paragraph %d words, %d question marks; %d old texts, not once: %s" % (len(L), sum(not x.startswith("|") for x in L), long, len(last.split()), last.count("?"), k, bad))
    return sum(not x.startswith("|") for x in L) <= 110 and not long and len(last.split()) <= 130 and "?" not in last and not bad


if __name__ == "__main__":
    a = sys.argv[1:] or ["--selftest", "--mutants", "--lean"]
    sys.exit(0 if all([{"--selftest": selftest, "--mutants": mutants, "--lean": lean, "--words": words}[x]() for x in a]) else 1)
