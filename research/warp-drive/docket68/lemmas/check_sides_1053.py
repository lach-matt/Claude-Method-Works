#!/usr/bin/env python3
"""check_sides_1053.py: second reader's own sums on SIDES-1053.md (item 1053).  Nothing is taken from the page's program.
Units: hole's radius r = 1, our plane's push = 1, f = 1 - 1/R^2 in five directions; l the bend's length, k = 1/l, w = 1/G.
exact: k02 k03 k04 k05 k09 k10 k12 k16   computed: k01 k06 k07 k17   estimate: k08 k11 k13   words: k14 k15
python3.11 -B check_sides_1053.py --selftest | --mutants | --lean | --words"""
import tempfile, math, os, re, subprocess, sys
from fractions import Fraction as Q
os.environ.setdefault("OMP_NUM_THREADS", "1")
import numpy as np
import sympy as sp
from scipy.integrate import solve_ivp, quad
HERE = os.path.dirname(os.path.abspath(__file__)); UP = os.path.join(HERE, "..")
D68 = os.environ.get("DOCKET68", "/home/user/Claude-Method-Works/research/warp-drive/docket68")
LEAN = "/root/sci/bin/lean/lean"
PI, C, G4, HB = math.pi, 299792458.0, 6.6743e-11, 1.054571817e-34
ENDS = ((8.5e-18, 0.667e-9), (2.1e-16, 10.607e-6))                 # a body's hole, l
near = lambda a, b, t=.02: abs(a - b) <= t * max(abs(a), abs(b), 1e-300)
read = lambda p: open(p, encoding="utf8", errors="replace").read()
flat = lambda t: " ".join(t.split())
push = lambda l: 3 * C**4 / (4 * PI * G4 * l * l)                  # J/m^3
ABOUT = 32 / (15 * PI)                                             # pull back x l = (r/l) x - ABOUT x^3, M c^2 = 1


def bare(e):
    """most that the bulk's bend draws back, x l, and where"""
    x = math.sqrt(e / (3 * ABOUT)); return e * x - ABOUT * x**3, x


def k01(m=0):
    """own integral of the plane's push: 4 pi s (4/15) x^3 drives off, from the plane solved outright; then bare hold: 1 in 7.4e11"""
    z, c = far(.05); F, x = bare(ENDS[0][0] / ENDS[0][1]); one = 1 / (2 * F * (1 + m))
    return near(c / z**3, -4 / 15, .004) and near(one, 7.44e11, .01) and near(F / (ENDS[0][0] / ENDS[0][1])**1.5, .467, .01), "-%.4f x^3; the two bends to 1 in %.2e" % (abs(c / z**3), one)


def k02(m=0):
    """joining: each side's step is w (K - h tr K).  A mirrored shape has one K on both sides, so the sum is (w1 + w2) times one table: whatever shape fits like strengths fits any two strengths,
    with any matter on the plane.  The bulk's own rule has no G in it where it is empty"""
    K = sp.Matrix(4, 4, lambda i, j: sp.Symbol("K%d%d" % (min(i, j), max(i, j)))); w1, w2 = sp.symbols("w1 w2", positive=True)
    S = lambda a: a * (K - sp.eye(4) * K.trace()); T = (w1 + w2) / 2 * (2 * (K - sp.eye(4) * K.trace()))
    return sp.expand(S(w1) + S(w2 * (1 + m)) - T) == sp.zeros(4), "any two strengths, one shape"


def k03(m=0):
    """to first order strength does nothing at all: a small change splits into an even part e and an odd part o.  Shape meets: o = shift (no w).  Joining: (w1 + w2) e' + (w1 - w2) o' = 0.  So the
    odd part's paces come from a rule with no w in it, and those of e from e' = 0: the paces of every swing are what they are for like strengths"""
    w1, w2, a, b = sp.symbols("w1 w2 a b", positive=True)          # a: odd part's rule at a pace, b: even part's; nought at a pace that is allowed
    M = sp.Matrix([[a, 0], [(w1 - w2) * (1 + 0 * m), (w1 + w2) * b]]) if not m else sp.Matrix([[a, w1 - w2], [w1 - w2, (w1 + w2) * b]])
    return sp.simplify(M.det() - (w1 + w2) * a * b) == 0, "paces: those of the odd part and of the even part, each by itself"


