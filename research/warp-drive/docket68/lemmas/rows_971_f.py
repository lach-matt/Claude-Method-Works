#!/usr/bin/env python3
"""rows_971_f.py: the 24 rows of the trip on sound ground alone (item 971, F). Own code; reads the record, writes
nothing.

c01 the table against the register, c02 against the two lists, c03 every source at its line, c04 the counts.
Solid parts done again: c05 empty holes in four and five directions; c06 no lasting dent, for every l; c07 light gets
away round a hole; c08 what falls is at the middle in finite own time, and a sum of first degree in 4 and 5; c09 the
write's least time; c10 the white face's time against the README's; c11 any fading pulls back; c12 how firmly it's held.
The road: c13 a hole with more room.   Counter-cases: c14 nothing turns, nothing lost; c15 no poles, no hold; c16 a plain
world; c17 unlike sides; c18 no glow; c19 near in the law isn't near for ever.   c20 labels, flashes; c21 light that
falls in.
python3 rows_971_f.py --selftest | --mutants | --words      (each under a minute; one process; numpy, scipy, sympy)"""
import csv, glob, importlib.util, math, os, re, sys
os.environ.setdefault("OPENBLAS_NUM_THREADS", "1"); os.environ.setdefault("OMP_NUM_THREADS", "1")
sys.dont_write_bytecode = True
import numpy as np
import sympy as sp
from scipy.integrate import quad, solve_ivp
from scipy.optimize import brentq

if "--words" in sys.argv:                                   # in the record since 971: the pages have been corrected
    print("the words are held by gaps_971.py --words; this mode held the page as first written"); sys.exit(0)
HERE = os.path.dirname(os.path.abspath(__file__)); P68 = os.path.dirname(HERE)
D68 = P68 + os.sep
PI, LN2 = math.pi, math.log(2)
LP, C, HB, GN, EV = 1.616255e-35, 2.99792458e8, 1.054571817e-34, 6.6743e-11, 1.602176634e-19
ELLS = (0.667e-9, 10.607e-6)
BODY, EXAMPLE, EARTH = 2.5e28, 2742570311524972, 1.3651e66
KINDS = 106.75                                   # the known kinds, spin half at 7/8; two more for gravity's own waves
MINE = ("M1s M1 M1P2xs M1P2x FARs FAR WRITEs WRITE ARRIVALs ARRIVAL G0s GMID SETTLEs SETTLE SETTLEa CLOSEs FACE2s "
        "CLOSE FACE2 SOURCEs SOURCE QB MB RL").split()
OUT = {}


def table(p):
    return list(csv.DictReader(open(p, encoding="utf8"), delimiter="\t", quoting=csv.QUOTE_NONE))


def rows():
    return table(os.path.join(P68, "ROWS-971-F.tsv"))


# ---------------------------------------------------------------- the table
def c01(m=False):
    """the table has the register's 24 rows of group N, in its order, each with its status"""
    s = importlib.util.spec_from_file_location("wt", D68 + "warptheorem.py")
    w = importlib.util.module_from_spec(s); s.loader.exec_module(w)
    reg = {n.split()[0]: st for c, n, st, _ in w.LEMMAS_NOW if c == "N"}
    T = rows()
    if m: T[0]["status now"] = "PROVED on QB"
    return list(reg) == MINE and [r["row"] for r in T] == MINE and all(r["status now"] == reg[r["row"]] for r in T)


def c02(m=False):
    """every law named as dropped is on the dropped list; every other law named is on the list of what stands"""
    drop = {r["id"] for r in table(os.path.join(P68, "DROPPED-971.tsv"))}
    st = {r["id"]: r["how it stands"] for r in table(os.path.join(P68, "STANDS-971.tsv"))}
    ok = len(drop) == 133
    for r in rows():
        d = re.findall(r"L\d{3}", r["dropped laws"]); s = re.findall(r"L\d{3}", r["solid grounds"])
        p = re.findall(r"L\d{3}", r["open premises"])
        if m: s = s + d
        ok &= all(x in drop for x in d) and all(st.get(x) in ("sound", "in print", "derived") for x in s)
        ok &= all(st.get(x, "").startswith("derived with") for x in p)
        ok &= (r["verdict"] == "leans on dropped laws") == bool(d)
    return bool(ok)


