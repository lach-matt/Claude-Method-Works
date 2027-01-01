#!/usr/bin/env python3
"""rows_f_A.py -- part A of the register written twice (items 998, 1003, 1004): G, H, O and Z, 30 rows.

Checks ROWS-F-A.tsv, RowsF_A.lean and NOTE-F-A.md, and does again by own sums what a plain sentence says in numbers.
  f01 to f12   the sums (each has a broken copy)        t01 to t09   the table, the names, the words, Lean, the note
python3 rows_f_A.py [--selftest | --mutants]            numpy; one process, under a minute each
"""
import csv, math, os, re, subprocess, sys
import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
F = os.path.dirname(HERE)
D68 = "/home/user/Claude-Method-Works/research/warp-drive/docket68"
LEAN = "/root/sci/bin/lean/lean"
ORDER = ("G1 G2 G3 H1 H3 H2 H2tu H2txs H2tx O1a O1bs O1cs O1b O1c O2 O3s O3 O3gs O3g Z1q Z1ts Z1t Z2rs Z2r Z3a Z3bs Z3b "
         "Z3q Z3c Z3d").split()
COLS = ["row", "plain", "formal", "premises", "stands", "ground",
        "what the old words claimed beyond it, and its home", "second road (or –)", "note"]
NEW = {}                                     # premises that aren't in PREMISES-F.tsv: none is needed
G, C, HB, DG = 6.67430e-11, 299792458.0, 1.054571817e-34, 1.5e-15
PI, LN2 = math.pi, math.log(2)
OUT = {}


# ------------------------------------------------------------------------------------------------ the sums
def f01(m=False):
    """a face of 4N ln2 least areas in four directions: 459,404,000 J times root N, good to 5,000 J as G is known"""
    lp2 = HB * G / C ** 3; r = math.sqrt(4 * LN2 * lp2 / (4 * PI)); e = C ** 4 * r / (2 * G) * (1 if not m else 1.0001)
    return abs(e - 459404000) < 500 and 4500 < e * DG / G / 2 < 5500


def hole(D, N, GD):
    """radius and weight of the empty round hole with room for N bits; GD its gravity"""
    area = 4 * N * LN2 * HB * GD / C ** 3
    if D == 4:
        r = math.sqrt(area / (4 * PI)); return r, C ** 4 * r / (2 * GD)
    r = (area / (2 * PI ** 2)) ** (1 / 3); return r, 3 * PI * C ** 4 * r * r / (8 * GD)


def f02(m=False):
    """radius times weight: 3N ln2 hc/4pi in five, N ln2 hc/2pi in four, for any gravity; N^(2/3) and root N; a body"""
    ok = True
    for D, k in ((5, 3 / (4 * PI)), (4, 1 / (2 * PI))):
        for g in (1e-3, 1., 7.):
            GD = g * (G if D == 4 else G * 1e-6); r, w = hole(D, 1e20, GD)
            ok &= abs(r * w / (k * 1e20 * LN2 * HB * C) - 1) < 1e-12
        r8, w8 = hole(D, 8e20, GD); up = 4 if D == 5 else math.sqrt(8)
        ok &= abs(w8 / w - (up if not m else 3)) < 1e-9 and abs(r8 / r - 8 ** (1 / (D - 2))) < 1e-9
    OUT["body"] = ["%.1e" % hole(5, 2.5e28, G * l)[1] for l in (10.607e-6, 0.667e-9)]
    OUT["narrow"] = ["%.0e" % (hole(5, 2.5e28, G * l)[0] / l) for l in (10.607e-6, 0.667e-9)]
    r, w = hole(5, 1e20, 1e-17); R, W = hole(5, 1e20, 8e-17)                   # y = 8: twice as wide, half as heavy
    return ok and OUT["body"] == ["6.1e+17", "1.5e+19"] and abs(R / r - 2) < 1e-9 and abs(W / w - .5) < 1e-9