def tides():
    R = sp.symbols("R", positive=True); f = 1 - 1 / R**2
    return R, {"tn": -sp.diff(f, R) / (2 * R), "Rn": -sp.diff(f, R) / (2 * R), "hn": (1 - f) / R**2, "tR": -sp.diff(f, R, 2) / 2, "th": -sp.diff(f, R) / (2 * R), "Rh": -sp.diff(f, R) / (2 * R), "hh": (1 - f) / R**2}


def k04(m=0):
    """strength off the middle: dE/dx = (w1 - w2)/(16 pi) times 2 x the sum of squares of the plane's own bend, which is the tide times x: 32 pi/5; so (2/15)(dw/w)(l/r) x^2 in 4 pi s r^2"""
    R, t = tides(); sq = 2 * t["hn"]**2 + t["tn"]**2 + t["Rn"]**2; whole = sp.integrate(4 * sp.pi * R**2 * 2 * sq, (R, 1, sp.oo))
    lead = whole / (16 * sp.pi)                                    # times (w1 - w2) x^2 / r
    unit = sp.Rational(8, 3) / sp.pi                               # w = 8 M/(3 pi r^2); M = (pi/8)(l/r) in 4 pi s r^2 x r
    return sp.simplify(t["tn"] + t["Rn"] + 2 * t["hn"]) == 0 and sp.simplify(whole - sp.Rational(32 + m, 5) * sp.pi) == 0 and sp.simplify(lead * unit * sp.pi / 8 - sp.Rational(2, 15)) == 0, "2/15"


def k05(m=0):
    """longer term in the middle: 2 da/(G r).  The plane's own four-way sum over a hole it meets square is 32 pi^2 x 2 (a whole number: the shape's Euler count), 40/R^8 under it; the whole fall from side to side,
    9 pi/4, is the hole's own law.  In the page's unit 2/3"""
    R, t = tides(); own = 8 * (t["tR"] * t["hh"] + 2 * t["th"] * t["Rh"]); s = sp.integrate(4 * sp.pi * R**2 * own, (R, 1, sp.oo))
    euler = s * 2 * sp.pi; lead = s / (16 * sp.pi); all5 = sp.integrate(2 * sp.pi**2 * R**3 * 72 / R**8, (R, 1, sp.oo)) / (16 * sp.pi)
    return sp.simplify(own - 40 / R**8) == 0 and sp.simplify(euler - 32 * sp.pi**2 * (2 + m)) == 0 and lead == 2 and sp.simplify(all5 - sp.Rational(9, 4) * sp.pi) == 0 and \
        sp.simplify(lead * 8 / (3 * sp.pi) * sp.pi / 8 - sp.Rational(2, 3)) == 0, "2 da/(G r); 2/3 in the page's unit"


def plane(th0, p, L):
    def A(r, t): q = (r * math.cos(t))**2; return q + p * p / (2 * q)
    def dA(r, t): q = (r * math.cos(t))**2; return -2 * r * r * math.cos(t) * math.sin(t) * (1 - p * p / (2 * q * q))
    def rhs(l, y):
        t, w = y; r = math.sqrt(1 + l * l); s = l / r; q = max(min(w / (s * A(r, t) * r), .999999), -.999999); tp = q / math.sqrt(1 - q * q) / r
        return [tp, s * math.sqrt(1 + (r * tp)**2) * dA(r, t)]
    d0, l0 = dA(1., th0), 1e-4
    return solve_ivp(rhs, (l0, L), [th0 + d0 / (4 * A(1., th0)) * l0 * l0, .5 * l0 * l0 * d0], rtol=1e-9, atol=1e-12)


def far(th0, p=0., L=300.):
    """plane with lines p solved from the edge (met square) out: height far off and the pull back, in 4 pi s r^2"""
    s = plane(th0, p, L); t, w = s.y[0, -1], s.y[1, -1]; r = math.sqrt(1 + L * L); x, y = r * math.cos(t), r * math.sin(t)
    q = w / ((L / r) * (x * x + p * p / (2 * x * x)) * r); tp = q / math.sqrt(1 - q * q) / r
    dy = ((L / r) * math.sin(t) + r * math.cos(t) * tp) / ((L / r) * math.cos(t) - r * math.sin(t) * tp); c = x * x * dy; return y + c / x, c