def c03(m=False):
    """each source: the file, the line, and the words quoted from that line"""
    n = 0; ok = True
    for r in rows():
        for f, l, q in re.findall(r"([\w./-]+\.(?:md|py)):(\d+)(?: «(.*?)»)?", r["source: file and line"]):
            L = open(D68 + f, encoding="utf8").read().split("\n")[int(l) - 1 + (1 if m else 0)]
            ok &= ("| N | %s " % r["row"] in L) if not q else (q in L); n += 1
    OUT["sources"] = n
    return ok and n > 48


def c04(m=False):
    """the counts: verdicts, laws, premises"""
    T = rows(); v = [r["verdict"] for r in T]
    n = lambda col, w: sum(w in r[col] for r in T)
    OUT.update(lean=v.count("leans on dropped laws"), opened=v.count("stands on open premises"),
               stand=v.count("stands"), plane=n("open premises", "PLANE"), L088=n("dropped laws", "L088"),
               L186=n("dropped laws", "L186"), L034=n("dropped laws", "L034"), L189=n("dropped laws", "L189"),
               watch=n("open premises", "WATCH"), poles=n("open premises", "POLES"),
               edge=sum("EDGE" in r["open premises"] or "NOLOSS" in r["open premises"] for r in T))
    if m: v = v[:-1]
    return len(v) == 24 and OUT["lean"] + OUT["opened"] + OUT["stand"] == 24


# ---------------------------------------------------------------- what is solid
def ricci(g, x):
    n = len(x); gi = g.inv()
    G = [[[sum(gi[a, d] * (sp.diff(g[d, b], x[c]) + sp.diff(g[d, c], x[b]) - sp.diff(g[b, c], x[d]))
               for d in range(n)) / 2 for c in range(n)] for b in range(n)] for a in range(n)]
    R = sp.zeros(n)
    for b in range(n):
        for c in range(b, n):
            R[b, c] = R[c, b] = sp.simplify(sum(sp.diff(G[a][b][c], x[a]) - sp.diff(G[a][b][a], x[c]) + sum(
                G[a][a][d] * G[d][b][c] - G[a][c][d] * G[d][b][a] for d in range(n)) for a in range(n)))
    return R


def vaidya(k, w=0):
    """light that falls in evenly, k angles: the metric in v, r and the angles, and its Ricci"""
    v, r = sp.symbols("v r", positive=True); an = sp.symbols("a1:%d" % (k + 1)); mu = sp.Function("mu")(v)
    f = 1 - mu / r**(k - 1 + w); g = sp.zeros(k + 2); g[0, 0] = -f; g[0, 1] = g[1, 0] = 1; s = r**2
    for i in range(k):
        g[2 + i, 2 + i] = s; s = s * sp.sin(an[i])**2
    return ricci(g, (v, r) + an), v, r, mu


def c05(m=False):
    """the round holes of four and five directions are empty; light falling in adds R_vv above nought and nothing else"""
    for k, want in ((2, 1), (3, sp.Rational(3, 2))):
        R, v, r, mu = vaidya(k, 1 if m else 0)
        if sp.simplify(R[0, 0] - want * sp.diff(mu, v) / r**k) != 0: return False
        if any(sp.simplify(R[i, j]) != 0 for i in range(k + 2) for j in range(k + 2) if (i, j) != (0, 0)): return False
    return True