def f03(m=False):
    """2 pi^2 r^3 = 4N ln2 l5^3 and 4 pi r^2 = 4N ln2 l_P^2: the skins of balls in four and in three ways, by chance"""
    rng = np.random.default_rng(3); ok = True
    for k, area in ((4, 2 * PI ** 2), (3, 4 * PI)):                          # skin = k times the ball's room at r = 1
        p = rng.uniform(-1, 1, (1500000, k)); room = 2 ** k * ((p ** 2).sum(1) < 1).mean()
        ok &= abs(k * room / (area if not m else area * 1.02) - 1) < 4e-3
    return ok


def f04(m=False):
    """the pull at the edge, half the slope of f: (D-3)/2r, so 1/r in five and 1/2r in four"""
    s = lambda D, r=1.7, h=1e-6: ((1 - (r / (r + h)) ** (D - 3)) - 0) / h / 2 * r
    return abs(s(5) - 1) < 1e-5 and abs(s(4) - (.5 if not m else 1)) < 1e-5


def turn(D, s=1e-4, n=20001):
    """the sum of squares of the bend through the turn, for the shape drawn by mean values: inside an empty round hole of
    radius 1 the time T with dT = a b^(D-2) dtau makes b^(D-1) go as (D-1)|T|; the means of b (four) and of b^2 (five)
    over a bell of width s; then a^2 b^(D-3) = 1 - b^(D-3)"""
    p = (1 if D == 4 else 2) / (D - 1); q = 1 if D == 4 else .5; k = D - 3
    X = np.linspace(-9 * s, 9 * s, n); h = X[1] - X[0]; bell = np.exp(-X ** 2 / 2 / s ** 2) / s / math.sqrt(2 * PI)
    w = (bell, X / s ** 2 * bell, (X ** 2 / s ** 4 - 1 / s ** 2) * bell); rows = []
    for T in np.concatenate([np.linspace(0, 6, 61), [30.]]) * s:
        g = ((D - 1) * np.abs(T + X)) ** p; M = [(g * u).sum() * h for u in w]
        b = M[0] ** q; b1 = q * M[0] ** (q - 1) * M[1]
        b2 = q * M[0] ** (q - 1) * M[2] + q * (q - 1) * M[0] ** (q - 2) * M[1] ** 2
        v, v1, v2 = b ** -k - 1, -k * b ** (-k - 1) * b1, -k * b ** (-k - 1) * b2 + k * (k + 1) * b ** (-k - 2) * b1 ** 2
        a = math.sqrt(v); a1 = v1 / 2 / a; a2 = v2 / 2 / a - v1 ** 2 / 4 / a ** 3
        N = a * b ** (D - 2); N1 = a1 * b ** (D - 2) + (D - 2) * a * b ** (D - 3) * b1
        A1, B1, A2, B2 = N * a1, N * b1, N * (N1 * a1 + N * a2), N * (N1 * b1 + N * b2); e = D - 2
        K = 4 * ((A2 / a) ** 2 + e * (B2 / b) ** 2 + e * (A1 * B1 / a / b) ** 2 + e * (e - 1) / 2 * ((1 + B1 ** 2) / b ** 2) ** 2)
        rows.append((b, K))
    return rows


def f05(m=False):
    """the bend: 72 in five and 12 in four at the edge, falling outside; inside finite all through the turn in the mean
    shape, for a bell, and the empty hole's own again far from the turn"""
    ok = True
    for D, top in ((5, 72 if not m else 70), (4, 12)):
        rows = turn(D); b, K = rows[-1]; least = min(r[0] for r in rows)
        ok &= abs(K * b ** (2 * (D - 1)) / top - 1) < .01 and all(math.isfinite(r[1]) for r in rows)
        ok &= least > 0 and max(r[1] for r in rows) * least ** (2 * (D - 1)) < 1.5 * top
    return ok


