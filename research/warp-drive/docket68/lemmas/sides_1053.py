#!/usr/bin/env python3
"""sides_1053.py: the sums of SIDES-1053.md (item 1053): every way in which our plane's two sides come out alike. Own code; amounts only.
Second reader: k27 to k30 are new, and an even filling now takes from the bend (k29); it was added to it.
Units: r the hole's radius, l the bend's length, k = 1/l, G the bulk's gravity, w = 1/G, s our plane's push, al gravity's first longer term.
Forces in P = 4 pi s r^2. a: half the sides' difference in k over its mean; g: the whole difference in w over its mean; da: the whole difference in al.
exact: k01 to k05, k08 to k13, k15, k19, k20, k22, k28 (on a field of its own), k29, k30   computed: k06, k07, k14, k16, k17, k21, k27   estimate: k18, k25, parts of k12   words: k23, k24
python3.11 -B sides_1053.py --selftest | --mutants | --lean | --words"""
import tempfile, math, os, re, subprocess, sys
import sympy as sp
HERE = os.path.dirname(os.path.abspath(__file__)); UP = os.path.join(HERE, "..")
D68 = os.environ.get("DOCKET68", "/home/user/Claude-Method-Works/research/warp-drive/docket68")
LEAN = "/root/sci/bin/lean/lean"
PI, L2 = math.pi, math.log(2)
G4, C, HB, MU0, EV = 6.6743e-11, 299792458.0, 1.054571817e-34, 4e-7 * math.pi, 1.602176634e-19
LP2, ELLS, BODY = HB * G4 / C**3, (0.667e-9, 10.607e-6), 2.5e28
near = lambda a, b, t=.02: abs(a - b) <= t * max(abs(a), abs(b), 1e-300)
flat = lambda t: " ".join(t.split())
def read(p): return open(p, encoding="utf8", errors="replace").read()
def radius(N, ell): return (4 * N * L2 * LP2 * ell / (2 * PI**2)) ** (1 / 3)
def weight(r, ell): return 3 * PI * C**4 * r * r / (8 * G4 * ell)
def push(ell): return 3 * C**4 / (4 * PI * G4 * ell**2)
def lines_e(n, r, ell): return (n * 2 * PI * HB / EV / (4 * PI * r * r)) ** 2 / (2 * MU0) / push(ell)   # b^2/2
def most(K): return 2 / 3 * K * math.sqrt(1.25 * K)                                 # top of K x - (4/15) x^3
def whole(K): return 2 * 8 / PI * most(K)                                           # the whole difference of the two k that it bears

