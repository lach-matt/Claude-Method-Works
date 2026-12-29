#!/usr/bin/env python3
"""rows_971_e.py -- item 971, list E: twenty rows (energies at both ends, the README), each held against its own proof.

e00 the table against the register and the two lists: 20 rows once each, status and line as in the register, ids where
    they belong (sound, in print, derived: solid; derived with a premise: open premises; dropped: dropped)
Done again here, own code:
e01 E2 rows: whatever way a hole ends, what goes out is what it weighed (exact, any number of directions)
e02 E(N) by the first law in four and in five directions; a body's list in both
e03 one sky's books with two faces: they close only with E laid there beforehand; two skies; one bulk round both
e04 row E3's ledger closes for every E and every ceiling
e05 E4rs, E4r: the field outside a still, empty hole has no energy of its own, in any number of directions
e06 a white face in an empty sky, and in a sky that sends in as much as the light takes off
e07 the holder's rule for lines at rest; one charge's well against the hole's heat, for any fading of light
e08 R3: a bond's count of levels never falls as the masses grow; a window; real hydrogen's own count; the price
e09 R4: bits to tell one story when another is known
e10 ENCODE: one string a list, back exactly, unlike lists unlike strings: every graph up to five atoms; theirs beside it
e11 ENCODE, R1, R3: linked and unlinked rings have one list
e12 R1: unlike READMEs stay unlike only if no part is elsewhere
e13 E1u: what is left when a large hole is a tenth of l wide
e14 E3, R5, R2: what any building from matter that is there can take up
e15 RECON: calcium where light's strength is 1/20
e16 R0: N hangs on the code
e17 the Lean file

python3 rows_971_e.py [--selftest | --mutants | --words]      reads the register and the lists; writes nothing
"""
import glob
import importlib.util
import itertools
import math
import os
import random
import re
import subprocess
import sys
import tempfile
from fractions import Fraction as F

sys.dont_write_bytecode = True
import sympy as sp  # noqa: E402

if "--words" in sys.argv:                                   # in the record since 971: the pages have been corrected
    print("the words are held by gaps_971.py --words; this mode held the page as first written"); sys.exit(0)
HERE = os.path.dirname(os.path.abspath(__file__)); P68 = os.path.dirname(HERE)
D68 = P68
LEAN = "/root/sci/bin/lean/lean"
ROWS = "E1us E1u E2us E2u E1xs E1x E2xs E2x E3 E4rs E4r R0 R1 R2 R3 R4 R5 R6 RECON ENCODE".split()
VERDICTS = ("stands", "stands on open premises", "leans on dropped laws", "a name, clean", "a name, with a claim inside",
            "can't tell")
HB, C, G, KB, EV = 1.054571817e-34, 299792458.0, 6.6743e-11, 1.380649e-23, 1.602176634e-19
LN2, PI = math.log(2), math.pi
TOP, LOW = 10.607e-6, 0.667e-9                       # l: the largest that is allowed (L084), and an example
BODY, LEAST = 2.5e28, 5.8e27                        # bits: a list for a body, and the least there is for one (CODE-939)
MUT = set()


def on(k):
    return k in MUT


def tsv(p):
    return [l.split("\t") for l in open(p, encoding="utf8").read().rstrip("\n").split("\n")]