def f06(m=False):
    """a body let go at the edge is at the middle after 1 beat in five directions, pi/2 in four"""
    u = (np.arange(400000) + .5) / 400000; r = 1 - u ** 2
    t = lambda k: (2 * u / np.sqrt(r ** -k - 1.)).mean()
    return abs(t(2) - 1) < 1e-4 and abs(t(1) - (PI / 2 if not m else 1)) < 1e-4


def f07(m=False):
    """the bounce's bell: the weight inside over the hole's: under 1.4 (x/x_b)^2 above it, below it only past 0.36"""
    z = np.linspace(-12, 12, 120001); g = np.exp(-z * z / 2); g /= g.sum(); Y = lambda T: (g * np.sqrt(abs(T + z))).sum()
    y0 = Y(0.); ok, top, cross = True, 0., 1.
    for T in np.concatenate([np.arange(.05, 1.9, .05), np.arange(1.9, 2.1, .01), np.arange(2.1, 20, .05)]):
        y, d = Y(T), (Y(T + 1e-3) - Y(T - 1e-3)) / 2e-3; x = (y0 / y) ** 2; over = 4 * (y * d) ** 2 - 1
        ok &= over > 0 if x <= .36 else True
        top = max(top, over / x ** 2); cross = min(cross, x) if over < 0 else cross
    OUT["tail"] = "%.2f" % top, "%.3f" % cross
    return ok and 1.3 < top < (1.4 if not m else 1.3) and .36 < cross < .37


FITS = ((.353, 63.6, -.42, -1.75), (.3114, 67.51, -.838, -.62), (.3275, 65.91, -.667, -1.09), (.3191, 66.74, -.752, -.86))


def f08(m=False):
    """DESI DR2's four fits: weight plus push of all over weight, its least; the vacuum that trades with cold dark matter"""
    z = np.concatenate([np.linspace(0, 4, 4001), np.logspace(math.log10(4), 5, 1500)]); a = 1 / (1 + z); least, ok = [], True
    for Om, H0, w0, wa in FITS:
        h2 = (H0 / 100) ** 2; Or = 4.18e-5 / h2; mat, rad, b = Om / a ** 3, Or / a ** 4, .0224 / h2 / a ** 3
        de = (1 - Om - Or) * a ** (-3 * (1 + w0 + wa)) * np.exp(-3 * wa * (1 - a)); push = (w0 + wa * (1 - a)) * de
        if m: push = -1.3 * de
        least.append(((mat + 4 / 3 * rad + de + push) / (mat + rad + de)).min())
        vac, cold = -push, mat - b + de + push
        ok &= bool(np.allclose(vac + cold, mat - b + de, rtol=1e-12) and (cold > 0).all() and (push < -de).any())
    OUT["whole"] = "%.2f" % min(least)
    return ok and min(least) >= .42 and OUT["whole"] == "0.42"


def f09(m=False):
    """a plain field tied to the bend: along a whole ray the sum is never under nought, at a point it can be; 5e10 GeV"""
    s = np.linspace(-14, 14, 140001); ok = True
    for tie in (1 / 6, 40., -3.):
        u = 1e-3 * (1 + .3 * np.exp(-s ** 2) + .1 * np.exp(-(s - 2) ** 2 / .3)); d = np.gradient(u, s)
        R = (d ** 2 - tie * np.gradient(np.gradient(u ** 2, s), s)) / (1 - tie * u ** 2)
        whole = R.sum() if not m else R[s > .5].sum() - 1
        ok &= R.min() < 0 and whole > 0
    return ok and "%.0e" % (2.435e18 / math.sqrt(2.6e15)) == "5e+10"


def f10(m=False):
    """the five-way hole, f = 1 - r^2/R^2: the flat middle plane's own bend: nought along the radius, -2 r^2/R^4 across;
    the room itself: nought along any ray"""
    ok = True
    for R in (1.1, 2., 9.):
        f, f1, f2 = 1 - R ** -2, 2 * R ** -3, -6 * R ** -4
        tt, side = (R * f1 + f - 1) / R ** 2, f2 / 2 + f1 / R                 # Einstein's sum, one up one down
        rr = tt if not m else 0
        ok &= abs(rr - tt) < 1e-15 and abs(side - tt + 2 * R ** -4) < 1e-15
        ok &= abs(-f2 / 2 - 1.5 * f1 / R) < 1e-15 and abs(-f1 / R + 2 * (1 - f) / R ** 2) < 1e-15   # Ricci, 4 + 1
    return ok


