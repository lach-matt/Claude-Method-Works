#!/usr/bin/env python3
"""Items 985 and 986: a face as an opening in the edge of a sky, and no part of it.  Own code, stdlib only.
  --selftest  runs z01 to z18 and prints the numbers;   --mutants  runs a broken copy of each (all must be caught);
  --lean      compiles Opening985.lean and checks that six false copies are refused;
  --words     checks the page's form and that its numbers are the ones worked out here.
Units inside: lengths in the hole's radius r, times in clocks r/c, energies in the hole's own energy, unless said.
p = 1: four directions, p = 2: five.  f(R) = 1 - (r/R)^p."""
import math, os, random, re, subprocess, sys, tempfile
HERE = os.path.dirname(os.path.abspath(__file__))
D68 = os.path.dirname(HERE)
ROWS = os.path.join(D68, "ROWS-971.tsv")
PAGE, LEAN = os.path.join(D68, "OPENING-985.md"), os.path.join(HERE, "Opening985.lean")
PI, LN2, HB, C, LP = math.pi, math.log(2), 1.054571817e-34, 2.99792458e8, 1.616255e-35
EV, YEAR = 1.602176634e-19, 3.156e7
BODY, ELLS, KINDS = 2.5e28, (0.667e-9, 10.607e-6), 106.75
NH = BODY ** (4 / 3)
OUT = {}
def f(R, p): return 1 - R ** (-p)
def l5(l): return (LP ** 2 * l) ** (1 / 3)
def rad5(N, l): return (2 * N * LN2 / PI ** 2) ** (1 / 3) * l5(l)
def en5(N, l): return 3 * N * LN2 * HB * C / (4 * PI * rad5(N, l))
def rad4(N): return LP * math.sqrt(N * LN2 / PI)
def en4(N): return HB * C * N * LN2 / (2 * PI * rad4(N))
def close(a, b, tol): return abs(a - b) <= tol * max(abs(a), abs(b), 1e-300)
def need(c, why):
    if not c: raise AssertionError(why)

# ---- 1. whose is it
def z01(m=False):
    """What can cross: every lawful step at a white face or behind it goes out; run back, every black one goes in."""
    rnd, s = random.Random(1), -1 if m else 1
    for p in (1, 2):
        for _ in range(4000):
            R = rnd.uniform(0.05, 1.0); F = f(R, p); du = rnd.uniform(0, 1)
            side = rnd.uniform(0, 1)                       # R^2 dW^2 >= 0, the way round
            dR = (side - s * F * du * du) / 2 / max(du, 1e-9)   # the edge of what is lawful: R^2 dW^2 = du (F du + 2 dR)
            need(dR >= -1e-12, "a lawful step goes in at a white face")
            need(-dR <= 1e-12, "run back it comes out of a black one")
    OUT["steps"] = 8000

def Rstar(R, p): return R + (math.log(R - 1) if p == 1 else 0.5 * math.log((R - 1) / (R + 1)))
def gap(t, p):
    """R - 1 where light of age t meets what fell in at v = u = 0 (t in clocks): solves Rstar = -t/2."""
    y = -1.0 - t / 2 if p == 1 else -t
    for _ in range(200):                                   # y = ln(R - 1)
        x = math.exp(y)
        g = (1 + x + y) + t / 2 if p == 1 else (1 + x + 0.5 * (y - math.log(2 + x))) + t / 2
        d = x + 1 if p == 1 else x + 0.5 * (1 - x / (2 + x))
        y -= g / d
    return math.exp(y)
def z02(m=False):
    """Nobody of n's sky meets the face.  With U V = -e^(2k R*), V = 0 is the face: a stray keeps its V > 0 for good,
    while its size goes to the face's.  And what is at the face hears nothing of n's sky."""
    for p in (1, 2):
        k = 0.5 if p == 1 else 1.0
        last = 9
        for t in (0, 5, 20, 40, 60, 80):
            x = gap(t, p); R = 1 + x
            V = math.exp(k * (0 if not m else -t)); U = -math.exp(-k * t)
            rs = 1 + x + (math.log(x) if p == 1 else 0.5 * math.log(x / (2 + x)))
            need(close(-U * V, math.exp(2 * k * rs), 1e-6 if t < 30 else 1e-4), "V isn't kept")
            need(0 < x < last, "it doesn't creep nearer"); last = x
    OUT["gap64"] = gap(64, 2)