def c06(m=False):
    """no lasting dent: the three kinds of wave off the round hole in five directions meet a hill, never a dip, l >= 2"""
    l, x, M, n = sp.symbols("l x m n", positive=True)
    H = M + n * (n + 1) / 2 * x
    Q = (n**4 * (n + 1)**2 * x**3 + n * (n + 1) * (4 * (2 * n**2 - 3 * n + 4) * M + n * (n - 2) * (n - 4) * (n + 1))
        * x**2
         - 12 * n * ((n - 4) * M + n * (n + 1) * (n - 2)) * M * x + 16 * M**3 + 4 * n * (n + 2) * M**2)
    q = sp.symbols("q", positive=True)                      # control: four directions, Zerilli's own hill
    zer = (8 * q**2 * (q + 1) + 12 * q**2 * x + 18 * q * x**2 + 9 * x**3) / (2 * q + 3 * x)**2
    if sp.simplify((Q / (16 * H**2)).subs(n, 2).subs(M, 2 * q) - zer) != 0: return False
    y, t = sp.symbols("y t", nonnegative=True)               # l = 2 + t, x = 1/(1 + y): every coefficient above nought
    L = 2 + t
    if m: L = 1 + t
    pos = lambda e: all(c > 0 for c in sp.Poly(sp.expand(e), y, t).coeffs())
    a = (2 * L + 3) * (2 * L + 1) / 4; m5 = L * (L + 2) - 3
    ten = pos(a * (1 + y) + sp.Rational(9, 4)); vec = pos(a * (1 + y) - sp.Rational(27, 4))
    c = sp.Poly(sp.expand(Q.subs(n, 3)), x).all_coeffs()[::-1]
    sca = pos(sum(k.subs(M, m5) * (1 + y)**(3 - i) for i, k in enumerate(c)))
    # and one kind followed: what is smooth at the face is Legendre's P_(l/2)(2 r^2 - 1); it grows as r^l
    P = lambda nu, z: float(sp.re(sp.legendre(nu, z).evalf()))
    grow = all(1.9**k < P(sp.Rational(k, 2), 2 * 400 - 1) / P(sp.Rational(k, 2), 2 * 100 - 1) < 2.1**k for k in (2, 3,
        4))
    return bool(ten and vec and sca and grow)


def c07(m=False):
    """round surfaces let light out: about a hole in our own growing sky, and in a bulk that bends inward; not outward"""
    lam = 1.1e-52
    for M in (1.0, 1e12, 2e30, 1e40, 1e50):                  # kg
        g = GN * M / C**2; f = lambda r: 1 - 2 * g / r - lam * r * r / 3
        a = 2 * g * (1 + 1e-9 + 4 * lam * g * g); b = math.sqrt(3 / lam) - g * 1.0
        if m: b *= 1.5
        if min(f(r) for r in np.geomspace(a * (1 + 1e-6), b * (1 - 1e-6), 4000)) <= 0: return False
    # inward bend: size L/(L + depth), a ball of radius U, c = cos
    U, c, L = sp.symbols("U c L", positive=True)
    om = L / (L + U * c); th = (3 / U + 3 * (-c / (L + U * c))) / om
    inward = sp.simplify(th - 3 / U) == 0
    out = lambda r: 1 - 1e-6 / r**2 - r * r                   # a bulk that bends outward: past its own length no more
    return bool(inward and out(.5) > 0 and out(1.2) < 0)


def fall(d, n=200):
    """own time from the face to the middle for what keeps its place along the line, in r_h/c; d directions of
    time+space"""
    return quad(lambda s: 2 * s * math.sqrt((1 - s * s)**(d - 3) / (1 - (1 - s * s)**(d - 3))) if s > 0 else 0, 0, 1,
                limit=n)[0]