def f11(m=False):
    """Z1q by chance: whole numbers for what a like-sided plane carries; Gauss's sum against the row's, exact"""
    from fractions import Fraction as Q; import random
    rnd = random.Random(7); ok = True; eta = [-1, 1, 1, 1]
    for _ in range(40):
        t = [[0] * 4 for _ in range(4)]
        for i in range(4):
            for j in range(i, 4): t[i][j] = t[j][i] = Q(rnd.randint(-5, 5))
        lam, s, v = Q(rnd.randint(1, 9)), Q(rnd.randint(1, 4)), [5, 3, 4, 0]
        two = lambda A: sum(A[i][j] * v[i] * v[j] for i in range(4) for j in range(4))
        mul = lambda A, B: [[sum(A[i][k] * eta[k] * B[k][j] for k in range(4)) for j in range(4)] for i in range(4)]
        tr = sum(eta[i] * t[i][i] for i in range(4)); g = [[eta[i] * (i == j) for j in range(4)] for i in range(4)]
        S = [[t[i][j] - lam * g[i][j] for j in range(4)] for i in range(4)]; trS = tr - 4 * lam
        K = [[-s / 2 * (S[i][j] - g[i][j] * trS / 3) for j in range(4)] for i in range(4)]
        trK = sum(eta[i] * K[i][i] for i in range(4)); bend_and_tide = trK * two(K) - two(mul(K, K))
        pi = -two(mul(t, t)) / 4 + tr * two(t) / (12 if not m else 6)
        ok &= s * s * lam / 6 * two(t) + s * s * pi == bend_and_tide
    return ok


def f12(m=False):
    """a bundle that goes in closing and comes out opening: -(D-2) r''/r adds up to less than nought, 30 by chance, and
    that is its spread in less its spread out less the sum of squares"""
    rng = np.random.default_rng(12); z = np.linspace(-30, 30, 200001); ok = True
    for _ in range(30):
        D = rng.integers(4, 9); b = rng.uniform(.3, 2); r = np.sqrt(b + z ** 2) + .2 * b * rng.uniform(-1, 1) * np.exp(-z ** 2)
        if m: r = z + 40
        d = np.gradient(r, z); th = (D - 2) * d / r; met = -(D - 2) * np.gradient(d, z) / r; h = z[1] - z[0]
        whole = met.sum() * h
        ok &= whole < 0 and th[0] < 0 < th[-1] and abs(whole - (th[0] - th[-1] - (th ** 2).sum() * h / (D - 2))) < 2e-3
    return ok


SUMS = [f01, f02, f03, f04, f05, f06, f07, f08, f09, f10, f11, f12]
# every number of a plain sentence, and the sum that gives it again
NUMS = {"G1": {"2": "f02", "3": "f02"}, "G2": {"4": "f01", "2": "f01", "459,404,000": "f01", "5,000": "f01", "3": "f02"},
        "H1": {"4": "f03", "2": "f03"}, "H3": {"1": "name", "3": "name"}, "H2txs": {"3": "f02", "2": "f02", "4": "f02"},
        "H2tx": {"2": "f02"}, "O1a": {"1": "name"}, "O1c": {"2": "f06"}, "O2": {"2": "f04"}, "Z3a": {"5e10": "f09"},
        "Z3q": {"1.4": "f07", "0.36": "f07"}, "Z3c": {"1": "f08"}, "Z3d": {"0.42": "f08"}}


# ------------------------------------------------------------------------------------------------ the table
def read(path):
    return list(csv.DictReader(open(path, encoding="utf8"), delimiter="\t", quoting=csv.QUOTE_NONE))