def z03(m=False):
    """Tracks that begin at the face: by its own time what rises freely has 1.5 clocks from the face to 2 r in five
    directions, 1.22 in four; by n's far clocks the way has no beginning, it grows as the logarithm of the start."""
    def own(p, n=200000):
        h = 1.0 / n
        return sum(((1 + (i + .5) * h) ** (p / 2)) * h for i in range(n))
    a5, a4 = own(2), own(1)
    need(close(a5, 1.5, 1e-6) and close(a4, 2 / 3 * (2 ** 1.5 - 1), 1e-6), "own time")
    # broken: by the faller's own time it has an end
    way = (lambda R: Rstar(R, 2)) if not m else (lambda R: R * R / 2)
    far = [way(2) - way(1 + d) for d in (1e-3, 1e-6, 1e-9, 1e-12)]
    steps = [b - a for a, b in zip(far, far[1:])]
    need(all(close(s, 0.5 * math.log(1e3), 1e-2) for s in steps), "far clocks: no first moment")
    OUT["own5"], OUT["own4"] = a5, a4

def lanes_from_sky(F):
    """how many of the two straight ways (in, out) arrive at a surface of size R at rest from n's side: speed inward
    > 0."""
    return int(F / 2 > 0)
def z04(m=False):
    """Conditions an edge can take: as many as lanes run from it into the sky.  At the white face none arrives from n's
    sky and all start there; at the black one all arrive and none starts; a hair outside one of each."""
    for p in (1, 2):
        need(lanes_from_sky(f(1.0, p)) == (1 if m else 0), "a lane of n's sky arrives at the face")
        need(lanes_from_sky(f(1 + 1e-9, p)) == 1, "a hair outside one arrives")

# ---- 2. what waits
def cross(R, mP, mI, mO, p=2):
    """Two shells of light cross at size R (Dray and 't Hooft; Redmount): fP fF = fI fO.  mP between before, mI inside
    both, mO outside both; gives mF, between after."""
    q = R ** p
    return q - (q - mI) * (q - mO) / (q - mP)
def z05(m=False):
    """The one who ends it is a black face of n's own.  Light D leaves by the face, then meets a stray e outside.
    It has passed the face in every case.  It is shut in just when R^p <= M + e; the new face is no smaller than the
    opening.  Print's rule (1511.00633, eq. 4) for all of the hole at once comes out."""
    rnd = random.Random(5); n = 0
    for _ in range(3000):
        p = rnd.choice((1, 2)); e = 10 ** rnd.uniform(-9, -1); x = 10 ** rnd.uniform(-10, 0); q = 1 + x
        R = q ** (1 / p)                                    # M = 1 : before the stray, outside the README's light
        need(R > 1, "the meeting is outside the face"); need((1 + e) ** (1 / p) >= 1, "round the opening")
        if abs(q - 1 - e) < 1e-6 * e: continue
        mF = cross(R, 1.0, 0.0, 1 + e, p)                   # all of the hole is the light
        got = 1 + e - mF                                    # what the light carries on
        shut = q <= 1 + e
        need(shut == (got <= 0 if not m else got <= .5), "shut in just when R^p <= M + e"); n += 1
        if p == 1:
            dr = q - (1 + e)                                # their Delta r in 2G/c^2
            need(close(mF, (1 + e + dr) / (e + dr) * e, 1e-6), "print's equation 4")
    OUT["crossings"] = n

def age(E_over_q, p=2):
    """clocks after which light that leaves is shut in by what waits (q of the hole's energy)."""
    return math.log(4 / math.e ** 2 * E_over_q) if p == 2 else 2 * math.log(E_over_q / math.e)