def c08(m=False):
    """within r_h/c (five) and pi/2 of it (four); the law of the inside is of first degree in w and its push in both"""
    ok = abs(fall(5) - 1) < 1e-8 and abs(fall(4) - PI / 2) < 1e-8
    t = sp.symbols("t", positive=True); rh = sp.symbols("r", positive=True); a = sp.Function("a")(t)
    for n, X, acc in ((3, a**2, lambda X: -2), (2, a**sp.Rational(3, 2), lambda X: -sp.Rational(3,
        4) * X**sp.Rational(-1, 3))):
        if m: X = a
        ad2 = (rh / a)**(n - 1) - 1; add = -(n - 1) * rh**(n - 1) / (2 * a**n)       # Einstein's law, inside
        e = sp.expand(sp.diff(X, t, 2)).subs(sp.diff(a, t, 2), add).subs(sp.diff(a, t), sp.sqrt(ad2))
        z = sp.symbols("z", positive=True); ok &= sp.simplify((e - acc(X)).subs(a, z)) == 0
    # so each bit of the wave rides its own path; the falling part alone is gone, and with the joint all is there
    rnd = np.random.default_rng(3); T0 = rnd.normal(1.0, .15, 4000); tau = np.linspace(0, 3, 31)
    down = [float(np.mean(T0 > s)) for s in tau]; both = [float(np.mean(T0 > s) + np.mean(T0 <= s)) for s in tau]
    OUT["fall"] = (fall(5), fall(4))
    return bool(ok and down[0] == 1 and down[-1] == 0 and set(both) == {1.0})


def glow5(g):
    """what a hole of five directions gives off on our plane, times r_h^2: all it would swallow comes from 2 r_h wide"""
    return g * PI**2 / 120 * (1 / (2 * PI))**4 * 4 * PI * 4


def alpha4(z):
    """the same in four: P = alpha/M^2, from sqrt(27) GM/c^2 wide"""
    return z * PI**2 / 120 * (1 / (8 * PI))**4 * 4 * PI * 27


def c09(m=False):
    """the write: as many bits out as in; five: 0.29 N clocks; four: 3 N ln2/(32 pi a) = 2.7 N; the life 9/8 shorter"""
    s = (4 / 3) * glow5(KINDS) * 2 * PI                      # bits of glow (in e's) a clock
    w5 = LN2 / s; a4 = alpha4(KINDS + 2); m2 = LN2 / (4 * PI)
    if m: a4 /= 4                                            # the record's old slip (ROWS-671.md)
    w4 = 3 * LN2 / (32 * PI * a4); direct = (3 / 8) * m2 / a4; life = m2 / (3 * a4)
    OUT.update(w5=w5, w4=w4, life4=life)
    return abs(w4 / direct - 1) < 1e-12 and abs(w4 / life - 9 / 8) < 1e-12 and abs(w4 - 2.72) < .01 and abs(life
        - 2.417) < .002


K3 = (4 / 3)**4 * (3 / (4 * PI))**3 * (PI**2 / 120) * 16 * PI                       # exact: 8/45
A5 = 24 * 1.0369277551433699 * 2 * PI**2 / (2 * PI)**4 * (1 / 3) / (PI / 2)         # one kind's flow in the bulk
K4 = (5 / 4)**5 * (3 / (4 * PI))**4 * A5 * 2 * PI**2 * 8
KL = 4 * PI / 12 * 3 / (4 * PI)                                                     # one lane along a line: 1/4


def white(n, g=KINDS):
    """how long a white face lasts in an empty sky, in clocks: ln(2 E over one clock's glow)"""
    return math.log(2 * 3 * n * LN2 / (4 * PI) / glow5(g))


def part(n, t, g=KINDS, k=3):
    """the most of N that free things with the hole's whole energy carry through its width in t clocks"""
    return (K3 * g * t / (n * LN2))**.25 if k == 3 else (K4 * g * t / (n * LN2))**.2