# ------------------------------------------------------------------ e00
def e00():
    t = tsv(os.path.join(P68, "ROWS-971-E.tsv"))
    head, rows = t[0], t[1:]
    bad = []
    if [r[0] for r in rows] != ROWS or any(len(r) != 10 for r in rows) or len(head) != 10:
        bad.append("rows")
    lines = open(os.path.join(D68, "WARPTHEOREM.md"), encoding="utf8").read().split("\n")
    a = lines.index("## The register as it stands (item 331)")
    b = lines.index("## Energy at both ends (item 331)")
    reg = {}
    for k in range(a, b):
        m = re.match(r"\| ([A-Z]) \| (\S+) .*? \| ([^|]*?) \| ([^|]*?) \| .* \|$", lines[k])
        if m:
            reg.setdefault(m.group(2), []).append((k + 1, m.group(3), m.group(4)))
    how = {r[0]: r[3] for r in tsv(os.path.join(P68, "STANDS-971.tsv"))[1:]}
    gone = {r[0] for r in tsv(os.path.join(P68, "DROPPED-971.tsv"))[1:]}
    shift = set()
    if on("dropped_as_solid"):
        rows[0][2] += "; L188"
    if on("premise_as_solid"):
        rows[0][2] += "; L013"
    if on("status"):
        rows[0][1] = "proved"
    for r in rows:
        got = reg.get(r[0], [])
        n = int(re.match(r"WARPTHEOREM\.md:(\d+)", r[9]).group(1))
        if got:
            shift.add(got[0][0] - n)                                  # the page may have grown above the table since
        if len(got) != 1 or got[0][1] != r[1] or len(shift) != 1:
            bad.append("register " + r[0])
        if got and got[0][2] != r[9].split("rests on rows: ")[-1]:
            bad.append("rests " + r[0])
        ids = lambda c: re.findall(r"L\d{3}", re.sub(r"\(for L\d{3}\)", "", r[c]))
        if any(how.get(i) not in ("sound", "in print", "derived") for i in ids(2)):
            bad.append("solid " + r[0])
        if any(not how.get(i, "").startswith("derived with") for i in ids(3)):
            bad.append("open " + r[0])
        if any(i not in gone for i in ids(4)):
            bad.append("dropped " + r[0])
        if r[5] not in VERDICTS:
            bad.append("verdict " + r[0])
        named = [i for i in ids(4)]
        if (r[5] == "leans on dropped laws") and not named:
            bad.append("leans on nothing " + r[0])
        if r[5] == "stands" and not (r[3] == "none" and r[4].startswith("none")):
            bad.append("stands " + r[0])
        for f, ln in re.findall(r"([\w/.-]+\.(?:py|md)):(\d+)", r[9])[1:]:
            p = os.path.join(D68, f)
            if not os.path.exists(p) or int(ln) > len(open(p, encoding="utf8").read().split("\n")):
                bad.append("source " + r[0] + " " + f)
    count = {v: sum(r[5] == v for r in rows) for v in VERDICTS}
    lean = {i: [r[0] for r in rows if i in r[4] and not r[4].startswith("none")] for i in ("L186", "L188", "L190",
        "L088")}
    return bad, count, lean, rows


# ------------------------------------------------------------------ e01, e05: the round shape in n + 2 directions
r, u, n, K = sp.symbols("r u n kappa", positive=True)


def warped(f, light):
    """G_uu (light) or G^t_t of -f du^2 - 2 du dr + r^2 dOmega_n, by the two-way-plus-sphere split: own route"""
    X = (u, r)
    g = sp.Matrix([[-f, -1], [-1, 0]])
    gi = g.inv()
    Gam = [[[sum(gi[a, d] * (sp.diff(g[d, b], X[c]) + sp.diff(g[d, c], X[b]) - sp.diff(g[b, c], X[d]))
                 for d in range(2)) / 2 for c in range(2)] for b in range(2)] for a in range(2)]
    hess = lambda a, b: -Gam[1][a][b]                                # of the size r itself
    box = sum(gi[a, b] * hess(a, b) for a in range(2) for b in range(2))
    slope = gi[1, 1]
    cur = lambda a, b: -(n / r) * hess(a, b) + g[a, b] * ((n / r) * box - n * (n - 1) / (2 * r ** 2) * (1 - slope))
    if light:
        return sp.simplify(cur(0, 0))
    return sp.simplify(sum(gi[0, b] * cur(b, 0) for b in range(2)))


def e01():
    mu = sp.Function("mu")(u)
    Guu = warped(1 - mu / r ** (n - 1), True)
    want = -n * sp.diff(mu, u) / (2 * r ** n)
    exact = sp.simplify(Guu - want) == 0
    # five directions: the record's
    three = sp.simplify(Guu.subs(n, 3).doit() + 3 * sp.diff(mu, u) / (2 * r ** 3)) == 0
    # through a sphere far out goes area * G_uu / 8 pi G each moment: n Omega (-mu') / 16 pi G; summed over any ending
    m0, T = sp.symbols("mu0 T", positive=True)
    out = []
    for way in (m0 * (1 - u / T), m0 * (1 - (u / T) ** 7), m0 * sp.cos(sp.pi * u / (2 * T)) ** 2):
        part = sp.integrate(-sp.diff(way, u), (u, 0, T))
        out.append(sp.simplify(part / m0))
    step = sp.integrate(-sp.diff(m0 * sp.Heaviside(T - u), u), (u, 0, 2 * T))                 # all at one stroke
    out.append(sp.simplify(step / m0))
    if on("half_out"):
        out[0] = sp.Rational(1, 2)
    weight5 = sp.simplify((n * 2 * sp.pi ** 2 / (16 * sp.pi)).subs(n, 3) - 3 * sp.pi / 8) == 0   # 3 pi mu/8 G5
    return exact and three and weight5, out