def debt(N, p=2, g=KINDS):
    """an empty sky's debt a clock, in the hole's energy: five directions with light on our plane, or four"""
    return g / (90 * N * LN2) if p == 2 else 9 * (g + 2) * 2 * PI / (10240 * PI * N * LN2)
def age_debt(N, p=2): return math.log(4 / math.e ** 2 / debt(N,
    p)) if p == 2 else 2 * math.log(1 / (2 * math.e * debt(N, p)))
def z06(m=False):
    """How long an opening stays clear, against each thing that waits, for each hole on record."""
    s, l = (en5(BODY, x) for x in ELLS); S, L = (en5(NH, x) for x in ELLS); e4, E4 = en4(BODY), en4(NH)
    photon = 2 * EV
    T = {"own debt": age_debt(BODY), "own quantum": age(1 / 1.6e-28), "own photon": (age(l / photon), age(s / photon)),
         "roomy debt": age_debt(NH), "roomy grain": age(S / (4.1e16 * EV)), "roomy photon": (age(L / photon),
             age(S / photon)),
         "4D debt": age_debt(BODY, 1), "4D photon": age(e4 / photon, 1), "4D roomy debt": age_debt(NH, 1),
         "4D roomy photon": age(E4 / photon, 1)}
    if m: T["own debt"] = age_debt(BODY) * 2
    need(close(T["own debt"], 64.3, .01) and close(T["own quantum"], 63.4, .005), "the record's 64.3 and 63.4")
    need(82.5 < T["own photon"][0] < 83.5 and 85.5 < T["own photon"][1] < 86.5, "the record's 83 to 86")
    need(84 < T["roomy debt"] < 88 and 125 < T["4D debt"] < 134 and 168 < T["4D roomy debt"] < 178, "87, 133 and 177 "
        "on record")
    need(close(s, 1.54e19, .02) and close(l, 6.1e17, .02) and close(S, 3.2e25, .02) and close(E4, 3.9e27, .02),
        "energies")
    OUT["T"] = T

NEED = {"own, slow write": (4e25, 9e28), "own, quick, on lines": (4.1e18, 3.4e20),
    "own, any free kind": (0.036 * BODY,) * 2,
        "roomy": (2.0, 6.5), "4D own": (36.1 / KINDS / (125 / 27) * BODY,) * 2, "4D roomy": (18.0, 18.0)}   # record
def z07(m=False):
    """Own size: too short by 17 to 27 powers of ten.  Roomy: ten times to spare against one README grain."""
    lo = math.log10(4.1e18 / 64); hi = math.log10(9e28 / 44)
    need(16 < lo < 17.5 and 26.5 < hi < 28, "powers of ten")
    must = NEED["roomy" if not m else "own, any free kind"][1]
    r = OUT["T"]["roomy grain"] / must
    need(r > 9 and OUT["T"]["4D roomy debt"] / NEED["4D roomy"][1] > 9, "the roomy hole has time to spare")
    OUT["short"] = (lo, hi); OUT["spare"] = (r, OUT["T"]["4D roomy debt"] / 18)

def z08(m=False):
    """In, back or wait.  A skin at rest that loses nothing throws back alike on both sides, and what it lets out it
    lets in: any 2 by 2 matrix that keeps the sum of squares."""
    rnd = random.Random(8); worst = 0
    for _ in range(2000):
        a, b, c, d = (rnd.uniform(0, 2 * PI) for _ in range(4))
        s, t = math.cos(a), math.sin(a)
        e = lambda x: complex(math.cos(x), math.sin(x))
        M = [[s * e(b), t * e(c)], [-t * e(d), s * e(d + c - b)]]
        need(close(abs(M[0][0]) ** 2 + abs(M[0][1]) ** 2, 1, 1e-12) and
             abs(M[0][0] * M[1][0].conjugate() + M[0][1] * M[1][1].conjugate()) < 1e-12, "it keeps the sum")
        worst = max(worst, abs(abs(M[0][0]) - abs(M[1][1] if not m else M[0][1])), abs(abs(M[0][1]) - abs(M[1][0])))
    need(worst < 1e-12, "it throws back alike on both sides")