def c10(m=False):
    """ln N against N: the face's time, the README's time, at every size; lanes along the lines don't mend it"""
    ok = abs(K3 - 8 / 45) < 1e-12 and abs(LN2 / K4 - 6.62) < .01 and abs(KL - .25) < 1e-12
    all_out = LN2 / (K3 * KINDS); cross = brentq(lambda n: all_out * n - white(n), 10, 1e6)
    big = 4 * math.log(2 * (EARTH * LN2 / (4 * PI)) / alpha4(KINDS + 2) / 4)         # clocks of GM/c^3
    w = {"example": white(EXAMPLE), "body": (white(BODY), white(BODY, 20))}
    if m: w["example"] = all_out * EXAMPLE
    lanes = (3.6e8 * 12, BODY * LN2 / (KL * 3.6e8 * 12))
    # Einstein's law alone, no quanta: one grain of 1 eV hugs the face, grows by e a clock, and shuts it at 0.28 E
    en = lambda n, l: 3 * n * LN2 * HB * C / (4 * PI * (2 * n * LN2 / PI**2 * LP**2 * l)**(1 / 3))
    grain = [math.log(.28 * en(n, l) / EV) for n, l in ((EXAMPLE, ELLS[1]), (BODY, ELLS[1]), (BODY, ELLS[0]))]
    ok &= abs(grain[0] - 63.1) < .1; OUT["grain"] = grain
    OUT.update(white=w, big=big, all_out=all_out, cross=cross, ours=part(BODY, 67), bulk=part(BODY, 67, 11, 4),
               lanes=lanes[1], coef=math.exp(white(1.)), coef4=LN2 / (2 * PI * alpha4(KINDS + 2)) / 4)
    return ok and abs(w["example"] - 35.8) < .3 and 65 < w["body"][0] < w["body"][1] < 67.5 and 600 < big < 625 and (
        all(all_out * n > 1e6 * white(n) for n in np.geomspace(7.12e9, 1e66, 60))) and lanes[1] > 1e17


def wall(D, V, s):
    f = lambda u: math.sqrt(2 * V(u) + s * D(u))
    return quad(f, -PI / 2, PI / 2, limit=200)[0]


def c11(m=False):
    """any fading at all: the pull along the lines beats the pull across, so the hole is drawn back; 4/5 e when weak"""
    rnd = np.random.default_rng(11); ok = True               # any wall of one field, any strength that goes by its value
    for j in range(6):
        c = rnd.uniform(-1, 1, 5)
        V = lambda u, c=c: .5 * math.cos(u)**2 * (1 + .6 * c[3] * math.sin(u) + .3 * c[4] * math.cos(4 * u))
        D = (lambda u,
            c=c: (math.cos(u) * (1 + .4 * c[0]) + .5 * c[1] * math.sin(2 * u) + .3 * c[2] * math.cos(3 * u))**2)
        if m: D = lambda u, c=c: -.3 * math.cos(u)**2
        for s in (.05, .7, 1.8):
            h = 1e-4 * s; e0 = wall(D, V, s); de = (wall(D, V, s + h) - wall(D, V, s - h)) / (2 * h)
            To, Ts = e0, e0 - 2 * s * de
            ok &= To > 0 and To >= Ts and Ts > 0
    # the tides at the hole's middle plane: weight less outward pull plus twice the sideways: lines at rest count four
    lines = 1 - (-1) + 2 * 1
    # the pull itself, cos^2's own law, weak lines
    OUT["kappa"] = kappa(1e-4) / 1e-4; big = kappa(5.0)
    return bool(ok and lines == 4 and abs(OUT["kappa"] - .8) < 2e-3 and big > 0)


def kappa(e, law=lambda x: (math.sqrt(1 + 2 * x), 1 / math.sqrt(1 + 2 * x))):
    """the pull back over 4 pi sigma r_h d: (r^2 f T_o h')' = 2 (T_o - T_s) h / r^2, smooth at the face"""
    A = lambda r: (r * r - 1) * law(e / r**4)[0]
    B = lambda r: 2 * (law(e / r**4)[0] - law(e / r**4)[1]) / r**2
    r0 = 1 + 1e-7; h1 = B(1.0) / (2 * law(e)[0])
    s = solve_ivp(lambda r, y: (y[1] / A(r), B(r) * y[0]), (r0, 4e3), (1.0, h1 * A(r0)), rtol=1e-9, atol=1e-13)
    return s.y[1, -1] / s.y[0, -1]


def well(n=15800, ell=ELLS[1]):
    l5 = (LP**2 * ell)**(1 / 3); r = (2 * BODY * LN2 / PI**2)**(1 / 3) * l5; sig = 3 * C**4 / (4 * PI * GN * ell**2)
    e = (n * 2 * PI * HB / EV / (4 * PI * r * r))**2 / (2 * 4e-7 * PI * sig)
    return e, 12 * PI / 5 * e * e * sig * r**3 / (HB * C / (2 * PI * r))