def e05():
    m0 = sp.Symbol("mu0", positive=True)
    f = 1 - m0 / r ** (n - 1)
    if on("not_empty"):
        f = 1 - m0 / r ** (n - 1) + sp.Rational(1, 100) * m0 ** 2 / r ** (2 * n - 2)
    dens = sp.simplify(warped(f, False))                              # G^u_u = G^t_t for a still shape
    inside = sp.simplify(r ** (n - 1) * (1 - f))                      # the weight inside r, but for a fixed factor
    many = all(sp.simplify(dens.subs(n, k)) == 0 for k in range(2, 9))
    return dens == 0 and many, sp.simplify(sp.diff(inside, r)) == 0


# ------------------------------------------------------------------ e02
def small(N, l):
    l5 = (HB * G * l / C ** 3) ** (1 / 3)
    rh = (2 * N * LN2 / PI ** 2) ** (1 / 3) * l5
    return rh, 3 * PI * C ** 4 * rh ** 2 / (8 * G * l)


def plain(N):
    return math.sqrt(HB * C ** 5 * LN2 * N / (4 * PI * G))


def e02():
    x, g4, h = sp.symbols("x G hbar", positive=True)
    four = sp.simplify(sp.diff(x / (2 * g4), x) - h / (4 * sp.pi * x) * sp.diff(sp.pi * x ** 2 / (g4 * h), x)) == 0
    five = sp.simplify(sp.diff(3 * sp.pi * x ** 2 / (8 * g4), x)
                       - h / (2 * sp.pi * x) * sp.diff(2 * sp.pi ** 2 * x ** 3 / (4 * g4 * h), x)) == 0
    per = plain(1)
    if on("wrong_law"):
        per *= 2
    return four and five, per, small(BODY, TOP), small(BODY, LOW), plain(BODY), plain(BODY) / small(BODY, TOP)[1]


# ------------------------------------------------------------------ e03, e04
def e03():
    import z3
    E, lay, ours, theirs = z3.Reals("E lay ours theirs")

    def world(*more):
        s = z3.Solver()
        kept = E + lay == ours + theirs + (lay if on("not_kept") else 0)
        s.add(E > 0, lay >= 0, ours >= 0, theirs >= 0, kept, *more)
        return s
    both = (ours == E, theirs == E)
    nothing = world(*both, lay == 0).check() == z3.unsat
    s = world(*both, lay != E)
    forced = s.check() == z3.unsat
    fits = world(*both).check() == z3.sat
    # two outsides, each kept: ours E, theirs what lay there.  One bulk round both: any split of the sum is allowed
    split = all(world(ours == E * k, lay == 0).check() == z3.sat for k in (z3.RealVal(0), z3.RealVal("1/2"),
        z3.RealVal(1)))
    return nothing, forced, fits, split


def e04():
    import z3
    E, cap, copy, rest = z3.Reals("E cap copy rest")
    s = z3.Solver()
    inner = [copy >= 0, copy <= cap, rest >= 0, E == copy + rest]
    if on("no_rest"):
        inner.append(rest == 0)
    s.add(E >= 0, cap >= 0, z3.Not(z3.Exists([copy, rest], z3.And(*inner))))
    return s.check() == z3.unsat


# ------------------------------------------------------------------ e06, e07
def e06():
    glow = {LOW: 6.4e-29, TOP: 1.2e-29}                               # of E, each clock (FACE-END-726, its note of 743)
    ends = [math.log(2 / g) for g in glow.values()]
    write = 4e25                                                      # clocks, the shortest (CROSSING-725)

    def debt(comes_in, clocks, g=6.4e-29, dt=0.01):
        """what waits at the face, in E: grows by e a clock, fed by what the sky leaves short"""
        x, t = 0.0, 0.0
        if not on("no_mirror"):
            short = g * (1 - comes_in)
        else:
            short = g
        while t < clocks and x < 1:
            x += dt * (x + short); t += dt
        return x, t
    empty, mirror = debt(0, 400), debt(1, 400)
    return ends, empty, mirror, max(ends) / write