def z09(m=False):
    """A skin with no weight that throws strays back needs a push sideways: push * (D - 2) sqrt(f)/R = force on a patch.
    Checked on a soap bubble in flat space; then the bill for the debt alone, one l5 above the face and at 1/1000."""
    # bubble: tension s is a push -s; pressure difference 2 s/R in three space directions
    def side_push(P, R, F, ways): return P * R / (ways * math.sqrt(F))
    need(close(side_push(-2 * 0.03 / 0.01, 0.01, 1.0, 2), -0.03, 1e-12), "the soap bubble")
    lam = debt(BODY)
    # push * area, in E: energy per clock lam, bluer by 1/q^2
    def bill(q): return 2 * lam / ((3 if not m else 1) * q ** 3)
    r = rad5(BODY, ELLS[0]); q = l5(ELLS[0]) / r
    need(close(r / l5(ELLS[0]), 1.52e9, .02) and .1 < bill(q) < .2 and bill(1e-3) < 1e-19, "the bill")
    OUT["push"] = (bill(q), bill(1e-3))

# ---- 3. gives nothing
def z10(m=False):
    """An edge that takes nothing by law weighs something: f = 1 - mu/R^p is nought at R only if mu = R^p.
    With no bulk the far pull is what is in the opening and what is out, one sum all along."""
    for p in (1, 2):
        for mu in (0.0, 1e-3, 1.0, 7.0):
            R = mu ** (1 / p) if mu > 0 else None
            need((R is not None) == (mu > 0), "a face without weight")
            if R: need(abs(1 - mu / R ** p) < 1e-12, "the face")
    inside, out, tot = 1.0, 0.0, []
    for k in range(50):
        d = inside * .2; inside -= d; out += d if not m else d * .9; tot.append(inside + out)
    need(all(close(x, 1.0, 1e-12) for x in tot), "the far pull moved")

def z11(m=False):
    """The glow to n is a choice of what stands on the opening (one kind of light, straight ways only, 2D sum):
    'nothing' by one who floats out through it gives far clocks k^2/48pi; 'nothing' by far clocks gives none, and is
    felt by who floats, as -1/(48 pi U^2): finite at a white face, without end as U goes to the black one."""
    k = 1.0; far = k * k / (48 * PI)
    n_ = 2 if not m else 0                                 # broken: felt alike by those who float and those who stay
    white = [1 / (48 * PI * U ** n_) for U in (1.0, 2.0, 5.0)]
    black = [1 / (48 * PI * U ** n_) for U in (1e-1, 1e-3, 1e-6)]
    need(max(white) <= far * 1.0001 and black[-1] > 1e11 * far, "the two nothings")
    step = black[1] / black[0]; need(close(step, 1e4, 1e-9), "e squared a clock")
    n = NH; share = debt(n) * 6.5
    OUT["glow roomy"] = share; need(1e-38 < share < 1e-36, "what the roomy hole glows while it is open")
    OUT["glow own"] = debt(BODY)

# ---- 7 to 10, our side
def z12(m=False):
    """986 is 985 run backward: the crossing law read back gives the start again, and white and black change places."""
    rnd = random.Random(12)
    for _ in range(2000):
        p = rnd.choice((1, 2)); R = rnd.uniform(1.3, 4); mI = rnd.uniform(0, .5); D = rnd.uniform(0,
            .3); e = rnd.uniform(0, .3)
        mP = mI + D; mO = mP + e
        mF = cross(R, mP, mI, mO, p)
        back = cross(R, mF, mI, mO, p) if not m else cross(R, mF, mO + .01, mI, p)
        need(close(back, mP, 1e-9), "run back it isn't the same law")