def simp(f, a, b, n=2000):
    h = (b - a) / n; return h / 3 * (f(a) + f(b) + 4 * sum(f(a + (2 * i + 1) * h) for i in range(n // 2)) + 2 * sum(f(a + 2 * i * h) for i in range(1, n // 2)))

# ---- the law at our plane
def k01(m=0):
    """the law at our plane, each side its own k, G, al and field: from the action alone. Warped shape exp(2A) flat + N^2 dz^2; planes' bends by pairs of ways; the longer
    term is 8 times the sum of products over disjoint pairs. Comes out: 6k^2 - 12 al k^4 = kap (q^2/2 - V) a side, and sum over sides (3k - 4 al k^3)/kap = s"""
    z, kap, al, s, k = sp.symbols("z kappa alpha s k", positive=True); A, N, f = (sp.Function(x)(z) for x in "ANf"); V = sp.Function("V")
    Ap, h = sp.diff(A, z) / N, sp.diff(sp.diff(A, z) / N, z) / N
    flat4, deep = -Ap**2, -(h + Ap**2)                                               # six pairs within the plane, four with z
    R = 2 * (6 * flat4 + 4 * deep); GB = 8 * (3 * flat4**2 + 4 * 3 * deep * flat4)    # one four-set without z: 3 products; four with z: 3 each
    L = N * sp.exp(4 * A) * ((R + al * GB) / (2 * kap) - sp.diff(f, z)**2 / (2 * N**2) - V(f))
    red = sp.exp(4 * A) * ((12 * sp.diff(A, z)**2 / N - (8 + m) * al * sp.diff(A, z)**4 / N**3) / (2 * kap) - sp.diff(f, z)**2 / (2 * N) - N * V(f))
    W = sp.exp(4 * A) * (-8 * Ap / (2 * kap) + al * 32 * Ap**3 / (2 * kap)); same = sp.simplify(sp.expand(L - red - sp.diff(W, z)).doit()) == 0
    a1, n1, f1 = sp.symbols("a1 n1 f1")
    flatL = (12 * a1**2 / n1 - 8 * al * a1**4 / n1**3) / (2 * kap) - f1**2 / (2 * n1) - n1 * sp.Symbol("V")
    rule = sp.diff(flatL, n1).subs({n1: 1, a1: k}); step = sp.diff(flatL, a1).subs({n1: 1, a1: k}) / 4
    ok = same and sp.simplify(rule + (6 * k**2 - 12 * al * k**4) / kap - f1**2 / 2 + sp.Symbol("V")) == 0 and sp.simplify(step - (3 * k - 4 * al * k**3) / kap) == 0
    return ok, "rule a side and weighted step come out of one action"

# ---- the hole: what each unlike thing does
def k02(m=0):
    """the round hole cut by a plane: eigenvalues of the tide across the plane are -1, -1, +1, +1 times r^2/R^4, nought in sum. So an even shift d costs: push -(4 pi/15) s d^4/r,
    lines +(8 pi/5)(b^2/2) s r d^2 (both the record's), and the sum of the plane's own bend is -(16 pi/15) d^3/r"""
    R, d = sp.symbols("R d", positive=True); f = 1 - 1 / R**2
    E = [-sp.diff(f, R) / (2 * R)] * 2 + [(1 - f) / R**2] * 2; E = [sp.simplify(x) for x in E]
    tide = sp.integrate(4 * PI_ * R**2 * sum(x**2 for x in E), (R, 1, sp.oo))         # 16 pi/5
    bend = -sp.integrate(tide * d**2, d); area = sp.integrate(-tide * d**3 / 3, d)
    lines = sp.Rational(1, 2) * d**2 * sp.integrate(4 * PI_ * R**2 * R**-4 * (E[2] + E[3] - E[0] - E[1]), (R, 1, sp.oo))
    return sum(E) == 0 and sp.simplify(tide - sp.Rational(16 + m, 5) * PI_) == 0 and sp.simplify(bend + sp.Rational(16, 15) * PI_ * d**3) == 0 and \
        sp.simplify(area + sp.Rational(4, 15) * PI_ * d**4) == 0 and sp.simplify(lines - sp.Rational(8, 5) * PI_ * d**2) == 0, "tide summed 16 pi/5; push d^4, lines d^2, own bend d^3"
PI_ = sp.pi

def sheet(th0, e, far=300., n=2500):
    """a still plane with lines through the hole, r = 1, by steps from the edge (met square) outward; gives height far off and the pull along it in P"""
    W = lambda R, t: (R * math.sin(t))**2 + e / (R * math.sin(t))**2
    Wt = lambda R, t: 2 * R * R * math.sin(t) * math.cos(t) - 2 * e * math.cos(t) / (R * R * math.sin(t)**3)
    def go(x, t, p):
        R = 1 + math.exp(x); q = math.sqrt(1 - 1 / R**2); u = p / (W(R, t) * q * R); S = 1 / math.sqrt(1 - u * u); return u * S / (q * R) * (R - 1), S * Wt(R, t) * (R - 1)
    x, h = math.log(1e-6), (math.log(far - 1) - math.log(1e-6)) / n; p = Wt(1, th0) * 1e-6; t = th0 + Wt(1, th0) / (2 * W(1, th0)) * 1e-6
    for _ in range(n):
        a = go(x, t, p); b = go(x + h / 2, t + h / 2 * a[0], p + h / 2 * a[1]); c = go(x + h / 2, t + h / 2 * b[0], p + h / 2 * b[1]); d = go(x + h, t + h * c[0], p + h * c[1])
        t += h / 6 * (a[0] + 2 * b[0] + 2 * c[0] + d[0]); p += h / 6 * (a[1] + 2 * b[1] + 2 * c[1] + d[1]); x += h
    q = math.sqrt(1 - 1 / far**2); u = p / (W(far, t) * q * far); tp = u / math.sqrt(1 - u * u) / (q * far)
    dz, dr = math.cos(t) - far * math.sin(t) * tp, math.sin(t) + far * math.cos(t) * tp; return far * math.cos(t), W(far, t) * dz / math.hypot(dz, dr)

def k03(m=0):
    """the same two by another road: the plane solved outright round the hole. Push alone: -(4/15) x^3; lines at b = 0.1: +(4/5)(b^2/2) x. Signs: the push drives off, lines draw back"""
    z, F = sheet(PI / 2 - .05, 0); y, H = sheet(PI / 2 - .002, .005)
    return near(F / z**3, -4 / 15, .003) and near(H / y, (.8 + .1 * m) * .005, .006), "push %.4f x^3, lines %.5f x" % (F / z**3, H / y)

def bendsum(d):
    """the sum of a cut plane's own bend, plane R cos(th) = d; that bend is -2 d^3 (R^2 - 1)/(R^2 (R^4 - d^2)^(3/2)), worked out by k04 itself from the unit normal"""
    def dens(R):
        f = 1 - 1 / R**2; s2 = 1 - d * d / R / R; tp = d / (R * R * math.sqrt(s2)); return -2 * d**3 * (R * R - 1) / (R * R * (R**4 - d * d) ** 1.5) * math.sqrt(1 + f * R * R * tp * tp) * R * R * s2
    return 4 * PI * simp(lambda u: dens(1 / u) / u**2, 1e-9, 1., 4000)
def ownbend():
    R, t, d, c = sp.symbols("R t d c", positive=True); f = 1 - 1 / R**2; q = sp.sqrt(f * sp.cos(t)**2 + sp.sin(t)**2)
    K = sp.diff(R**3 * f * sp.cos(t) / q, R) / R**3 + sp.diff(sp.sin(t)**2 * (-sp.sin(t) / (R * q)), t) / sp.sin(t)**2
    v = lambda rr, dd: float(K.subs({R: rr, t: sp.acos(sp.Rational(dd) / rr)}).evalf(30)); w = lambda rr, dd: float(-2 * dd**3 * (rr**2 - 1) / (rr**2 * (rr**4 - dd**2) ** sp.Rational(3, 2)))
    return all(near(v(x, y), w(x, y), 1e-9) for x in (sp.Rational(6, 5), 2, 5) for y in (sp.Rational(1, 10), sp.Rational(1, 2)))

def k04(m=0):
    """gravity's strength unlike, rulers joined at our plane: E = (c^4/8 pi)(w+ - w-) x sum of own bend. Cut: (2/15) dw d^3/r, off toward the side with stronger gravity. Ends: a plane far
    off gives pi^2 r^2/2, so end to end pi r^2 dw/8 = (M/3)(dw/w), just what the hole's own heat law says (a still hole at fixed warmth has free energy M/3)"""
    cut = [bendsum(d) / d**3 for d in (.05, .1)]; lim = cut[0] + (cut[0] - cut[1]) / 3
    mu = .25
    def away(s):                                                                     # marks in which the room is psi^2 flat; plane at s off, no cut
        def g(x):
            q = 1 / (s * s + x * x); return x * x / (1 + mu * q) * mu * (1 + mu * q) * (1 - 3 * mu * q) * -2 * s * q * q
        return 4 * PI * simp(lambda u: g(s * u / (1 - u)) * s / (1 - u)**2, 0, 1 - 1e-7, 6000)
    far = away(60.)
    thermo = (3 * PI / 8) / 3
    return ownbend() and near(lim, -16 * PI / 15, .004) and near(abs(far), PI**2 / 2, .001) and near(2 * abs(far) / (8 * PI), thermo * (1 + m), .001) and lim < 0 and far < 0, \
        "cut %.4f d^3 (-16 pi/15 = %.4f); far %.4f (-pi^2/2 = %.4f)" % (lim, -16 * PI / 15, far, -PI**2 / 2)

def k05(m=0):
    """gravity's first longer term unlike by da: a pull at the very middle, 2 da c^4/(G r), toward the side with more of it. By the plane's own four-way sum (40 r^4/R^8 = 72 - 32), which for a
    plane that meets the edge square is 64 pi^2 whatever its shape; and end to end 9 pi/4 da c^4/G, from the hole's exact weight and heat"""
    R = sp.symbols("R", positive=True); f = 1 - 1 / R**2; q = sp.Rational(1, 2)
    s = {"tR": -sp.diff(f, R, 2) * q, "tth": -sp.diff(f, R) / (2 * R), "Rth": -sp.diff(f, R) / (2 * R), "thph": (1 - f) / R**2}
    euler = sp.simplify(8 * (s["tR"] * s["thph"] + 2 * s["tth"] * s["Rth"])); tide = sum(x**2 for x in (-R**-4, -R**-4, R**-4, R**-4)); E5 = 72 * R**-8
    five = sp.simplify(8 * sum([s["tR"] * s["thph"] * 3, 2 * 3 * s["tth"] * s["Rth"], 0]))  # all three turned ways: t R | three pairs; t i | R j, k i j-sets
    slope = sp.integrate(4 * PI_ * R**2 * euler, (R, 1, sp.oo))
    r, al, T = sp.symbols("r alpha T", positive=True); M = 3 * PI_ / 8 * (r**2 + 2 * al); S = PI_**2 / 2 * r**3 * (1 + 12 * al / r**2); t = r / (2 * PI_ * (r**2 + 4 * al))
    first = sp.simplify(sp.diff(M, r) - t * sp.diff(S, r)) == 0; drop = sp.simplify((sp.diff(M, al) - t * sp.diff(S, al)).subs(al, 0))
    return sp.simplify(euler - (E5 - 8 * tide)) == 0 and sp.simplify(euler - 40 * R**-8) == 0 and slope == (32 + m) * PI_ and first and drop == -sp.Rational(9, 4) * PI_, \
        "slope 32 pi/r, so 2 da/(G r); end to end %s da/G" % drop

def k06(m=0):
    """how alike in the bend: the lean (pi/8) a against the top of K x - (4/15) x^3, K = (4/5) b^2/2 + (pi/8) r/l. Bare, body, 0.667 nm: 1 in 7.5e11 (the record's 7e11). With a fixed
    count of lines the weakest moment is when the lines' part is a quarter of the bend's; that is what E1us and E1u ask"""
    r, l = radius(BODY, ELLS[0]), ELLS[0]; bare = 1 / whole(PI / 8 * r / l * (1 + m)); out = [bare]
    for ell, n in ((ELLS[0], 52000), (ELLS[1], 10500)):
        r0 = radius(BODY, ell); K = lambda x: .8 * lines_e(n, r0, ell) * x**-4 + PI / 8 * r0 / ell * x
        x = (4 * .8 * lines_e(n, r0, ell) / (PI / 8 * r0 / ell)) ** .2; grid = min(K(x * 10 ** (i / 200)) for i in range(-400, 401))
        out += [1 / whole(K(1)), x, 1 / whole(K(x))]; assert near(grid, K(x), 1e-3)
    O["tol"] = out
    return near(bare, 7.45e11) and near(out[1], 7e11, .05) and near(out[3], 8.2e11, .05) and near(out[4], 4.5e11, .05) and near(out[5], 5.1, .05) and near(out[6], 7.5e14, .05), \
        "bare 1 in %.2e; with fewest lines %.1e, hardest at %.2f r: %.1e; at 10.607 um %.1e, hardest at %.1f r: %.1e" % tuple(out)
O = {}

def well(K, c3, lin=0.):
    """depth in P r of K x^2/2 - c3 x^3/3 - x^4/15 - lin x, from its rest place to the lower of its two rims"""
    U = lambda x: K * x * x / 2 - c3 * x**3 / 3 - x**4 / 15 - lin * x; F = lambda x: K * x - c3 * x * x - 4 / 15 * x**3
    disc = math.sqrt(c3 * c3 + 16 / 15 * K); hi, lo = (-c3 + disc) * 15 / 8, (-c3 - disc) * 15 / 8
    return min(U(hi), U(lo)) if not lin else None

def k07(m=0):
    """how alike in gravity's strength and in the longer term, bare, body, 0.667 nm. Strength: force (2/15) g (l/r) x^2; the hollow (some 2e4 quanta of the hole's heat) is down to the 64 that a write
    asks at g = 4.9e-11. Longer term: (2/3)(da/r^2)(l/r) against the most that the bend draws back: da = 5e-21 r^2, a 90th of the bulk's least area; lines at b = 1 bear 1e10 times more"""
    l = ELLS[0]; r = radius(BODY, l); K = PI / 8 * r / l; unit = 4 * PI * push(l) * r**3 / (HB * C / (2 * PI * r)); like = well(K, 0) * unit
    lo, hi = 0., 1e-6
    for _ in range(80):
        g = (lo + hi) / 2; lo, hi = (g, hi) if well(K, 2 / 15 * g * l / r) * unit > 64 * (1 + 99 * m) else (lo, g)
    da = most(K) / (2 / 3 * l / r); l5 = (LP2 * l) ** (1 / 3); lines = .143 / (2 / 3 * l / r); ag = 8 / PI * .4**2 / (4 * 2 / 15 * l / r)
    O["like"] = (like, lo, da, da * r * r / l5**2, math.sqrt(da) * r)
    return near(like, 19600, .05) and near(lo, 4.9e-11, .06) and near(da, 5e-21, .05) and near(da * r * r / l5**2, 1 / 88, .1) and near(lines / da, 5.5e11, .1), \
        "hollow %.0f quanta; strength 1 in %.1e; longer term %.1e r^2 = %.4f least areas (%.0e m); lines %.0e times more; with lines at b = 1: a x g under %.0e" % (like, 1 / lo, da, da * r * r / l5**2, math.sqrt(da) * r, lines / da, ag)

def k08(m=0):
    """unlike strengths, like bends: the hole rests in the middle, exactly and at any size. Mirror-alike shape: both faces bend alike, so each side's step is (3k/kap) x the same table, and the
    weighted sum is a pure push for every pair of strengths. Small unlikeness in k: it rests at s = (k- - k+)/(k^2 (w+ + w-)) w-, w+ on the two sides; stiffness m w+ w- (w+ + w-) k^2, never under nought"""
    w1, w2, k, d1, d2, t, a1, a2 = sp.symbols("w1 w2 k d1 d2 t a1 a2"); x = sp.symbols("x0:4")
    K = sp.diag(*[-k + y * 0 for y in x]); T = (w1 * (K - K.trace() * sp.eye(4)) + w2 * (K - K.trace() * sp.eye(4))); push_ = sp.simplify(T - T[0, 0] * sp.eye(4)) == sp.zeros(4)
    # any face shape K0 that fits for like strengths fits for unlike ones: step is linear in w1 + w2
    K0 = sp.Matrix(4, 4, lambda i, j: sp.Symbol("K%d%d" % (min(i, j), max(i, j)))); S = lambda a, b: a * K0 + b * K0
    lin = sp.expand(S(w1, w2) - (w1 + w2) * K0) == sp.zeros(4)
    s1, s2 = w2 * t, w1 * t * (1 + m)                                                # the shift that leaves the tide's step nought: w1 s1 = w2 s2
    sol = sp.solve([sp.Eq(a1 + a2, k * (s1 + s2))], [t])[t]; rest = sp.simplify(sol - (a1 + a2) / (k * (w1 + w2))) == 0
    return push_ and lin and sp.expand(w1 * s1 - w2 * s2) == 0 and rest, "rests in the middle iff the bends agree, whatever the strengths"

def k09(m=0):
    """rulers: a field that sets gravity's strength can be taken into the ruler. In the ruler where the strength is one and the same: k -> k G^(1/3), standing energy e -> e G^(5/3), longer term
    al -> al G^(-2/3), and k'^2 = e'/6 again. So what is asked then is the bend told in the bulk's own least lengths, l/l5, and no strength by itself"""
    G, e, al, k, Om = sp.symbols("G e alpha k Omega", positive=True); F = 1 / G
    om = F ** sp.Rational(-1, 3); ok = sp.simplify(om**3 * F - 1) == 0; kn = om * k; en = om**5 * e; an = al / om**2
    ok &= sp.simplify(kn - k * G ** sp.Rational(1 + m, 3)) == 0 and sp.simplify(en - e * G ** sp.Rational(5, 3)) == 0 and sp.simplify(an - al * G ** sp.Rational(-2, 3)) == 0
    own = k**2 - G * e / 6; new = kn**2 - en / 6; return bool(ok and sp.simplify(new - G ** sp.Rational(2, 3) * own) == 0), "k G^(1/3), e G^(5/3), al G^(-2/3)"

def bend2(s):                                                                          # a side: G, e (standing energy below nought), q (light field's slope), h (separate's), f (filling), u (slant), H2
    return s.get("G", 1) * (s.get("e", 0) + s.get("q", 0)**2 / 2 + s.get("h", 0)**2 / 2 - s.get("f", 0)**2 / 2) / 6 + s.get("H2", 0) - s.get("u", 0) / s.get("size", 1)**4
def drift(s): return -s.get("G", 1) * (s.get("q", 0)**2 + s.get("h", 0)**2) / 3        # how the bend changes inward

EX = [("turned signs", dict(e=6, v=1, f=.5), dict(e=6, v=-1, f=-.5)),
      ("filling for standing energy", dict(e=6, f=0), dict(e=6.5, f=1)),
      ("a field's slope for standing energy", dict(e=6, q=0), dict(e=5.5, q=1)),
      ("two fields' slopes", dict(e=5.5, q=1), dict(e=5.5, q=.6, h=.8)),
      ("strength for standing energy, rulers joined", dict(G=1, e=6), dict(G=2, e=3)),
      ("light's strength alone", dict(e=6, g5=1), dict(e=6, g5=3)),
      ("a law that scales", dict(G=1, e=6), dict(G=2, e=6 * 2 ** (-5 / 3)))]
def k10(m=0):
    """seven worked pairs of sides with unlike constants: which of bend, change of bend, strength agree. The last agrees in the ruler of k09 only"""
    got = []
    for name, a, b in EX:
        b = dict(b, e=b["e"] * (1 + .01 * m)); A, B = bend2(a), bend2(b); ga, gb = a.get("G", 1), b.get("G", 1)
        got.append((near(A, B, 1e-12), near(drift(a), drift(b), 1e-12) or drift(a) == drift(b), ga == gb, near(A * ga ** (2 / 3), B * gb ** (2 / 3), 1e-12)))
    want = [(1, 1, 1, 1), (1, 1, 1, 1), (1, 0, 1, 1), (1, 1, 1, 1), (1, 1, 0, 0), (1, 1, 1, 1), (0, 1, 0, 1)]
    return [tuple(map(int, g)) for g in got] == want, "bend, its change, strength, bend in own least lengths: %s" % " ".join("".join(map(str, map(int, g))) for g in got)

def k11(m=0):
    """one family and no islands: for any two sides with strengths above nought and field parts of any size there is just one standing energy on the second side that gives like bends; and a path runs to the
    one-constant case along which the bends agree at each step"""
    import random; rnd = random.Random(1); worst = 0
    for _ in range(300):
        G1, G2, e1, q1, q2 = rnd.uniform(.2, 5), rnd.uniform(.2, 5), rnd.uniform(.5, 9), rnd.uniform(0, 3), rnd.uniform(0, 3)
        for i in range(21):
            t = i / 20; g1, g2, p1, p2 = G1 * (1 - t) + t, G2 * (1 - t) + t, q1 * (1 - t), q2 * (1 - t); E1 = e1; E2 = g1 * (E1 + p1**2 / 2) / g2 - p2**2 / 2 + .01 * m
            worst = max(worst, abs(bend2(dict(G=g1, e=E1, q=p1)) - bend2(dict(G=g2, e=E2, q=p2))))
        end = abs(E1 - E2)
        if end > 1e-12: return False, "the path ends off the one-constant case"
    return worst < 1e-12, "300 pairs walked home, bends apart by %.0e at the most" % worst

def k12(m=0):
    """a reason for many constants at once: one law that is even in the heavy field, nothing let in from the depth. A field near its rest falls off inward in one way only, slope = -(sqrt(4k^2 + M^2) - 2k) x value,
    so a value shared at our plane gives one slope on both sides, for any number of fields and weights. And how even the law must be: uneven terms with up to 4 powers of the field over the
    bulk's least-length scale are too big (estimate, record's heavy field at strength one)"""
    k, M, z, lam = sp.symbols("k M z lambda", positive=True); roots = sp.solve(lam**2 - 4 * k * lam - M**2, lam, dict=False)
    lam = sp.Symbol("lam", real=True); roots = sp.solve(lam**2 - 4 * k * lam - M**2, lam); down = [x for x in roots if x.subs({k: 1, M: .3}) < 0]
    one = len(down) == 1 + m and sp.simplify(down[0] - (2 * k - sp.sqrt(4 * k**2 + M**2))) == 0
    t, l = 2e-22, ELLS[0]; kf = math.sqrt(3 * t / l); rel = [l / (4 * t) * kf**n for n in range(1, 7)]; ask = 2 / 7.45e11; n_ok = [x < ask for x in rel]
    return one and n_ok == [False, False, False, True, True, True], "one way in; uneven share for 1, 3, 5 powers: %.0e %.0e %.0e, asked under %.0e" % (rel[0], rel[2], rel[4], ask)

def k13(m=0):
    """what time does. Slants u_i fade as 1/size^4 and the difference of the two squared bends with them; constants never: k1^2 - k2^2 stays. By now, if they took under a tenth of the sky's growth
    at 1 MeV: 3e-57; 5e-53 of the bend"""
    H = 1.66 * math.sqrt(10.75) * 1e-6 / 1.2209e19 / 6.582e-25; then = [2 * math.sqrt(.1) * H * l / C for l in ELLS]; now = [x * (2.35e-10) ** (4 - m) for x in then]
    gap = [bend2(dict(e=6, u=.02, size=s)) - bend2(dict(e=6, u=0, size=s)) for s in (1, 2, 4)]; c = [bend2(dict(e=6, H2=h)) - bend2(dict(e=5, H2=h)) for h in (0, 1, 9)]
    return near(gap[0] / gap[1], 16, 1e-9) and near(gap[1] / gap[2], 16, 1e-6) and near(c[0], c[2], 1e-12) and near(now[0], 2.9e-57, .03) and near(now[1], 4.6e-53, .03), \
        "then %.1e; %.1e, now %.1e; %.1e; an unlike constant stays as it is" % (*then, *now)

def k14(m=0):
    """our plane doesn't seek the like place: with a push and no weight to speak of it runs off a place where the pace is highest, as exp(2 sqrt|A''| t). Run in steps: A = -z^2/2"""
    z, v, dt = 1e-6, 2e-6, 1e-4
    for _ in range(int(3 / dt)):
        acc = lambda y: 4 * y * (-1 if m else 1); v += dt / 2 * acc(z); z += dt * v; v += dt / 2 * acc(z)
    return near(math.log(z / 1e-6) / 3, 2, .01), "grows at rate %.3f, 2 is the law" % (math.log(abs(z) / 1e-6) / 3)

def k15(m=0):
    """one constant isn't enough by itself: with gravity's longer term one standing energy allows two bends (al = 1/6 l^2: k^2 = 1 and 2 give the same), and a slant parts them as well"""
    k2, al = sp.symbols("k2 al"); E = 6 * k2 - 12 * al * k2**2; two = sp.solve(E.subs(al, sp.Rational(1, 6)) - 4, k2)
    return sorted(two) == [1, 2 + m] and bend2(dict(e=6, u=.01)) != bend2(dict(e=6)), "bends squared %s from one constant" % two

def k16(m=0):
    """with lines instead: the most unlikeness a that a plane at rest within half a radius of the middle bears, by the plane solved outright: b = 0.5, 0.6, 0.8, 1, 1.41. In counts for a body, and what
    HEAVY then asks (goes as the root of the field)"""
    out = []
    for b in (.5, .6, .8, 1., 1.41):
        lo, hi = .2, .62
        for _ in range(30):
            a = (lo + hi) / 2; z, F = sheet(PI / 2 - a, b * b / 2, n=1200); lo, hi = (a, hi) if z < .5 else (lo, a)
        out.append(8 / PI * F * (1 + m))
    n = [[math.sqrt(x * x / 2 / lines_e(1, radius(BODY, l), l)) for x in (.5, 1., 1.41)] for l in ELLS]
    heavy = [180 * math.sqrt(1. / math.sqrt(2 * lines_e(52000, radius(BODY, ELLS[0]), ELLS[0]))), 4 * math.sqrt(1. / math.sqrt(2 * lines_e(10500, radius(BODY, ELLS[1]), ELLS[1])))]
    O["bear"] = (out, n, heavy)
    return all(near(x, y, .04) for x, y in zip(out, (.079, .135, .26, .363, .58))) and near(n[0][1], 2.0e9, .05) and near(n[1][1], 7.9e7, .06) and near(heavy[0], 3.5e4, .05), \
        "a %s; weaker side over stronger at b = 1.41: %.2f; lines for b = 0.5, 1, 1.41: %s; %s; ends over %.1e; %.0f TeV" % (" ".join("%.3f" % x for x in out), (1 - out[-1]) / (1 + out[-1]), *[" ".join("%.1e" % y for y in x) for x in n], *heavy)

def k17(m=0):
    """if they're unlike and nothing is done: a body's hole is a radius off in 5e-22; 3e-19 s at a = 1/2; the write takes 10 to 14 ms. A hole that shrinks slips at r = l (a/0.467)^(2/3);
    what it still weighs then, over a wide hole of ten l: 3 in 100 at a = 0.1, 1 in 700 at 0.01"""
    off = lambda a, l: math.sqrt(2 * radius(BODY, l) * l / a) / C; slip = lambda a: (a * PI / 8 / (2 / 3 * (PI / 8) ** 1.5 * math.sqrt(1.25))) ** (2 / 3)
    left = lambda a: 3 * PI / 8 * slip(a) ** 2 / 5 * (1 + m); O["slip"] = [off(.5, l) for l in ELLS] + [slip(.1), left(.1), slip(.01), left(.01)]
    drag = PI / 8 * 1e-11 * C; creep = radius(BODY, ELLS[0]) / drag
    sun = 3 * PI / 8 * slip(.5)**2 * ELLS[1] * 2 / (2 * 2953.)
    return near(off(.5, ELLS[0]), 5e-22, .05) and near(off(.5, ELLS[1]), 3.2e-19, .05) and near(left(.1), .030, .06) and near(left(.01), 1.4e-3, .06) and creep < 1e-13 and sun < 1e-8, \
        "off in %.1e; %.1e s; slip at %.2f l with %.3f left, %.3f l with %.4f; at a = 1e-11 in %.0e s; a Sun's hole loses %.0e" % (*O["slip"], creep, sun)

def k18(m=0):
    """how far in: another make-up of the bulk at depth z sends the hole's own pull back unlike, some r^2/z^3 of its weight for a wholly unlike side. Against the bare hold's most: nothing is asked past 0.06 l,
    5 million radii; beside our plane the change of the bend has to agree to some 1 in 2e4 over l^2 (estimates, good to a few times)"""
    l = ELLS[0]; r = radius(BODY, l); a = whole(PI / 8 * r / l) / 2; z = (r * r * l / a) ** (1 / 3); slope = a * l / r
    return near(z / l, .062 * (1 + m), .05) and near(z, 4.1e-11, .05) and near(slope, 5.3e-5, .05), "asked in to %.3f l = %.1e m, %.0e radii; change of the bend to %.1e" % (z / l, z, z / r, slope)

def k19(m=0):
    """weighing can't tell one combination from another: for like bends the swing off each side is the same, so what two weights feel takes the mean of w alone, at every distance; with unlike bends the far pull goes up by 3 a^2.
    Solved by steps for waves of five lengths, w = 1 and 3 against 2 and 2"""
    def side(p, k):                                                                   # inward: y'' - 4k y' - p^2 e^(2kz) y = 0, falling; its slope at z = 0
        z, h, v = 12 / max(k, p) ** .5, None, None; z = math.log(40 / p + 1) if k else 20; n = 20000; h = -z / n; u = -p * math.exp(k * z)
        f = lambda x, s: p * p * math.exp(2 * k * x) + 4 * k * s - s * s
        for _ in range(n):
            a = f(z, u); b = f(z + h / 2, u + h / 2 * a); c = f(z + h / 2, u + h / 2 * b); d = f(z + h, u + h * c); u += h / 6 * (a + 2 * b + 2 * c + d); z += h
        return u
    same = all(near(1 * side(p, 1.) + 3 * side(p, 1. + .2 * m), 4 * side(p, 1.), 1e-9) for p in (.3, 1, 3)); a = .3; far = 1 + 3 * a * a
    t = (1 - a) / (1 + a); return same and near(far, 4 * (1 - t + t * t) / (1 + t) ** 2, 1e-12), "like bends, unlike strengths: one pull; bends unlike by 0.3: far pull %.2f times" % far

def k20(m=0):
    """the count. A side: standing energy, strength, longer term; value and slope of the heavy, the light, the separate field; the strength and the filling of the bulk's own light; slant; width of the other hidden ways. Our plane:
    push, field term, layer, and what it hands to each of three fields and to the filling. Settled by the law at our plane: the push, two values shared, three steps of slope, one of the filling"""
    side = "e G al v v' x x' y y' g q u w".split(); plane = "push term layer hand1 hand2 hand3 charge".split(); law = "push share share step step step charge".split()
    asked = "bend strength longer change".split(); total = 2 * len(side) + len(plane); free = total - len(law) - len(asked) + m; quiet = free - 2 * 4  # nothing from the depth: 3 slopes and a slant a side are set
    return (len(side), total, len(law), len(asked), free, quiet) == (13, 33, 7, 4, 22, 14), "%d a side, %d in all; %d settled by the law, %d asked by a bare hold, %d free; %d if nothing comes in from the depth" % (len(side), total, len(law), len(asked), free, quiet)

def k21(m=0):
    """position n: while its face is white (66 beats) a hole that n's plane cuts shifts by 3e-5 of its radius at the most, however unlike n's two sides are (a = 1)"""
    x = [.5 * 66**2 * radius(BODY, l) / l * (1 + 99 * m) for l in ELLS]; return near(x[0], 2.8e-5, .03) and x[1] < 5e-8, "%.1e; %.1e radii" % tuple(x)

def k22(m=0):
    """no trade between terms serves for every hole: lean, strength and longer term go as r^2, r and 1/r beside the plane's push, so two sizes of hole already ask each to vanish by itself"""
    r, A, B, D = sp.symbols("r A B D"); f = A * r**2 + B * r * (0 if m else 1) + D / r; sol = sp.solve([f.subs(r, x) for x in (1, 2, 3)], [A, B, D], dict=True)
    return sol == [{A: 0, B: 0, D: 0}], "three sizes, three noughts"

# ---- the second reader's four
def k27(m=0):
    """lines once more, with the edge kept under b = 1.414, where ripples begin: k16's last entry has 1.49 there. The most is borne at b = 1.1 with the edge half a radius off: a = 0.78, the weaker side 0.12 of the
    stronger. Never a = 1: where the far side bends up (a slope, 839) no count does"""
    at = lambda b, x: 8 / PI * sheet(PI / 2 - x, b * b / 2, n=1500)[1]; lim = math.sqrt(2) * (1 + .2 * m); best = [(at(b, math.acos(math.sqrt(b / lim)) - 1e-4), b) for b in (.9, 1., 1.1, 1.2)]
    a, b = max(best); off = math.sqrt(1 - b / lim); return near(a, .78, .02) and b == 1.1 and a < 1 and near(off, .47, .03), "lean %.2f at b = %.1f, edge at %.2f r: weaker over stronger %.2f" % (a, b, off, (1 - a) / (1 + a))

def k28(m=0):
    """a step in gravity's strength that is a field's doing costs push. In the ruler of one strength that field weighs c0 (d ln G)^2/(16 pi G), c0 = 4/3 for a bare field and 1/3 + 1/3 for the width of three small ways;
    a step D within t costs c0 D^2/(16 pi G t) and as much in height. Under the whole push 3k/(4 pi G): D^2 <= 6 k t/c0"""
    D, t, k, G, c0 = sp.symbols("D t k G c0", positive=True); d2 = sp.solve(sp.Eq((2 + m) * c0 * D**2 / (16 * PI_ * G * t), 3 * k / (4 * PI_ * G)), D**2)[0]
    top = [math.sqrt(6 * x / ELLS[0] / (2 / 3)) for x in (5e-22, 8.5e-18)]; return sp.simplify(d2 - 6 * k * t / c0) == 0 and near(top[0], 2.6e-6, .03) and near(top[1], 3.4e-4, .03), "strengths apart by %.1e at the most, %.1e for a plane as thick as the hole" % tuple(top)

def k29(m=0):
    """an even filling (a field with one index for each way of the bulk, which a charged plane steps) takes from the bend: it weighs + q^2/2 as standing energy does above nought. From the action, as k01"""
    N, A, q, x, V = sp.symbols("N A q x V", positive=True); L = x**2 * sp.exp(-4 * A) / (2 * N); lay = sp.solve(sp.Eq(sp.diff(L, x), q), x)[0]   # x: the potential's slope; its push is the same all along
    rule = sp.simplify(sp.diff(L, N).subs(x, lay) * sp.exp(-4 * A)); standing = sp.diff(-N * sp.exp(4 * A) * V, N) * sp.exp(-4 * A)
    return sp.simplify(rule - standing.subs(V, q**2 / 2 * (1 - 2 * m))) == 0 and bend2(dict(e=6, f=1)) < bend2(dict(e=6)), "weighs as V = + q^2/2"

def k30(m=0):
    """of the two bends that one constant allows with a longer term, the second has gravity's own waves weigh below nought: 1 - 4 al k^2, what they weigh, is + and - the same at the two"""
    x, al = sp.symbols("x al", positive=True); y = 1 / (2 * al) - x; g = lambda v: 6 * v - 12 * al * v**2
    return sp.simplify(g(x) - g(y)) == 0 and sp.simplify((1 - 4 * al * x) + (1 - 4 * al * y) + m) == 0, "one bend with its waves above nought"

# ---- words
PAGE, TSV = os.path.join(UP, "SIDES-1053.md"), os.path.join(UP, "SIDES-1053.tsv")
QUOTES = [
          ("GIVENS-1044.md", "ONE is the better given."), ("CHECK-GIVENS-1044.md", "one constant also allows a fall on one side and a"),
          ("BULKLAW-1047.md", "the bend beside our plane is the same on both sides"), ("MIDHOLD-994.md", "the trip asks for sides alike to 0.27 to 0.8"),
          ("GIVENS-1044.md", "to 1.5 a² for sides unlike by a")]
def k23(m=0):
    """the record's words that the page leans on stand where it says, and the ones it wants changed stand once"""
    bad = [q for f, q in QUOTES if flat(q + ("!" if m else "")) not in flat(read(os.path.join(D68, f)))]; return not bad, "missing: %s" % bad if bad else "%d quotations stand" % len(QUOTES)

def k24(m=0):
    """form: at most 130 lines (dated notes counted) of at most 121 marks (tables and equations aside), a row a way in the .tsv, all of one width"""
    L = read(PAGE).rstrip("\n").split("\n"); P = [x for x in L if not x.startswith(("|", "    "))]; long_ = [x[:30] for x in P if len(x) > 121 - m * 80]; T = [x.split("\t") for x in read(TSV).rstrip("\n").split("\n")]
    return len(P) <= 130 and not long_ and len({len(x) for x in T}) == 1 and len(T) > 12, "%d lines and %d of tables and equations, too long: %s; %d rows" % (len(P), len(L) - len(P), long_[:3], len(T) - 1)

def k25(m=0):
    """steps: if our bulk were of print's best-known kind (l^3/G5 = 2N^2/pi, recalled), N is 5e25; 8e29, and one step more on one side parts the bends by 1/(4N) (estimate)"""
    N = [math.sqrt(PI / 2) * l / math.sqrt(LP2) * (1 + m) for l in ELLS]; return near(N[0], 5.2e25, .02) and near(N[1], 8.2e29, .02) and 1 / (4 * N[0]) < 2 / 7.45e11 * 1e-12, "N = %.1e; %.1e, a step %.0e" % (*N, 1 / (4 * N[0]))

def k26(m=0):
    """a lopsided layer: layers at depths z add up -(1/15)(x + z)^4, so with their middle at nought a steady pull (4/15) <z^3>; against the bare hold's most it may be 1e-4 r lopsided, 8e-22 m"""
    x, a, b = sp.symbols("x a b"); wa = b / (a + b); E = -sp.Rational(1, 15) * (wa * (x + a)**4 + (1 - wa) * (x - b)**4)       # two layers, middle at nought
    pull = -sp.diff(E, x).subs(x, 0); third = wa * a**3 - (1 - wa) * b**3; r = radius(BODY, ELLS[0]); z = (most(PI / 8 * r / ELLS[0]) * 15 / 4) ** (1 / 3)
    return sp.simplify(pull - sp.Rational(4 + m, 15) * third) == 0 and near(z, 1e-4, .05) and near(z * r, 8.5e-22, .05), "%.1e r = %.1e m" % (z, z * r)

CHECKS = [v for n, v in sorted(globals().items()) if re.fullmatch(r"k\d\d", n)]
def lean(text=None):
    p = os.path.join(HERE, "Sides1053.lean"); t = read(p) if text is None else text
    if text is not None: p = os.path.join(tempfile.gettempdir(), "broken_%d.lean" % os.getpid()); open(p, "w", encoding="utf8").write(t)
    r = subprocess.run([LEAN, p], capture_output=True, text=True, timeout=55); ok = r.returncode == 0 and "error" not in r.stdout and not re.search(r"\bsorry\b|\baxiom\b", t)
    if text is not None: os.remove(p)
    return ok
FALSE = [("↔ e2 = G1 * (e1 + s1) - s2", "↔ e2 = G1 * (e1 + s1) + s2"), ("1 * (9 + 3) = 3 * (2 + 2)", "1 * (9 + 3) = 3 * (2 + 3)"), ("⟨1, 2, by decide⟩\n\n/-- 7b", "⟨1, 3, by decide⟩\n\n/-- 7b"),
         ("(diff : x ≠ y)", "(diff : x = y)"), ("(even : ∀ s, amount (turn s) = amount s)", "(even : ∀ s, amount (turn s) = amount (turn s))"), ("(outdo : lean_ < lines)", "(outdo : lean_ > lines)")]

def main(a):
    rc = 0
    if "--selftest" in a or "--words" in a or not a:
        for f in CHECKS if "--words" not in a else (k23, k24):
            try: ok, msg = f()
            except Exception as e: ok, msg = False, "%s: %s" % (type(e).__name__, e)
            rc += not ok; print("%s %s  %s" % (f.__name__, "ok  " if ok else "FAIL", msg))
    if "--mutants" in a:
        n = 0
        for f in CHECKS:
            try: ok = f(1)[0]
            except Exception: ok = False
            n += not ok; rc += ok; print("%s %s" % (f.__name__, "NOT caught" if ok else "caught"))
        print("%d broken copies caught of %d" % (n, len(CHECKS)))
    if "--lean" in a:
        ok = lean(); rc += not ok; print("Lean", "clean" if ok else "FAILS"); t = read(os.path.join(HERE, "Sides1053.lean"))
        for x, y in FALSE:
            if x not in t: rc += 1; print("not found:", x); continue
            ok = lean(t.replace(x, y)); rc += ok; print("NOT refused" if ok else "refused", y[:60])
    return rc
if __name__ == "__main__": sys.exit(main(sys.argv[1:]))