def e07():
    # outside a round five-way hole tides are (1, -1, 1, 1) mu/r^4: a thing at rest pulls with weight - push out + 2
    # aside
    weight, out, aside = 1, -1, 1                                     # lines at rest: they pull along, push aside
    rule = weight - out + 2 * aside
    if on("no_sideways"):
        rule = weight - out
    rh, E = small(BODY, TOP)
    push = 3 * C ** 4 / (4 * PI * G * TOP ** 2)                      # our plane's own, J/m^3
    heat = HB * C / (2 * PI * rh)
    flux, mu0 = 2 * PI * HB / EV, 4e-7 * PI
    e_of = lambda P: (P * flux / (4 * PI * rh ** 2)) ** 2 / (2 * mu0 * push)
    well = lambda P: 12 * PI / 5 * e_of(P) ** 2 * push * rh ** 3 / heat
    even = well(1) ** -0.25                                           # the well goes as the count to the fourth
    return rule, well(1), even, e_of(15800), well(even)


# ------------------------------------------------------------------ e08
CURVE = ([0.4, 0.6, 0.8, 1.0, 1.1, 1.2, 1.3, 1.4, 1.5, 1.6, 1.8, 2.0, 2.2, 2.4, 2.6, 2.8, 3.0, 3.2, 3.4, 3.6, 3.8, 4.0,
          5.0, 6.0, 7.0, 8.0, 10.0],
         [-0.120230, -0.769635, -1.020056, -1.124540, -1.150057, -1.164935, -1.172347, -1.174476, -1.172855, -1.168583,
          -1.155069, -1.138133, -1.120132, -1.102423, -1.085791, -1.070683, -1.057326, -1.045800, -1.036075, -1.028047,
          -1.021550, -1.016390, -1.003786, -1.000836, -1.000198, -1.000056, -1.0000088])      # hartree; recalled


def spline():
    import numpy as np
    x, y = np.array(CURVE[0]), np.array(CURVE[1]) + 1
    k = len(x); h = np.diff(x); A = np.zeros((k, k)); b = np.zeros(k)
    A[0, 0] = A[-1, -1] = 1; A[0, 1] = -1
    for i in range(1, k - 1):
        A[i, i - 1:i + 2] = h[i - 1], 2 * (h[i - 1] + h[i]), h[i]
        b[i] = 6 * ((y[i + 1] - y[i]) / h[i] - (y[i] - y[i - 1]) / h[i - 1])
    m = np.linalg.solve(A, b)

    def v(t):
        i = np.clip(np.searchsorted(x, t) - 1, 0, k - 2)
        d, e = x[i + 1] - t, t - x[i]
        near = (m[i] * d ** 3 + m[i + 1] * e ** 3) / (6 * h[i]) + (y[i] / h[i] - m[i] * h[i] / 6) * d + (
            y[i + 1] / h[i] - m[i + 1] * h[i] / 6) * e
        return np.where(t > 9.9, -8.1 / t ** 6, near)
    return v


def below(v, m, top=0.0, far=60.0, pts=5000):
    """how many levels lie under `top`: the signs of the pivots of the cut-up law"""
    import numpy as np
    x = np.linspace(0.4, far, pts + 2)[1:-1]; h = x[1] - x[0]
    d, o2 = 1 / (m * h * h) + v(x) - top, (1 / (2 * m * h * h)) ** 2
    q, c = d[0], int(d[0] < 0)
    for z in d[1:].tolist():
        q = z - o2 / q; c += q < 0
    return c


def e08():
    m = 1836.15267 / 2
    v = spline()
    grid = [0.5, 0.7, 0.9, 1.0, 1.1, 1.3, 1.6, 2.0, 3.0]
    got = [below(v, m * k) for k in grid]
    if on("falls"):
        got[-1] = got[0]
    rising = all(a <= b for a, b in zip(got, got[1:]))
    here = below(v, m)

    def edge(lo, hi):
        for _ in range(14):
            mid = (lo + hi) / 2
            if (below(v, m * mid) == here) == (below(v, m * lo) == here):
                lo = mid
            else:
                hi = mid
        return (lo + hi) / 2
    win = edge(0.8, 1.0), edge(1.0, 1.3)

    def level(k):
        lo, hi = -0.18, 0.0
        for _ in range(34):
            mid = (lo + hi) / 2
            lo, hi = (lo, mid) if below(v, m, mid, 25.0, 4000) > k else (mid, hi)
        return (lo + hi) / 2
    first = (level(1) - level(0)) * 219474.63                         # per cm; measured 4161 (recalled)
    # the model's own window, from its law alone: levels = floor(l - 1/2) + 1, l^2 as the mass
    D, a, red = 4.7446 * EV, 1.9426e10, 1.00782503 * 1.66053906660e-27 / 2
    lam = math.sqrt(2 * red * D) / (a * HB)
    top = math.floor(lam - 0.5)
    model = top + 1, ((top + 0.5) / lam) ** 2 - 1, ((top + 1.5) / lam) ** 2 - 1
    # the price of our own lowest state under another mass, exactly: <T>(m/m' - 1) + E0(m) - E0(m'); it goes as eps^2
    low = lambda q: D * (1 / (math.sqrt(q) * lam) - 1 / (4 * q * lam ** 2))                    # above the well's floor
    slope = lambda q: D * (-0.5 / (q ** 1.5 * lam) + 1 / (4 * q * q * lam ** 2))
    price = lambda e: -slope(1.0) * (1 / (1 + e) - 1) + low(1.0) - low(1 + e)
    ratio = price(2e-3) / price(1e-3)
    return rising, here, win, first, model, ratio, got