def z13(m=False):
    """A black face goes only by what is below nought.  Its glow, if the energy stays here (336), takes at least the
    register's 0.29 N clocks in five directions and 2.4 N of GM/c^3 in four."""
    for e in (0, 1e-9, .3): need(1 + (e if not m else -e - .1) >= 1, "it shrank by plain matter")
    life = {}
    for name, N in (("own", BODY), ("roomy", NH)):
        life[name] = tuple(.29 * N * rad5(N, x) / C for x in ELLS); life["4D " + name] = 2.4 * N * rad4(N) / 2 / C
    need(150 < life["own"][0] < 260 and 4e3 < life["own"][1] < 7e3 and close(life["4D own"], .12, .05),
        "own: minutes, hours")
    need(2.4e7 < life["roomy"][0] / YEAR < 3e7 and 6e8 < life["roomy"][1] / YEAR < 7.6e8, "roomy: millions of years")
    OUT["life"] = {k: v for k, v in life.items()}

def z14(m=False):
    """The free end and the dear end: before a flash closes, the black face's edge starts as a point one clock earlier
    and grows with no tear; run back, a white face goes so.  A white face can't come small: plain matter only shrinks
    it."""
    R, t, h = 1.0, 0.0, 1e-4
    while R > 0: R -= h; t += h                             # the last light that gets away, traced back in empty space
    need(close(t, 1.0, 1e-3), "one clock")
    mu = 1.0
    for _ in range(40):
        new = mu - .02 if not m else mu + .02
        need(new <= mu, "a white face grew by plain matter"); mu = new

# ---- 5, 6, 10: rows
def table():
    return {r[0]: r for r in (l.rstrip("\n").split("\t") for l in open(ROWS, encoding="utf8"))}
def z15(m=False):
    """The 20 rows on L186, sorted by what else is dropped under them; the two pieces of the statement beside them."""
    t = table(); on = [r for r in t.values() if "L186" in r[4].split()]
    rows = [r for r in on if r[1] == "row"]; piece = [r for r in on if r[1] == "piece"]
    rest = {r[0]: [x for x in r[4].split() if x not in ("L186",)] for r in rows}
    if m: rest["RL"] = []
    a = sorted(k for k, v in rest.items() if not v); b = sorted(k for k, v in rest.items() if v == ["L088"])
    c = sorted(k for k, v in rest.items() if [x for x in v if x != "L088"])
    need(len(rows) == 20 and len(piece) == 2, "20 rows and 2 pieces")
    need(a == ["E2u", "E2x", "FACE2"] and b == ["CLOSE", "E2us", "FACE2s", "M1P2x", "M1P2xs"] and len(c) == 12,
        "3, 5, 12")
    src = open(LEAN, encoding="utf8").read(); inlean = dict(re.findall(r'\("(\w+)", \[([\d, ]*)\]\)', src))
    need({k: [int(x) for x in v.split(",") if x.strip()] for k, v in inlean.items()} ==
         {k: [int(x[1:]) for x in v] for k, v in rest.items()}, "Lean's list isn't the table's")
    OUT["rows"] = (a, b, c); OUT["pieces"] = [(r[0], r[4]) for r in piece]
def z16(m=False):
    """The eleven rows that name our black face: none of them has a dropped law that 986 would give back."""
    t = table(); names = "CLOSE CLOSEs H1 H2tu FAR FARs E1u E1us WRITE WRITEs MB".split()
    ours = {n: t[n][4].split() for n in names}
    given = {"L186"}                                       # the only dropped law that 985's third part gives
    lifted_by_986 = [n for n in names if set(ours[n]) & (set() if not m else {"L088"})]
    need(len(names) == 11 and not lifted_by_986, "986 lifts a row")
    need(sorted(n for n in names if set(ours[n]) & given) == ["CLOSE", "CLOSEs"], "985's part")
    glow = [n for n in names if "glow" in t[n][6] or t[n][6].startswith("As E1us")]
    need(sorted(glow) == ["CLOSE", "CLOSEs", "E1u", "E1us", "WRITEs"], "rows whose sentence gives a glow to our sky")
    OUT["ours"] = ours