def table():
    return read(os.path.join(HERE, "ROWS-F-A.tsv"))


def t01(rows):
    """every row present once and in order, nine columns, none empty"""
    return [r["row"] for r in rows] == ORDER and all(list(r) == COLS and all(r[c] and r[c].strip() for c in COLS) for r in rows)


BAD = (r"position 2\b", r"\bdial\b", r"\bdevice", r"Cauchy", r"\b21\b|\b57\b", r"WORLD|LAW\b|ROOM", r"\bitem\b|\(\d{3,4}\)",
       r"bulk (is |lies |stands )?(at rest|still|static)", r"\bholds\b", r"\b[Ii]f we\b|\bwe choose\b", r"charge\b|charges\b", r"[«»¦]")


def t02(rows):
    """the plain sentence: two at most, 70 words at most, over 45 only with the reason in the note; words of the brief"""
    ok = True
    for r in rows:
        p = r["plain"]; n = len(re.findall(r"\S+", p)); ends = len(re.findall(r"[.!?](?=\s|$)", p))
        ok &= ends <= 2 and p.endswith(".") and n <= 70 and (n <= 45 or "45 words" in r["note"])
        ok &= not any(re.search(b, p) for b in BAD)
    return ok


def names():
    return {r["name"] for r in read(os.path.join(F, "PREMISES-F.tsv"))} | set(NEW)


def t03(rows):
    """each premise is on the list; the formal line has just these as hypotheses; how a row stands goes with them"""
    ok, known = True, names()
    for r in rows:
        p = [] if r["premises"] == "–" else r["premises"].split()
        ok &= set(p) <= known and len(set(p)) == len(p) and set(re.findall(r"\[([A-Z]+)\]", r["formal"])) == set(p)
        ok &= r["stands"] == ("on named premises" if p else "a name" if r["row"] == "H3" else "stands")
        ok &= set(re.findall(r"\b(?:%s)\b" % "|".join(known | {"NOTIE", "PLAIN", "LINES", "WHOLE", "POLES"}), r["second road (or –)"])) <= known
        ok &= "BEND" not in p
    return ok


SIGN = set("s N M r A w β E q b g L I T κ Λ ψ G l ℓ x u n 𝒰 D H W".split()) | set("c ħ π d ℕ ℝ J O i μ ν α".split())


def t04(rows):
    """every single letter of a formal line stands in SIGN-F or is bound in the line: after a quantifier, let, with or a
    colon-equals, or in a set"""
    ok = True
    for r in rows:
        t = re.sub(r"\[[A-Z]+\]|GeV|DESI|DR2|\b\d[\d,.]*e\d+", " ", r["formal"]); t = re.sub(r"\b[aA] (?=[a-z])", " ", t)
        t = re.sub(r"\d J·|Z3bs|_[hPD]\b", " ", t).replace("dω", " ω")
        used = set(re.findall(r"(?<![A-Za-zα-ωΑ-Ωħ𝒰])[A-Za-zα-ωΑ-Ω](?![A-Za-zα-ωΑ-Ω])", t))
        bound = set()
        for seg in re.findall(r"(?:∀|∃!?|let|with)([^:→∧]*)", t): bound |= set(re.findall(r"(?<![A-Za-z])[A-Za-zα-ωΑ-Ω](?![A-Za-z])", seg))
        bound |= set(re.findall(r"([A-Za-zα-ωΑ-Ω])[^\s]* :=", t)) | {m for s in re.findall(r"\{([^}]*)\}", t) for m in re.findall(r"(?<![A-Za-z])[a-zA-Zω](?![A-Za-z])", s)}
        bound |= set(re.findall(r"([A-Za-z])\(t\) :=", t)) | set(re.findall(r"as ([a-z]) → ∞", t))
        left = used - bound - SIGN
        if left: OUT.setdefault("loose", []).append((r["row"], sorted(left)))
        ok &= not left and "\n" not in t and t.count("(") == t.count(")") and t.count("{") == t.count("}")
    return ok