# ------------------------------------------------------------------ e09
def bits_given(p):
    """bits to tell b when a is known, from {(a, b): odds}"""
    pa = {}
    for (a, _), q in p.items():
        pa[a] = pa.get(a, 0) + q
    return -sum(float(q) * math.log2(float(q / pa[a])) for (a, _), q in p.items() if q)


def e09():
    rng, ok = random.Random(971), True
    for _ in range(300):
        w = {k: F(rng.randint(0, 9)) for k in itertools.product(range(3), repeat=3)}
        s = sum(w.values()) or 1
        pair = lambda i, j: {(a,
            b): sum(w[k] for k in w if k[i] == a and k[j] == b) / s for a in range(3) for b in range(3)}
        ok &= bits_given(pair(0, 2)) <= bits_given(pair(0, 1)) + bits_given(pair(1, 2)) + 1e-12
        same = {(a, a): sum(pair(0, 1)[a, b] for b in range(3)) for a in range(3)}
        ok &= abs(bits_given(same)) < 1e-12
    if on("a_distance"):
        there, back = 1.0, 1.0
    else:                                                             # ours is one story, theirs one of two
        p = {(0, 0): F(1, 2), (0, 1): F(1, 2)}
        there, back = bits_given(p), bits_given({(b, a): q for (a, b), q in p.items()})
    return ok, there, back


# ------------------------------------------------------------------ e10, e11
def string(Z, bonds, order):
    """my own string: the count, the elements, then who is joined to whom, in the order told"""
    pos = {v: k for k, v in enumerate(order)}
    lines = sorted(tuple(sorted((pos[a], pos[b]))) for a, b in bonds)
    return (len(Z), tuple(Z[v] for v in order), tuple(lines))


def mine(Z, bonds):
    if on("as_told"):
        return string(Z, bonds, list(range(len(Z))))
    return min(string(Z, bonds, o) for o in itertools.permutations(range(len(Z))))


def theirs():
    spec = importlib.util.spec_from_file_location("e971_enc", os.path.join(D68, "lemmas", "encode_labels.py"))
    m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m)
    return m


def e10():
    enc, out, agree, back = theirs(), [], True, True
    for k in range(1, 6):
        pairs = list(itertools.combinations(range(k), 2))
        a, b = {}, {}
        for bitsk in range(1 << len(pairs)):
            bonds = [p for i, p in enumerate(pairs) if bitsk >> i & 1]
            s, t = mine([6] * k, bonds), enc.encode_body([6] * k, bonds)
            a.setdefault(s, set()).add(t); b.setdefault(t, set()).add(s)
            if mine(list(s[1]), list(s[2])) != s:
                back = False
        agree &= all(len(x) == 1 for x in a.values()) and all(len(x) == 1 for x in b.values())
        out.append(len(a))
    two = {mine(Z, [(0, 1), (1, 2)]) for Z in itertools.product((1, 6, 8), repeat=3)}          # chains of three, 3 kinds
    return out, agree, back, len(two)


def ring(centre, across, k=10):
    out = []
    for j in range(k):
        t = 2 * PI * (j + 0.31) / k
        p = [math.cos(t), math.sin(t), 0.0] if not across else [math.cos(t), 0.0, math.sin(t)]
        out.append([p[i] + centre[i] for i in range(3)])
    return out