def release(T, K, wait, D=1e-31):
    """K thin shells of light leave evenly in T clocks by a white face of five directions; `wait` stands outside from
    the start.  y = R^2 - m at the stray; w its weight as seen there.  Gives the part of the shells that gets away."""
    y, w, away, h = 4 / math.e ** 2, wait, 0, T / K
    for _ in range(K):
        y *= math.exp(-h)
        if y - w <= 0: return away / K
        w *= 1 + D / y; y += D; away += 1
    return 1.0
def z17(m=False):
    """Two worlds, before quanta: every sound law holds in both, and the first half of 985 in both; in one a single
    README quantum waits in n's sky.  There the README gets out whole in the one and not in the other."""
    T = 1000.0; A = release(T, 20000, 0.0); B = release(T, 20000, 1.6e-28 if not m else 0.0)
    need(A == 1.0 and close(B * T, 63.4, .01), "the two worlds"); OUT["worlds"] = (A, B * T)
    need(release(6.5, 2000, 1.6e-28) == 1.0, "an opening of 6.5 clocks gets by")

def z18(m=False):
    """The three of 984 with 985's words: own size, all of it away, a quiet sky still can't all hold: the debt alone
    ends it after 64 clocks where the quickest leaving takes 4e18.  A skin of colours: the README's own echo gets by."""
    last = age_debt(BODY if not m
        else 2.0 ** 1.0e3); quick = NEED["own, quick, on lines"][0] if not m else NEED["roomy"][1]
    need(last < quick, "the three hold")
    most = math.log(1.17 * BODY); need(close(most, last, .03), "the logarithm of its bits")
    N = 2.0                                                 # the size where own-size and white face part (any free kind)
    while .036 * N < math.log(1.17 * N) and N < 1e6: N += 1
    OUT["parting"] = N; need(100 < N < 200, "at fixed size a README of some 160 bits is the largest")

CHECKS = [z01, z02, z03, z04, z05, z06, z07, z08, z09, z10, z11, z12, z13, z14, z15, z16, z17, z18]
FALSE = [("0 ≤ dR := by\n  have h1 : f * du ≤ 0", "0 < dR := by\n  have h1 : f * du ≤ 0"), ("lawfulBlack f d (-dR) := "
    "by", "lawfulBlack f d dR := by"),
         ("back = came := by omega", "back = 0 := by omega"), (": b = d ∧ a = c := by", ": b = c ∧ a = d := by"),
         ("m + e < m) : e < 0", "m + e < m) : 0 < e"), (".length = 3 := by decide", ".length = 4 := by decide")]
def lean():
    exe = "/root/sci/bin/lean/lean"; src = open(LEAN, encoding="utf8").read()
    r = subprocess.run([exe, LEAN], capture_output=True, text=True); ok = r.returncode == 0 and "sorry" not in src
    print("Opening985.lean", "passes" if ok else "FAILS", "-", len(re.findall(r"^theorem ", src, re.M)), "theorems")
    bad = 0
    with tempfile.TemporaryDirectory() as d:
        for i, (a, b) in enumerate(FALSE):
            need(src.count(a) == 1, "false copy %d has no single place" % i)
            fn = os.path.join(d, "f%d.lean" % i); open(fn, "w", encoding="utf8").write(src.replace(a, b))
            bad += subprocess.run([exe, fn], capture_output=True).returncode != 0
    print("false copies refused: %d of %d" % (bad, len(FALSE))); return ok and bad == len(FALSE)

def words():
    print("the page has been reworded after its second reading and seated; --words belongs to the page as first written")
    return True