def k06(m=0):
    """lines at b in the middle (u = 1 + b^2/2 by the plane's whole push): the lean they bear with the edge kept under b = 1.414, where ripples begin; a = (8/pi) c.  Under 1 always: so on a slope, where the far side
    bends up and a is over 1, no count does (the record, 839)"""
    out = []
    for b in (.5, .8, 1., 1.1, 1.2, 1.41):
        top = math.acos(math.sqrt(b / 1.41422)) if b < 1.41422 else 0; a = 0
        for t0 in np.linspace(.01, 1, 9) * top:
            z, c = far(float(t0), b); a = max(a, 8 / PI * c)
        half = far(math.asin(.5), b); out.append((b, a, 8 / PI * half[1], b / math.cos(math.asin(.5))**2))
    O["lines"] = out; best = max(x[1] for x in out); t = (1 - best) / (1 + best)
    return near(best * (1 + m), .78, .02) and best < 1 and max(out, key=lambda x: x[1])[0] == 1.1 and out[5][1] < .2, "b: lean " + "; ".join("%.2f: %.3f" % x[:2] for x in out) + "; weaker over stronger at the best %.2f" % t


def k07(m=0):
    """strength and the well: with the strengths unlike by g the rim moves in and the well gets shallower; 64 quanta are left at 1 in 2e10; a well is there for every g"""
    r, l = ENDS[0]; e = r / l; M = 3 * PI * C**4 * r * r / (8 * G4 * l); quantum = HB * C / (2 * PI * r)
    def depth(g):
        k = 16 / (15 * PI) * g / e; x = 2 * e / (k + math.sqrt(k * k + 4 * ABOUT * e)); return e * (e * x * x / 2 - ABOUT * x**4 / 4 - k * x**3 / 3) * M / quantum
    lo, hi = 0., 1e-6
    for _ in range(80):
        g = (lo + hi) / 2; lo, hi = (g, hi) if depth(g) > 64 * (1 + 9 * m) else (lo, g)
    return near(depth(0), 18400, .08) and near(1 / lo, 2e10, .1) and depth(.5) > 0, "well %.0f quanta; 64 at 1 in %.1e; at a strength half as large again %.0e quanta" % (depth(0), 1 / lo, depth(.5))


def k08(m=0):
    """what comes from the depth.  Still things: the hole's own pull sent back from L, r^2/(8 L^3), under the most that is borne: L over 0.03 to 0.06 l.  Weight on one side is felt as a slant, e^(-4 y/l): to 7 l.
    While the write lasts (10 ms; 2.8 s) light comes from 36; 42 l.  A wave pushes as strain x pace: even strain 1 has to start nearer than 28 l"""
    r, l = ENDS[0]; a = bare(r / l)[0]; still = [((r / l)**.5 * f / .467)**(1 / 3) for f in (1 / 8, 1)]; fill = math.log(1 / a) / 4
    light = [math.log(C * t / l) * (1 + m) for t in (1e-2, 2.8)]; wave = math.log(1 / a); dens = C**4 * (a / l)**2 / (32 * PI * G4); sky = 8e-10
    O["deep"] = (still, fill, light, wave, math.log10(dens / sky))
    return near(still[0], .031, .03) and near(still[1], .062, .03) and near(fill, 7.0, .02) and near(light[0], 36., .01) and near(light[1], 41.7, .01) and near(wave, 28., .01) and dens / sky > 1e44, \
        "still %.3f to %.3f l; weight on one side %.1f l; light from %.1f; %.1f l; wave of strain 1 from %.1f l; such a wave weighs 1e%.0f times our sky's all" % (*still, fill, *light, wave, math.log10(dens / sky))