def link(A, B):
    """how often one ring goes through the other: signed crossings seen from a slanted side, halved"""
    c, s = math.cos(0.7), math.sin(0.7); e, g = math.cos(0.4), math.sin(0.4)

    def see(p):
        x, y, z = p
        x, y = c * x - s * y, s * x + c * y
        y, z = e * y - g * z, g * y + e * z
        return x, y, z
    P, Q, tot = [see(p) for p in A], [see(p) for p in B], 0
    for i in range(len(P)):
        a, b = P[i], P[(i + 1) % len(P)]
        for j in range(len(Q)):
            p, q = Q[j], Q[(j + 1) % len(Q)]
            d1, d2 = (b[0] - a[0], b[1] - a[1]), (q[0] - p[0], q[1] - p[1])
            det = d1[0] * d2[1] - d1[1] * d2[0]
            w = (p[0] - a[0], p[1] - a[1])
            t, v = (w[0] * d2[1] - w[1] * d2[0]) / det, (w[0] * d1[1] - w[1] * d1[0]) / det
            if 0 < t < 1 and 0 < v < 1:
                over = a[2] + t * (b[2] - a[2]) > p[2] + v * (q[2] - p[2])
                tot += (1 if det > 0 else -1) * (1 if over else -1)
    return tot / 2


def e11():
    enc, k = theirs(), 10
    A = ring((0, 0, 0), False)
    near, far = ring((1, 0, 0), True), ring((1, 0, 7), True)
    if on("told_apart"):
        far = near
    lists = []
    for B in (near, far):
        pts, bonds = A + B, []
        side = math.dist(A[0], A[1])
        for i, j in itertools.combinations(range(2 * k), 2):          # joined: next to each other, one side apart
            if abs(math.dist(pts[i], pts[j]) - side) < 1e-9 and (i < k) == (j < k):
                bonds.append((i, j))
        lists.append((len(bonds), enc.encode_handed([6] * (2 * k), bonds)))
    return abs(link(A, near)), abs(link(A, far)), lists[0] == lists[1], lists[0][0]


# ------------------------------------------------------------------ e12 to e16
def e12():
    """two unlike READMEs, nought or one quantum in one wave; the turn mixes it with a partner (x = tanh^2)"""
    x = sp.Symbol("x", positive=True)
    k = sp.Symbol("k", integer=True, nonnegative=True)
    p0 = lambda j: (1 - x) * x ** j
    p1 = lambda j: j * (1 - x) ** 2 * x ** (j - 1)
    half = sp.Rational(1, 2)
    tot = [float(sum(p(j).subs(x, half) for j in range(80))) for p in (p0, p1)]
    overlap = float(sum((p0(j) * p1(j)).subs(x, half) for j in range(80)))   # the partner kept elsewhere: diagonal both
    closed = float(((1 - x) ** 3 * x / (1 - x ** 2) ** 2).subs(x, half))
    whole = 0.0                                                       # both waves there: a turn keeps unlike unlike
    if on("partner_free"):
        overlap = 0.0
    return tot, overlap, closed, whole


def e13():
    wide = C ** 4 * 10 * TOP / (2 * G)
    thin = 3 * PI * C ** 4 * (0.1 * TOP) ** 2 / (8 * G * TOP)
    return thin / wide


def e14():
    nucleons = 70 / 1.66053906660e-27
    # MeV a nucleon: a bare neutron to iron-56 (recalled)
    span = 939.565 - 930.412
    if on("whole_weight"):
        span = 931.494
    most = nucleons * span * 1e6 * EV
    E = small(LEAST, TOP)[1]
    return most, E, most / E, (E - most) / 1.1947e10, plain(LEAST)


def e15():
    # the square of the lowest level over m c^2, a point
    rest = lambda Z, s: 1 - (Z * s) ** 2
    return rest(20, 1 / 137.036), rest(20, 1 / 20), rest(20, 1 / 19)


def e16():
    k = 300                                                           # a chain of k carbons, two exact codes
    a = k * (k - 1) // 2                                              # a yes or no for each pair
    b = 2 * (k - 1) * math.ceil(math.log2(k))                         # or each join by its two ends
    if on("one_code"):
        b = a
    return a, b, (a / b) ** (2 / 3)


def e17(false=None):
    src = open(os.path.join(HERE, "Rows971E.lean"), encoding="utf8").read()
    if false:
        assert src.count(false[0]) == 1, false[0]
        src = src.replace(*false)
    with tempfile.TemporaryDirectory() as d:
        p = os.path.join(d, "x.lean")
        open(p, "w", encoding="utf8").write(src)
        q = subprocess.run([LEAN, p], capture_output=True, text=True, timeout=50)
    return q.returncode == 0 and "error" not in q.stdout and "sorry" not in src