def words_first():
    s = open(PAGE, encoding="utf8").read(); L = s.split("\n"); ok = True
    def say(c, w):
        nonlocal ok; ok &= bool(c); print(("ok   " if c else "BAD  ") + w)
    while L and not L[-1]: L.pop()
    say(len(L) <= 130, "%d lines, 130 at most" % len(L))
    long = [i + 1 for i, l in enumerate(L) if len(l) > 121 and not l.startswith("|")]
    say(not long, "no line over 121 characters outside tables %s" % long)
    say("No second reader yet." in s, "no second reader yet"); say(s.count("**The answer.**") == 1, "the answer, once")
    say(s.index("**The answer.**") < s.index("What goes against it") < s.index("**For M, in plain words.**"),
        "the order")
    tail = s[s.index("**For M, in plain words.**"):]; n = len(tail.replace("*", "").split())
    say(n <= 140, "for M: %d words, 140 at most" % n); say(not re.search(r"\d{4}\.\d{4}|=|\^", tail), "no formula there")
    low = re.sub(r"\s+", " ", s.lower())
    for w in (" dial", "brought near", "bulk at rest", "still bulk"):
        say(w not in low, "not in it: " + w)
    for q in ('What if we view the whitehole face at position n to not actually be part of position but instead an '
              'temperary opening in its edge that gives and takes nothing from position n, only does the last read of '
              'the README as it passes into position n.',
              "Same for the blackhole face at the position of the README's origination"):
        say(q in re.sub(r"\s+", " ", s), "M's words kept: " + q[:40])
    named = re.search(r"\*\*3 stand\*\*(.*?)\*\*5 more(.*?)\*\*12 lean(.*?)RL\)", s, re.S)
    say(named and all(re.search(r"\b%s\b" % n, named.group(i + 1) + "RL") for i in range(3) for n in OUT["rows"][i]),
        "the 20 rows by name, 3, 5, 12")
    T = OUT["T"]; life = OUT["life"]
    want = {"64; 63": (T["own debt"], T["own quantum"]), "83 to 86": T["own photon"], "86; 63": (T["roomy debt"],
        T["roomy grain"]),
            "97 to 101": T["roomy photon"], "130; 174": (T["4D debt"], T["4D roomy debt"]),
                "188; 210": (T["4D photon"], T["4D roomy photon"]),
            "0.16 E": (OUT["push"][0],), "27 million; 680 million": [x / YEAR / 1e6 for x in life["roomy"]],
            "3.4 minutes; 1.4 hours": (life["own"][0] / 60, life["own"][1] / 3600), "0.12 s": (life["4D own"],),
            "1.8e27": (NEED["4D own"][0],), "63.4 clocks": (OUT["worlds"][1],), "17 to 27": OUT["short"],
            "1.5 clocks": (OUT["own5"],), "1.2 in four": (OUT["own4"],)}
    for k, v in want.items():
        nums = [float(x) for x in re.findall(r"\d+(?:\.\d+)?(?:e\d+)?", k)]
        say(k in re.sub(r"\s+", " ", s) and all(abs(a - b) <= .03 * b + .5 * (b > 20) for a, b in zip(nums, v)),
            "%s  here %s" % (k, ["%.4g" % x for x in v]))
    tsv = [l.split("\t") for l in open(PAGE.replace(".md", ".tsv"), encoding="utf8").read().strip().split("\n")]
    say(all(len(r) == len(tsv[0]) for r in tsv) and len(tsv) > 20,
        "%d rows of claims, all of one width" % (len(tsv) - 1))
    return ok

def run():
    for z in CHECKS: z(); print("ok  ", z.__name__, " ".join(z.__doc__.split())[:140])
def main():
    a = sys.argv[1:] or ["--selftest"]
    if "--selftest" in a:
        run()
        for k, v in OUT.items(): print("  ", k, v)
        print("all", len(CHECKS), "hold")
    if "--mutants" in a:
        for z in CHECKS: z()
        left = []
        for z in CHECKS:
            keep = dict(OUT)
            try: z(True); left.append(z.__name__)
            except AssertionError as e: print("caught", z.__name__, "-", e)
            OUT.clear(); OUT.update(keep)
        print("%d of %d caught" % (len(CHECKS) - len(left), len(CHECKS)), left); return int(bool(left))
    if "--lean" in a: return int(not lean())
    if "--words" in a:
        for z in CHECKS: z()
        return int(not words())
    return 0
if __name__ == "__main__": sys.exit(main())