def c12(m=False):
    """the hold through a write: 325 of the hole's own heats deep at 15,800 lines, so heat alone never lifts it out"""
    e, deep = well(158 if m else 15800); swings = 1e29
    OUT.update(e=e, deep=deep, odds=math.log10(swings) - deep / math.log(10))
    return abs(e - 2.0e-8) < 1e-9 and 300 < deep < 350 and OUT["odds"] < -100


def roomy(n, t, kind):
    """room (in bits) of a hole that takes n bits in within t clocks as one flash with all its energy"""
    if kind == "bulk": return (n * LN2 / (K4 * 5 * t)**.2)**1.25 / LN2
    return (n * LN2 / (K3 * {"light": 2, "all": KINDS}[kind] * t)**.25)**(4 / 3) / LN2


def c13(m=False):
    """a road for the white face: a hole with room for N^(4/3) bits takes the README in and gives it out in the time"""
    ok = True
    for k in ("light", "all", "bulk"):
        n1 = roomy(BODY, 10, k)
        if m: n1 = BODY
        l5 = [(LP**2 * x)**(1 / 3) for x in ELLS]; r = [(2 * n1 * LN2 / PI**2)**(1 / 3) * y for y in l5]
        E = [3 * n1 * LN2 * HB * C / (4 * PI * y) for y in r]
        back = part(n1, 10, {"light": 2, "all": KINDS, "bulk": 5}[k], 4 if k == "bulk" else 3) * n1
        slide = max(math.sqrt(8 / PI * a / b) for a, b in zip(r, ELLS)) * 100      # e-folds unheld, |own part| <= 1
        OUT["roomy " + k] = dict(room=n1, wide=(n1 / BODY)**(1 / 3), E=(n1 / BODY)**(2 / 3), J=E, white=white(n1),
            slide=slide)
        ok &= abs(back / BODY - 1) < 1e-9 and white(n1) > 8 * 10 and slide < 1 and all(a < 1e-4 * b for a, b in zip(r,
            ELLS))
    return bool(ok)


# ---------------------------------------------------------------- counter-cases
def c14(m=False):
    """three worlds that lose nothing and in which nothing turns at the middle; outside, all alike up to the end"""
    d = 6; rnd = np.random.default_rng(5)
    S = np.linalg.qr(rnd.normal(size=(d, d)) + 1j * rnd.normal(size=(d, d)))[0]
    if m: S = S * np.linspace(.5, 1.5, d)
    psi = [rnd.normal(size=d) + 1j * rnd.normal(size=d) for _ in range(3)]; psi = [p / np.linalg.norm(p) for p in psi]
    before = [np.einsum("i,ao,j,bp->iaojbp", p, np.eye(d), p.conj(), np.eye(d)).trace(axis1=0, axis2=3) / d for p in psi]
    seen = [np.einsum("aoap->op", b) for b in before]        # what is outside before the end, whatever fell in
    out = [np.einsum("ia,i,ao->o", S, p, np.eye(d)) for p in psi]                    # (1) a fixed last state
    ok = all(np.allclose(x, np.eye(d) / d) for x in seen) and all(
        abs(np.vdot(out[i], out[j]) - np.vdot(psi[i], psi[j])) < 1e-12 for i in range(3) for j in range(3))
    n = 40; P = np.zeros((2 * n, 2 * n))                      # (2) a room at the end: falling runs on into it
    for i in range(2 * n): P[(i + 1) % (2 * n), i] = 1
    w = np.zeros(2 * n); w[3:9] = 1; w /= np.linalg.norm(w); u = np.linalg.matrix_power(P, n) @ w
    ok &= np.allclose(P.T @ P, np.eye(2 * n)) and np.linalg.norm(u[:n]) < 1e-12 and abs(np.linalg.norm(u) - 1) < 1e-12
    k = np.linspace(2, 4, 41); a = np.exp(-(k - 3)**2 / .1)   # (3) size as time: each wave only turns its hand
    return bool(ok and abs(sum(abs(a * np.exp(-9j / k * 1.7))**2) - sum(a**2)) < 1e-12)