def t05(rows):
    """every program, check, Lean name, page and print named in the ground is there"""
    lean = open(os.path.join(HERE, "RowsF_A.lean"), encoding="utf8").read(); mine = open(__file__, encoding="utf8").read(); ok = True
    have = set(re.findall(r"^theorem (\w+)", lean, re.M)); told = set()
    for r in rows:
        for part in r["ground"].split(";"):
            part = part.strip()
            for name in re.findall(r"\w+", part[5:]) if part.startswith("Lean:") else ():
                ok &= name in have; told.add(name)
            m = re.match(r"((?:lemmas/|copy/)?\w+\.py)(.*)", part)
            if m:
                src = mine if m[1] == "rows_f_A.py" else None
                if src is None:
                    path = os.path.join(D68, m[1]); ok &= os.path.exists(path); src = open(path, encoding="utf8").read() if os.path.exists(path) else ""
                for c in re.split(r",\s*", m[2].strip()):
                    ok &= not c or re.search(r"(?<!\w)%s(?!\w)" % re.escape(c), src) is not None
            for a in re.findall(r"\b(?:\d{4}\.\d{4,5}|gr-qc/\d{7}|hep-th/\d{7}|astro-ph/\d{7})\b", part): ok &= a in RECORD()
            ok &= bool(m or part.startswith(("Lean:", "`")) or "READ" in part)
        for page in re.findall(r"`([A-Z0-9-]+\.md)`", " ".join(r.values())):
            ok &= os.path.exists(os.path.join(D68, page)) or os.path.exists(os.path.join(D68, "lemmas", page))
    return ok and told == have


_REC = []


def RECORD():
    """the text of this docket's own pages and programs that name the print we lean on"""
    if not _REC:
        for n in ("ROWS-971-A.md ROWS-971-C.md CHECK-971-AC.md FIND-968-N.md lemmas/face_grav.py lemmas/o3_hold.py lemmas/bounce_qm.py "
                  "lemmas/z3d.py lemmas/g0_small.py").split():
            _REC.append(open(os.path.join(D68, n), encoding="utf8").read())
    return "\n".join(_REC)


def t06(rows):
    """each number of a plain sentence is one that a sum above gives again"""
    return all(set(x.rstrip(".,") for x in re.findall(r"\d[\d,.]*(?:e\d+)?", r["plain"])) <= set(NUMS.get(r["row"], {})) for r in rows)


def t07(rows):
    """M's own old words for the name stand in full; a name claims nothing; each second road tells what the first one loses"""
    old = {r["row"]: r["in the register now"] for r in read(os.path.join(F, "ROWS-IN.tsv"))}; h = rows[ORDER.index("H3")]
    return old["H3"] in h[COLS[6]] and "no claim" in h["formal"] and all("Lost" in r[COLS[7]] or r[COLS[7]] == "–" for r in rows)


def t08(rows):
    """Lean: the file compiles, without sorry or axiom; each premise it uses has its own name"""
    src = open(os.path.join(HERE, "RowsF_A.lean"), encoding="utf8").read(); body = re.sub(r"/-.*?-/", "", src, flags=re.S)
    return not re.search(r"\b(sorry|axiom|native_decide)\b", body) and compiles(src) and all(
        re.search(r"\(%s" % p, body) for p in ("THERE", "ROOM", "LAW", "TURN", "WEIGHT"))


def t09(rows):
    """the note: 60 lines of 121 letters at most, its counts right, what M is told six lines at most"""
    t = open(os.path.join(HERE, "NOTE-F-A.md"), encoding="utf8").read(); l = t.rstrip("\n").split("\n")
    n = {k: sum(r["stands"] == k for r in rows) for k in ("stands", "on named premises", "a name")}
    told = t.split("## What M should be asked or told")[1].strip().split("\n")
    return (len(l) <= 60 and max(map(len, l)) <= 121 and "%d stand, %d on named premises, 0 theorized, %d a name" % tuple(n.values()) in t
            and len([x for x in told if re.match(r"\d\. ", x)]) <= 6 and all(re.match(r"\d\. |  ", x) for x in told))