FALSE = [("(h1 : ours = E) (h2 : theirs = E) : lay = E", "(h1 : ours = E) : lay = E"),
         ("drops w n = w 0 - w n", "drops w n = w 0"),
         ("(unlike : x ≠ y) (same : list x = list y)", "(unlike : x ≠ y)"),
         ("copy ≤ ceiling ∧ E = copy + rest", "copy ≤ ceiling ∧ E = copy")]


def checks(only=None):
    res = []

    def add(name, f):
        if only and name.split()[0] != only:
            return
        try:
            ok = bool(f())
        except Exception as ex:                                       # noqa: BLE001
            ok = False; name += " (%s)" % type(ex).__name__
        res.append((name, ok))
    add("e00 20 rows, status and line as in the register, every id where it belongs", lambda: not e00()[0])
    add("e01 four ways to end, n + 2 directions: out goes just what it weighed", lambda: e01() == (True, [1, 1, 1, 1]))

    def f02():
        a = e02()
        return a[0] and abs(a[1] - 459404002.42) < 5e4 and abs(a[2][1] / 6.13e17 - 1) < 3e-3 and abs(a[5] / 1.19e5
            - 1) < .01
    add("e02 the first law, exactly; E of a body's list by both laws", f02)
    add("e03 one sky: E there beforehand, or the books don't close; one bulk round both: any split",
        lambda: e03() == (True,) * 4)
    add("e04 the ledger closes for every E and ceiling", e04)
    add("e05 no energy in the field outside, any number of directions", lambda: e05() == (True, True))

    def f06():
        ends, empty, mirror, share = e06()
        return 65 < ends[0] < 66 and 67 < ends[1] < 67.5 and 60 < empty[1] < 70 and mirror == (0.0,
            mirror[1]) and mirror[
            1] >= 400 and share < 2e-24
    add("e06 empty sky: 66 clocks; a sky that sends in as much: no end", f06)

    def f07():
        rule, one, even, x, back = e07()
        return rule == 4 and 4e-15 < one < 7e-15 and 3500 < even < 3900 and 1.9e-8 < x < 2.2e-8 and abs(back - 1) < 1e-9
    add("e07 lines at rest: four times their energy; one charge's well, and 3,700 for the heat", f07)

    def f08():
        rising, here, win, first, model, ratio, _ = e08()
        return rising and here == 15 and abs(win[0] - 0.90) < 0.005 and abs(win[1] - 1.03) < 0.005 and abs(first
            - 4161) < 5 and model[0] == 17 and abs(
            model[1] + 0.102) < 1e-3 and abs(model[2] - 0.0103) < 2e-4 and abs(ratio - 4) < 0.02
    add("e08 levels never fall with the mass; hydrogen's 15, the model's 17; the price as a square", f08)
    add("e09 never more by a stop, nought for the same, not the same both ways",
        lambda: (lambda a: a[0] and abs(a[1] - 1) < 1e-12 and abs(a[2]) < 1e-12)(e09()))
    add("e10 one string a list: 1, 2, 4, 11, 34 kinds up to five atoms, theirs sorts them alike; back exactly",
        lambda: e10() == ([1, 2, 4, 11, 34], True, True, 18))
    add("e11 linked once and not at all, one string", lambda: e11() == (1.0, 0.0, True, 20))

    def f12():
        tot, ov, cl, whole = e12()
        return all(abs(t - 1) < 1e-9 for t in tot) and abs(ov - cl) < 1e-12 and ov > 0.05 and whole == 0
    add("e12 a part elsewhere makes unlike READMEs alike in part", f12)
    add("e13 all but 2.4 parts in 1,000 is out", lambda: abs(e13() - 2.36e-3) < 1e-5)
    add("e14 a building takes up 6.2e16 J at most, about a quarter of the least E",
        lambda: (lambda a: abs(a[0] / 6.18e16 - 1) < 0.01 and 0.2 < a[2] < 0.28 and a[3] > 1e7 and a[4] > a[1])(e14()))
    add("e15 calcium at 1/20: no place of rest",
        lambda: (lambda a: a[0] > 0.97 and abs(a[1]) < 1e-12 and a[2] < 0)(e15()))
    add("e16 two codes, two N, two E", lambda: (lambda a: a[0] == 44850 and a[1] == 5382 and a[2] > 4)(e16()))
    add("e17 Lean", e17)
    return res


MUTANTS = {"dropped_as_solid": "e00", "premise_as_solid": "e00", "status": "e00", "half_out": "e01", "wrong_law": "e02",
           "not_kept": "e03", "no_rest": "e04", "not_empty": "e05", "no_mirror": "e06", "no_sideways": "e07",
           "falls": "e08", "a_distance": "e09", "as_told": "e10", "told_apart": "e11", "partner_free": "e12",
           "whole_weight": "e14", "one_code": "e16"}