def c15(m=False):
    """a world without poles agrees with all that is seen; there a small hole a little off our plane isn't drawn back"""
    bare = kappa(0.0, (lambda x: (1.0, 1.0)) if not m else (lambda x: (1.0, .9)))
    root = lambda x: math.sqrt(1 + 2 * x); square = lambda x: 1 + x                 # two ways light is shut out
    ts = lambda f, x: f(x) - 2 * x * (f(x + 1e-6) - f(x - 1e-6)) / 2e-6
    return abs(bare) < 1e-12 and all(ts(root, x) > 0 for x in (.1, 1, 10, 1e3)) and ts(square, .9) > 0 > ts(square, 1.1)


def c16(m=False):
    """plain four directions fit every weighing: a thin plane's pull differs by 2 l^2/3r^2, as little as one likes"""
    d = lambda l, r: 2 * l * l / (3 * r * r)
    OUT["pull"] = (d(ELLS[1], 52e-6), d(ELLS[0], 52e-6))
    small = [d(l, 52e-6) for l in (ELLS[1], 1e-6, 1e-9, 1e-15)]
    if m: small.reverse()
    return all(a > b for a, b in zip(small, small[1:])) and small[-1] < 1e-20 and .02 < small[0] < .04


def c17(m=False):
    """two sides that bend unlike by any amount give far-off gravity all the same"""
    g = lambda l1, l2, g5: 2 * g5 / (l1 + l2)
    a, b = g(1, 1, 1), g(1.5, .5, 1)
    if m: b = g(1.5, .7, 1)
    return abs(a - b) < 1e-15 and 1 / .5 - 1 / 1.5 > 1


def c18(m=False):
    """nobody could have seen a hole glow: one of our sun's weight gives 1e-28 W and swallows 1e3 W of the old light"""
    M = 1.98841e30 * (1e-15 if m else 1); p = HB * C**6 / (15360 * PI * GN**2 * M**2)
    into = 5.670374e-8 * 2.7255**4 * 4 * PI * 27 * (GN * M / C**2)**2
    OUT["glow"] = (p, into)
    return p / into < 1e-30


def c19(m=False):
    """near in the law isn't near for ever: x' = -x^3 comes to rest at nought from anywhere; with + ex it doesn't"""
    end = lambda e: solve_ivp(lambda t, x: -x**3 + e * x, (0, 4e5), (.3,), rtol=1e-9, atol=1e-12, method="LSODA").y[0,
        -1]
    e = 1e-4; a, b = end(0), end(0 if m else e)
    OUT["rest"] = (a, b, e)
    return a < 2e-3 and abs(b - math.sqrt(e)) < 1e-6 and b > 50 * e


# ---------------------------------------------------------------- the source, the arrival
def c20(m=False):
    """no error only if records share nothing; energy within half a bit's worth spreads a flash 28.5 and 114 clocks"""
    err = lambda s: (1 - math.sqrt(1 - s * s)) / 2
    small, large = 2 * PI**2 / LN2, 8 * PI**2 / LN2
    n = 400; h = 1 / (n + 1); K = (2 * np.eye(n) - np.eye(n, k=1) - np.eye(n, k=-1)) / h**2
    least = np.linalg.eigvalsh(K)[0]                          # the smoothest shape in a band one wide
    if m: least = 1.0
    OUT["flash"] = (small, large)
    return err(0) == 0 and all(err(s) > 0 for s in (1e-3, .1, .9)) and abs(least / PI**2 - 1) < 1e-3


def c21(m=False):
    """a part of the README's energy makes a hole with less room than that part's bits: whole or not at all"""
    p5, p4 = (1.5, 2) if not m else (.9, .9)
    return all(x**p5 < x and x**p4 < x for x in np.linspace(.01, .99, 99))


CHECKS = [c01, c02, c03, c04, c05, c06, c07, c08, c09, c10, c11, c12, c13, c14, c15, c16, c17, c18, c19, c20, c21]