def compiles(src):
    p = subprocess.run([LEAN, "--stdin"], input=src.encode(), capture_output=True)
    return p.returncode == 0 and b"sorry" not in p.stdout


TABLE = [t01, t02, t03, t04, t05, t06, t07, t08, t09]
FALSE = (("N * unit ≤ face := by", "N * unit < face := by"), ("far = ours.back := by", "far = ours := by"),
         ("d * (r * w) = a * N := by", "d * (r * w) = a * N * g := by"), ("(a.by_face = .white ∨ b.by_face = .black)", "(a.by_face = .black ∨ b.by_face = .white)"),
         ("met < 0 ∧ inner < 0 := by", "met < 0 ∧ outer < 0 := by"), ("r' = x * r ∧ x * w' = w := by", "r' = x * r ∧ w' = x * w := by"),
         ("+ T * t / 12) = R4 + tide", "+ T * t / 6) = R4 + tide"))


def swap(rows, row, col, a, b):
    out = [dict(r) for r in rows]; i = ORDER.index(row); assert a in out[i][col], (row, a); out[i][col] = out[i][col].replace(a, b, 1); return out


def broken_tables(rows):
    yield t01, rows[:3] + [rows[4], rows[3]] + rows[5:]
    yield t01, rows + rows[-1:]
    yield t02, swap(rows, "H2txs", "plain", "position n", "position 2")
    yield t02, swap(rows, "H1", "plain", "has room for", "holds")
    yield t02, swap(rows, "O3s", "plain", "Magnetic lines", "Magnetic charges")
    yield t02, swap(rows, "G1", "plain", "alone.", "alone. So it is.")
    yield t03, swap(rows, "G1", "formal", "[THERE] → ", "")
    yield t03, swap(rows, "O1bs", "stands", "on named premises", "stands")
    yield t03, swap(rows, "O3s", "premises", "LOADED", "LINES")
    yield t04, swap(rows, "O2", "formal", "> 0", "> Q")
    yield t05, swap(rows, "O1a", "ground", "a05", "a95")
    yield t05, swap(rows, "Z1q", "ground", "Z1q_sum", "Z1q_all")
    yield t05, swap(rows, "O3", "ground", "2104.11857", "2104.11858")
    yield t06, swap(rows, "Z3d", "plain", "0.42", "0.56")
    yield t07, swap(rows, "H3", COLS[6], "one value; a bit", "one value, a bit")
    yield t09, swap(rows, "O2", "stands", "stands", "a name")


def selftest():
    rows = table(); bad = 0
    for f in SUMS: k = f(); bad += not k; print(f.__name__, "ok " if k else "BAD", f.__doc__.split("\n")[0])
    for f in TABLE: k = f(rows); bad += not k; print(f.__name__, "ok " if k else "BAD", f.__doc__.split("\n")[0])
    print(OUT); print("%d of %d" % (len(SUMS) + len(TABLE) - bad, len(SUMS) + len(TABLE))); return bad


def mutants():
    miss = 0; rows = table(); n = 0
    for f in SUMS: k = not f(True); miss += not k; n += 1; print(f.__name__, "caught" if k else "MISSED")
    for f, broken in broken_tables(rows): k = not f(broken); miss += not k; n += 1; print(f.__name__, "caught" if k else "MISSED")
    src = open(os.path.join(HERE, "RowsF_A.lean"), encoding="utf8").read()
    for a, b in FALSE:
        assert src.count(a) == 1, a
        k = not compiles(src.replace(a, b)); miss += not k; n += 1; print("lean", "refused" if k else "MISSED", b[:60])
    print("%d broken copies, %d missed" % (n, miss)); return miss


if __name__ == "__main__":
    sys.exit(1 if (mutants() if "--mutants" in sys.argv else selftest()) else 0)