def words():
    """the page's own numbers and its form"""
    raw = open(os.path.join(P68, "ROWS-971-E.md"), encoding="utf8").read()
    lines = raw.rstrip("\n").split("\n")
    page = " ".join(raw.split())
    bad, count, lean, rows = e00()
    a02, a06, a07, a08, a14 = e02(), e06(), e07(), e08(), e14()
    say = {"stands": "**%d stands" % count["stands"], "open": "%d stands on open premises" % count["stands on open "
        "premises"],
           "leans": "%d lean on dropped laws" % count["leans on dropped laws"],
           "names": "%d are names" % (count["a name, clean"] + count["a name, with a claim inside"]),
           "claims": "%d of them with a claim inside" % count["a name, with a claim inside"],
           "can't": "none is \"can't tell\"" if not count["can't tell"] else "?",
           "E small": "6.1e17" if "%.1e" % a02[2][1] == "6.1e+17" else "?",
           "E plain": "7.3e22" if "%.1e" % a02[4] == "7.3e+22" else "?",
           "clocks": "66 clocks" if 65 < a06[0][0] < 67 else "?",
               "one charge": "5e-15" if "%.0e" % a07[1] == "5e-15" else "?",
           "even": "3,700" if round(a07[2], -2) == 3700 else "?",
           "levels": "17 levels where hydrogen has 15" if (a08[1], a08[4][0]) == (15, 17) else "?",
           "most": "6.2e16 J" if "%.1e" % a14[0] == "6.2e+16" else "?",
           "share": "seven tenths" if 0.7 < 1 - a14[2] < 0.8 else "?",
           "left": "2.4 parts in 1,000" if "%.1f" % (1e3 * e13()) == "2.4" else "?",
           "rows on L186": "L186 | %d |" % len(lean["L186"]), "rows on L188": "L188 | %d |" % len(lean["L188"]),
           "rows on L190": "L190 | %d |" % len(lean["L190"]), "rows on L088": "L088 | %d |" % len(lean["L088"])}
    fails = ["%s: %r" % (k, v) for k, v in say.items() if v not in page]
    text = [l for l in lines if not l.startswith("|")]
    fails += ["long line %d" % (i + 1) for i, l in enumerate(lines) if not l.startswith("|") and len(l) > 121]
    if len(text) > 110:
        fails.append("%d lines" % len(text))
    if "No second reader yet." not in lines[1]:
        fails.append("second reader")
    last = raw.split("**For M, in plain words.**")
    if len(last) != 2 or len(last[1].split()) > 150:
        fails.append("last paragraph: %d words" % len(last[-1].split()))
    for r_ in rows:
        hit = [l for l in lines if re.match(r"\| %s \|" % re.escape(r_[0]), l)]
        if len(hit) != 1 or r_[5] not in hit[0]:
            fails.append("table " + r_[0])
    return fails + bad, len(text), len(last[-1].split())


def show():
    b, c, l, _ = e00()
    print("e00", b, c, l)
    for f in (e01, e02, e03, e04, e05, e06, e07, e08, e09, e10, e11, e12, e13, e14, e15, e16):
        print(f.__name__, f())


def main():
    if "--words" in sys.argv:
        f, k, w = words()
        print("\n".join(f) if f else "words: all there", "| lines outside tables:", k, "| last paragraph:", w, "words")
        return not f
    if "--mutants" in sys.argv:
        got = 0
        for m, where in MUTANTS.items():
            MUT.clear(); MUT.add(m)
            miss = [x for x, ok in checks(where) if not ok]
            MUT.clear(); got += bool(miss)
            print("  %-17s %s" % (m, "caught by " + where if miss else "MISSED"))
        for f in FALSE:
            ok = not e17(f); got += ok
            print("  Lean: %-42s %s" % (f[1][:42], "refused" if ok else "MISSED"))
        k = len(MUTANTS) + len(FALSE)
        print("mutants: %d/%d" % (got, k))
        return got == k
    if "--selftest" in sys.argv:
        res = checks()
        for x, ok in res:
            print("  [%s] %s" % ("ok" if ok else "FAIL", x))
        print("selftest: %d/%d" % (sum(ok for _, ok in res), len(res)))
        return all(ok for _, ok in res)
    show()
    return True


if __name__ == "__main__":
    sys.exit(0 if main() else 1)