def words():
    for f in CHECKS[3:]: f()
    e = lambda x, k=1: ("%.*e" % (k, x)).replace("e+0", "e").replace("e-0", "e-").replace("e+", "e")
    L, A, B = OUT["roomy light"], OUT["roomy all"], OUT["roomy bulk"]
    w = {"0 stand": OUT["stand"] == 0, "2 stand on open premises": OUT["opened"] == 2,
         "22 lean on dropped laws": OUT["lean"] == 22,
         "ln(1.2 N)": "%.1f" % OUT["coef"] == "1.2", "36 for the example": round(OUT["white"]["example"]) == 36,
         "0.036 N clocks": "%.4f" % OUT["all_out"] == "0.0365", "140 bits": round(OUT["cross"], -1) == 140,
         "5 bits in a million": "%.0f" % (OUT["bulk"] * 1e6) == "5",
             "5 in ten million": "%.0f" % (OUT["ours"] * 1e7) == "5",
         "1.6e19 clocks": e(OUT["lanes"]) == "1.6e19", "4e37 bits": e(L["room"], 0) == "4e37",
         "1,200 times as wide": round(L["wide"], -2) == 1200, "1.4 million times E": "%.1f" % (L["E"] / 1e6) == "1.4",
         "40,000 times E": round(B["E"], -4) == 40000, "87 clocks": round(L["white"]) == 87,
         "83 to 86 clocks": [round(x) for x in OUT["grain"][1:]] == [83, 86],
         "2.2e25; 8.7e23 J": "; ".join(map(e, L["J"])) == "2.2e25; 8.7e23",
             "325 of its own heats": round(OUT["deep"]) == 325,
         "0.29 N": "%.2f" % OUT["w5"] == "0.29", "2.7 N": "%.1f" % OUT["w4"] == "2.7",
             "2.4 N": "%.1f" % OUT["life4"] == "2.4",
         "28.5": "%.1f" % OUT["flash"][0] == "28.5", "114": "%.0f" % OUT["flash"][1] == "114",
         "1e-28 W": e(OUT["glow"][0], 0) in ("9e-29", "1e-28"), "3 in 100": round(OUT["pull"][0] * 100) == 3,
         "%d rows need it" % OUT["plane"]: True, "L088, %d rows" % OUT["L088"]: True,
             "L186, %d rows" % OUT["L186"]: True,
         "L034, %d rows" % OUT["L034"]: True, "L189, %d rows" % OUT["L189"]: True}
    t = open(os.path.join(P68, "ROWS-971-F.md"), encoding="utf8").read(); flat = " ".join(t.split()); bad = 0
    for k, v in w.items():
        ok = v and k in flat; bad += not ok; print("%-28s %s" % (k, "ok" if ok else "BAD"))
    for r in rows():                                          # the page's table says what the .tsv says
        ok = "| %s | " % r["row"] in t and r["what is left, word for word"] in t; bad += not ok
        if not ok: print("BAD row", r["row"])
    L = [x for x in t.split("\n") if not x.startswith("|")]; last = t.split("**For M, in plain words.**")[-1]
    print("lines", len(L), "all", t.count("\n"), "longest", max(map(len, L)), "last paragraph", len(last.split()),
        "words")
    return not bad and t.count("\n") <= 140 and len(L) <= 110 and max(map(len, L)) <= 121 and len(last.split()) <= 150


if __name__ == "__main__":
    a = (sys.argv[1:] or ["--selftest"])[0]
    if a == "--words": sys.exit(0 if words() else 1)
    mut = a == "--mutants"; good = 0
    for f in CHECKS:
        try: r = bool(f(mut))
        except Exception as x:
            r = False
            if not mut: print(repr(x)[:200])
        ok = r != mut; good += ok; print("ok " if ok else "BAD", f.__name__, f.__doc__.split("\n")[0])
    print("%d of %d%s" % (good, len(CHECKS), " broken copies caught" if mut else ""))
    if not mut:
        for k, v in OUT.items(): print("  ", k, v)
    sys.exit(0 if good == len(CHECKS) else 1)