def k09(m=0):
    """one constant and a longer term: of its two bends the second has gravity's own waves weigh below nought.  6 k^2 - 12 al k^4 = const: the two values of 1 - 4 al k^2, which is what the waves weigh, are + and - the same"""
    x, y, al = sp.symbols("x y al"); g = lambda v: 6 * v - 12 * al * v**2; y_ = sp.solve(sp.cancel((g(x) - g(y)) / (x - y)), y)[0]
    weigh = sp.diff(3 * sp.sqrt(x) - 4 * al * sp.sqrt(x)**3, x) * 2 * sp.sqrt(x) / 3   # the joining's slope in k, over 3
    return sp.simplify((1 - 4 * al * x) + (1 - 4 * al * y_) + m) == 0 and sp.simplify(weigh - (1 - 4 * al * x)) == 0, "one bend with waves above nought"


def k10(m=0):
    """a step in the strength, if it is a field's doing, costs push: in the ruler of one strength that field weighs c0 (d ln G)^2/(16 pi G) with c0 = 4/3 (a bare field) or 2/3 (the width of three small ways); a step in a
    thickness t costs at least c0 D^2/(16 pi G t), and as much again in height.  Against 3k/(4 pi G): D^2 <= 6 k t/c0"""
    D, t, k, G, c0 = sp.symbols("D t k G c0", positive=True); d2 = sp.solve(sp.Eq(2 * c0 * D**2 / (16 * sp.pi * G * t), 3 * k / (4 * sp.pi * G)), D**2)[0] if not m else 7 * k * t / c0
    frame = lambda n: sp.Rational(n - 1, n - 2); widths = sp.Rational(1, 3) + sp.Rational(1, 3)
    top = [[math.sqrt(6 * th / l / c) for c in (4 / 3, 2 / 3)] for (r, l), th in ((ENDS[0], 5e-22), (ENDS[0], ENDS[0][0]), (ENDS[1], ENDS[1][0]))]; O["step"] = top
    return sp.simplify(d2 - 6 * k * t / c0) == 0 and frame(5) == sp.Rational(4, 3) and frame(4) == sp.Rational(3, 2) and widths == sp.Rational(2, 3) and near(top[0][1], 2.6e-6, .03) and near(top[1][1], 3.4e-4, .03) and top[0][0] < math.log(2), \
        "strengths apart by %.1e to %.1e at 5e-22 m, %.1e as thick as the hole (%.1e at 10.607 um): never by 2" % (*top[0], top[1][1], top[2][1])


def k11(m=0):
    """the longer term at its natural size, a least area of the bulk: alike to 1 in 90 is enough at 0.667 nm.  So luck there is 1 in 90 and no 1e-10"""
    r, l = ENDS[0]; l5 = (HB * G4 / C**3 * l)**(1 / 3); da = bare(r / l)[0] * (r / l) / (16 / (3 * PI)) * r * r / l5**2 * (1 + m); return near(1 / da, 86, .05), "1 in %.0f" % (1 / da)


def k12(m=0):
    """the count, with the page's own 'nothing comes in from the depth': then each field's slope goes by its value (6 slopes) and no slant is left (2): 22 - 8 = 14 stay free"""
    side = {"standing": 1, "strength": 1, "longer": 1, "values": 3, "slopes": 3, "light": 1, "filling": 1, "slant": 1, "width": 1}; total = 2 * sum(side.values()) + 7
    return total == 33 and total - 7 - 4 - 2 * (side["slopes"] + side["slant"]) + m == 14, "33 - 7 - 4 - 8 = 14"


def k13(m=0):
    """what the sky's growth says of even weight in the depth on one side: it counts there as loose light does, under a tenth of our sky's light (4e-14 J/m^3) beside our plane's push: 6e-77, so it starts 44 l down at the nearest"""
    s = .1 * 4.2e-14 / push(ENDS[0][1]); y = math.log(1 / s) / 4 * (1 + m); return 1e-78 < s < 1e-75 and near(y, 44, .03), "%.0e; %.0f l" % (s, y)


O = {}
TSV = os.path.join(UP, "CHECK-SIDES-1053.tsv")


def rows(): return [x.split("\t") for x in read(TSV).rstrip("\n").split("\n")][1:]


def k15(m=0):
    """form: 110 lines with dated notes, 121 marks, tables aside; seven cells a row"""
    L = read(os.path.join(UP, "CHECK-SIDES-1053.md")).rstrip("\n").split("\n"); P = [x for x in L if not x.startswith("|")]
    return len(P) <= 110 and max(len(x) for x in P) <= 121 - 80 * m and all(len(x) == 7 for x in rows()), "%d lines, longest %d" % (len(P), max(len(x) for x in P))


def k16(m=0):
    """an even filling (a top form) weighs + q^2/2: its potential's slope x, L = x^2 e^(-4A)/(2N), push q = x e^(-4A)/N the same all along; what N's change gives is -e^(4A) q^2/2, as for V = + q^2/2.  So it takes from
    the bend: 6 k^2 = 8 pi G (e - q^2/2); a field's slope along the way in gives + instead"""
    N, E, q, x, s = sp.symbols("N E q x s", positive=True); fill = sp.diff(x**2 / (2 * N * E), N).subs(x, q * N * E); slope = sp.diff(-E * s**2 / (2 * N), N).subs(N, 1)
    return sp.simplify(fill + E * q**2 / 2 * (1 - 2 * m)) == 0 and sp.simplify(slope - E * s**2 / 2) == 0, "filling -, slope +"


def k17(m=0):
    """the two rows that end far narrower or wider than they begin: lines kept, b as 1/r^2; the weakest hold lies where the lines' part is a quarter of the bend's.  0.74 r, 1 in 8e11; 5.2 r, 1 in 7e14"""
    out = []
    for (r, l), n in zip(ENDS, (52000, 10500)):
        one = math.sqrt(4e-7 * PI * push(l)) * 4 * PI * r * r / (2 * PI * HB / 1.602176634e-19); b = n / one; g = np.geomspace(.1, 40, 4000); K = .4 * b * b * g**-4 + PI / 8 * r / l * g
        i = int(np.argmin(K)); a = 8 / PI * (2 / 3) * K[i] * math.sqrt(K[i] / .8); out += [g[i], 1 / (2 * a * (1 + m))]
    return near(out[0], .74, .02) and near(out[1], 8.3e11, .05) and near(out[2], 5.2, .03) and near(out[3], 7.2e14, .05), "%.2f r, 1 in %.1e; %.1f r, 1 in %.1e" % tuple(out)


CHECKS = [v for n, v in sorted(globals().items()) if re.fullmatch(r"k\d\d", n)]
FALSE = [("w1 * X + w2 * X = (w1 + w2) * X", "w1 * X + w2 * X = (w1 - w2) * X"), ("(1 - 4 * a * x) + (1 - 4 * a * y) = 0", "(1 - 4 * a * x) + (1 - 4 * a * y) = 1"), ("(h : x ≠ y)", "(h : x = y)"), ("amount n (times turn k s) = amount n s", "times turn k s = s")]


def lean(text=None):
    p = os.path.join(HERE, "CheckSides1053.lean"); t = read(p) if text is None else text
    if text is not None:
        p = os.path.join(tempfile.gettempdir(), "broken_%d.lean" % os.getpid()); open(p, "w", encoding="utf8").write(t)
    r = subprocess.run([LEAN, p], capture_output=True, text=True, timeout=55); ok = r.returncode == 0 and "error" not in r.stdout and not re.search(r"\bsorry\b|\baxiom\b", t)
    if text is not None: os.remove(p)
    elif not ok: print(r.stdout[:1500])
    return ok


def main(a):
    rc = 0
    if "--mutants" in a:
        n = 0
        for f in CHECKS:
            try: ok = f(1)[0]
            except Exception: ok = False
            n += not ok; rc += bool(ok); print(f.__name__, "NOT caught" if ok else "caught")
        print("%d broken copies caught of %d" % (n, len(CHECKS))); return rc
    if "--lean" in a:
        ok = lean(); rc += not ok; print("Lean", "clean" if ok else "FAILS"); t = read(os.path.join(HERE, "CheckSides1053.lean"))
        for x, y in FALSE:
            if x not in t: rc += 1; print("not found:", x); continue
            ok = lean(t.replace(x, y)); rc += ok; print("NOT refused" if ok else "refused", y)
        return rc
    for f in CHECKS if "--words" not in a else (k15,):
        try: ok, msg = f()
        except Exception as e: ok, msg = False, "%s: %s" % (type(e).__name__, e)
        rc += not ok; print("%s %s  %s" % (f.__name__, "ok  " if ok else "FAIL", msg))
    return rc


if __name__ == "__main__": sys.exit(main(sys.argv[1:]))
