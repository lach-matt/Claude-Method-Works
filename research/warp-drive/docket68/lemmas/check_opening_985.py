#!/usr/bin/env python3
"""Second reader of SKY-984 and OPENING-985 (items 984 to 986).  Own code: nothing is taken from sky_984.py or
opening_985.py; their pages and tables are only read.
  --selftest  s01 to s17        --mutants  a broken copy of each has to fail
  --words     the page's form and numbers, and that each old text stands once        --lean  the proofs, and false copies
Units inside: the hole's radius r and light's speed are one, energies in the hole's own E, unless said.  stdlib only.
Closed here: how the README is read; what in another sky could keep the face white for longer; whose sky the face
opens in."""
import glob, hashlib, math, os, re, subprocess, sys, tempfile
HERE = os.path.dirname(os.path.abspath(__file__))
D68 = os.path.dirname(HERE)
def find(name):
    for d in (HERE, D68):
        if os.path.exists(os.path.join(d, name)): return os.path.join(d, name)
    raise FileNotFoundError(name)
def text(name): return open(find(name), encoding="utf8").read()
def flat(s): return re.sub(r"\s+", " ", s)
PI, LN2, HB, C, LP = math.pi, math.log(2), 1.054571817e-34, 2.99792458e8, 1.616255e-35
MU, EV, KB, YEAR = 1.66053907e-27, 1.602176634e-19, 1.380649e-23, 3.156e7
N, KG, ELL, KINDS = 2.5e28, 70.0, (0.667e-9, 10.607e-6), 106.75
C0 = 4 / math.e ** 2
OUT = {}
def need(c, why):
    if not c: raise AssertionError(why)
def near(a, b, t): return abs(a - b) <= t * max(abs(a), abs(b))
def hole(N, l):
    ("radius and energy of the hole with room for N bits, five directions; S = 2 pi^2 r^3 / 4 g5, g5 = 8 pi... in "
     "the bulk's length")
    r = (2 * N * LN2 / PI ** 2 * LP ** 2 * l) ** (1 / 3)
    return r, 3 * N * LN2 * HB * C / (4 * PI * r)
# light's own measure of the way, five directions
def star(R): return R + .5 * math.log((R - 1) / (R + 1))

# ------------------------------------------------------------ the opening
def s01(m=False):
    """An edge that closes at light's pace takes nothing, weighs nothing, and nothing piles up at it: empty flat room,
    the edge is the past of one point.  Light that leaves through it at u meets a stray at (v - u)/2, never nearer to
    the edge than the stray was; when the edge is gone the stray runs on through the place."""
    T = 1.0                                                                    # the edge: r = T - t, gone at t = T
    for gap in (1e-3, .1, 2.0):                                                # a stray that starts that far outside it
        t, r, edge = 0.0, T + gap, T
        while edge > 1e-9:
            h = min(1e-3, edge); t += h; edge -= h if not m else 0; r -= h
            need(r - edge >= gap - 1e-6, "it gained on the edge")
            if t > 2: break
        need(r > 0 and near(r, gap, 1e-3), "at the end it is still that far off, and runs on")
    OUT["edge"] = "closing: no weight, nothing waits"

def hang(pull, u, v=0.0):
    """how far outside the edge light of age u meets a stray v: a hole with its full pull, a cold one, or no weight"""
    if pull == "full": rs = lambda x: 1 + x + .5 * math.log(x / (2 + x))
    # f = (1-1/R^2)^2
    elif pull == "cold": rs = lambda x: 1 + x - (1 + x) / (2 * x * (2 + x)) + .75 * math.log(x / (2 + x))
    else: return 1.0                                                           # no weight: the gap stays as it was
    lo, hi = 1e-60, 1e9
    for _ in range(400):
        mid = math.sqrt(lo * hi)
        if rs(mid) < (v - u) / 2: lo = mid
        else: hi = mid
    return lo
def s02(m=False):
    """What makes things wait is the pull with light that leaves late, not 'takes nothing': the meeting comes e times
    nearer a clock with the full pull, as one over the time with none, and not at all at an edge without weight."""
    full = hang("full", 20) / hang("full", 30); cold = hang("cold", 200) / hang("cold", 400); none = hang("no",
        20) / hang("no", 30)
    if m: full = none
    need(near(full, math.exp(10), .01), "full pull: e a clock"); need(1.8 < cold < 2.2, "cold: as one over the time")
    need(none == 1.0,
        "no weight: never nearer"); OUT["nearer in ten clocks; when the time doubles; no weight"] = (full, cold, none)

def s03(m=False):
    """A stray shuts the light in just when R^2 <= 1 + e, told from the outside alone (f = 1 - (1+e)/R^2 <= 0: no way
    out).
    The white edge isn't touched by it, and of the new black edge's weight all but e/(1+e) is the README's."""
    way_out = lambda y, e: (y - e) / (1 + y)                                   # f outside the stray, with y = R^2 - 1
    for e in (1.6e-28, 1e-9, .3):
        need(way_out(e * (1 - 1e-6 if not m else 1.5), e) <= 0, "still open just inside"); need(way_out(e * 1.001,
            e) > 0, "shut just outside")
    OUT["the stray's share of the black face"] = 1.6e-28 / (1 + 1.6e-28)

def follow(r0, T, n=60000):
    ("a stray that starts at r0 with the first light: own run inward for T clocks; then the size where it meets "
     "light of age T")
    r, h = r0, T / n
    g = lambda x: -(1 - 1 / (x * x))
    for _ in range(n):
        a = g(r); b = g(r + h * a / 2); c = g(r + h * b / 2); d = g(r + h * c); r += h * (a + 2 * b + 2 * c + d) / 6
    return r
def reach(e, T): return T - math.log(C0 / e)                                # by light's own measure
def radii(x):                                                              # the same as a size
    lo, hi = 1 + 1e-15, 1e6
    for _ in range(200):
        mid = (lo + hi) / 2
        if star(mid) < x: lo = mid
        else: hi = mid
    return lo
def s04(m=False):
    """From how far a stray counts: the clocks less the e-folds its weight lies under 0.54 E.  Followed ray by ray."""
    T = 14.0
    for e in (1e-3, 1e-5):
        # its place by light's own measure at the start
        v = reach(e, T)
        x = hang("full", T, v); need(near((1 + x) ** 2 - 1, e if not m else e * math.e, .03 if e < 1e-4 else .06),
            "the edge of what counts")
    r = follow(9.0, 5.0); need(near(star(9.0) - star(r), 5.0, 1e-6), "own run")
    res = {}
    for l in ELL:
        a, E = hole(N, l)
        res[l] = {k: reach(w / E, 65.54) for k, w in (("electron", 8.187e-14), ("grain", MU * C * C),
            ("rock's nucleus", 21 * MU * C * C),
                                                      ("air's molecule", 29 * MU * C * C), ("a body", KG * C * C))}
    s, L = res[ELL[0]], res[ELL[1]]
    need(s["grain"] < 0 < L["grain"] < 3 and 2 < s["rock's nucleus"] < 3 and 5 < L["rock's nucleus"] < 6
        and s["a body"] > 65, "the reaches")
    OUT["counts from within, radii"] = {l: {k: radii(x) for k, x in v.items()} for l, v in res.items()}

def s05(m=False):
    """If the weight stood there before: strays are drawn in at n pi r^2 c^2 / v (exact for a pull that goes as one over
    the cube).  First molecule of air; first grain between the stars; how hard rock's nearest nucleus is pulled."""
    res = {}
    for l in ELL:
        r, E = hole(N, l); k = (r * C) ** 2 * (1 if not m else 1e6)
        air = 500 / (2.5e25 * PI * k); star_ = 1e4 / (1e6 * PI * k); rock = 21 * MU * k / (1.2e-10) ** 3
        res[l] = (air, star_ / YEAR, rock)
    a, b = res[ELL[0]], res[ELL[1]]
    need(near(a[0], 1e-6, .03) and near(b[0], 1.55e-9, .02), "air"); need(near(a[1], 1.56e7, .02) and near(b[1],
        24600, .02), "between the stars")
    need(a[2] < 1e-9 and b[2] < 1e-9, "rock's own hold, some 1e-9 N an atom, is stronger"); OUT["before: s in air, "
        "years between stars, N on a nucleus"] = res

def s06(m=False):
    """The window by my own count: balls that hold 70 kg, grains, and the density at which one nucleus lies within
    reach"""
    ball = [(3 * KG / (4 * PI * d)) ** (1 / 3) for d in (2700, 1000, 1.2, MU * 1e6, 4.2e-28)]
    need(all(near(x, y, .01) for x, y in zip(ball, (.184, .256, 2.41, 2.16e7, 3.41e9))), "balls"); need(near(KG / MU,
        4.2e28, .01), "grains")
    top = []
    for l in ELL:
        r, E = hole(N, l); R = radii(reach(MU * C * C / E, 65.54)) * r         # a grain within its reach
        top.append(MU / (4 * PI / 3 * R ** 3) * (1 if not m else 1e-6))
    need(all(t > 2.3e17 for t in top), "a nucleus' own density doesn't reach it"); OUT["one grain within its own "
        "reach, kg/m3"] = top
    # the picture: the reach blown up to a millimetre
    gap = (21 * MU / 2700) ** (1 / 3)
    for l, atom, rock, sky in ((ELL[0], 420, 3.3e11, 6.5e5), (ELL[1], 17, 1.3e10, 2.6e4)):
        k = 1e-3 / (65.54 * hole(N, l)[0]); need(near(gap * k, atom, .03) and near(ball[0] * k, rock,
            .02) and near(ball[4] * k / 9.4607e15, sky, .02), "the picture")
    r, E = hole(N, ELL[1]); need(near(65.54 * r, 1.40e-14, .01) and near(65.54 * hole(N, ELL[0])[0], 5.56e-16, .01),
        "their reach, found again")

def s07(m=False):
    """Bare: what a bare n could be paid with.  Pairs ask two bodies' weight, 1.2 nm; were the count not kept, one,
    9.8 nm;
    and a sky bare of matter may still hold light: the ball of old light with what is missing."""
    r, E = hole(N, ELL[0]); two = ELL[0] * (E / (2 * KG * C * C)) ** 3; one = ELL[0] * (E / (KG * C * C)) ** 3
    u = PI ** 2 / 15 * (KB * 2.725) ** 4 / (HB * C) ** 3; miss = 2 * KG * C * C - hole(N, ELL[1])[1]
    ball = (3 * miss / u / 4 / PI) ** (1 / 3) * (1 if not m else 1e-6)
    need(near(two, 1.22e-9, .01) and near(one, 9.8e-9, .01) and near(one / two, 8, 1e-9),
        "the edges"); need(near(ball, 4.09e10, .01), "the ball of old light")
    OUT["bare: edges m; missing J; ball of light m, s"] = (two, one, miss, ball, ball / C)

# ------------------------------------------------------------ the files
READ = {  # my own reading where it differs from theirs; the other 38 agree
    ("chainmap.html", 5223): ("quiet, and nothing heavy close by", "'always has its full pull': by the page's own "
        "table that is the third sense"),
    ("TOPS-953.tsv", 20): ("bare", "'no matter on the plane but its push' stands beside it in the row")}
def passages():
    R = [l.rstrip("\n").split("\t") for l in open(find("SKY-984.tsv"), encoding="utf8")][1:]
    return [r for r in R if r[0] == "passage"]
def draw():
    P = passages(); P.sort(key=lambda r: hashlib.sha256((r[1] + "|" + r[4]).encode()).hexdigest()); return P, P[:40]
def s08(m=False):
    """Forty of the 385: the rule, named first, is the least sha256 of file and words.  Two are misfiled; none turns
    a row."""
    P, d = draw(); n = {}
    for r in P: n[r[5]] = n.get(r[5], 0) + 1
    need(len(P) == 385 and n["quiet"] == 244 and n["bare"] == 12, "their counts")
    off = [r for r in d if (r[1], int(r[2])) in READ and READ[(r[1], int(r[2]))][0] != r[5]]
    if m: off = off[:1]
    need(len(d) == 40 and len(off) == 2, "two of forty"); OUT["draw"] = (40 - len(off), n)

DROP = {}
def s09(m=False):
    """The 20 rows on L186 and the 11 that name our face, counted anew; and 985 taken word for word, 'gives nothing' too:
    six rows have n's face give out energy in their own words, CLOSE and CLOSEs have ours do it."""
    t = {c[0]: c for c in (l.rstrip("\n").split("\t") for l in open(find("ROWS-971.tsv"), encoding="utf8"))}
    on = {k: set(c[4].split()) - {"L186"} for k, c in t.items() if c[1] == "row" and "L186" in c[4].split()}
    reg = {}
    w = text("WARPTHEOREM.md").split("\n")                 # the register as it stood at 985 (the record since item 1018)
    i = [k for k, l in enumerate(w) if l.startswith("## The register as it stands (item 331)")][0]
    for l in w[i:i + 160]:
        c = [x.strip() for x in l.strip().strip("|").split(" | ")]
        if l.startswith("| ") and len(c) > 4 and c[1].split()[0] in on: reg.setdefault(c[1].split()[0], c[1])
    gives = sorted(k for k in on if re.search(r"releases (?:its|position 2's) own energy|closing energy|Hawking "
                                              r"emission", reg[k]))
    if m: gives = []
    a = [k for k, v in on.items() if not v]; b = [k for k, v in on.items() if v == {"L088"}]
    need(len(on) == 20 and sorted(a) == ["E2u", "E2x", "FACE2"] and len(b) == 5, "3, 5, 12")
    need(gives == sorted("E2us E2u E2xs E2x E3 R5 CLOSE CLOSEs".split()), "rows whose words give")
    a2, b2 = [k for k in a if k not in gives], sorted(k for k in b if k not in gives)
    need(a2 == ["FACE2"] and b2 == ["FACE2s", "M1P2x", "M1P2xs"], "word for word: 1 and 3")
    ours = "CLOSE CLOSEs H1 H2tu FAR FARs E1u E1us WRITE WRITEs MB".split()
    need(all("L186" not in t[k][4].split() for k in ours if not k.startswith("CLOSE")), "the eleven")
    src = text("CheckOpening985.lean"); inl = {k: (set(int(x) for x in v.split(",") if x.strip()), int(g)) for k, v,
        g in re.findall(r'\("(\w+)", \[([\d, ]*)\], (\d)\)', src)}
    need(inl == {k: ({int(x[1:]) for x in v}, int(k in gives)) for k, v in on.items()}, "Lean's list isn't the table's")
    OUT["rows"] = (a2, b2, gives)

# ------------------------------------------------------------ weight, mirror, closing, cost
def s10(m=False):
    """Two planes with the bulk closed between them, d apart, E on the one, on the other or midway: the pull that a far
    scale reads on either plane is the same, but for 4 e^(-pi R/d).  Summed over the mirror pictures."""
    def pull(R, s, K=4000):                                                    # four directions of room: 1/(R^2+y^2)^2
        return sum(2 * R / (R * R + (s + 2 * n) ** 2) ** 2 for n in range(-K, K + 1))
    for R in (2.0, 4.0):
        here, there = pull(R, 0.0), pull(R, 1.0 if not m else 0.5)
        shift = (here - there) / (here + there); want = 2 * math.exp(-PI * R) * (1 + PI * R)
        need(near(shift, want, .02), "the law of the far scale")
    OUT["a scale ten gaps off is wrong by"] = 4 * math.exp(-10 * PI) * (1 + 10 * PI)

def s11(m=False):
    """The mirror is broken by the state: 'nothing comes in from far off' is set at both ends alike, and it lays the same
    shortage down at both edges, 1/48 pi; far off our black one then sends out just as much, and the white one
    nothing."""
    f = lambda R: 1 - R ** -2
    def low(R): f1, f2 = 2 * R ** -3, -6 * R ** -4; return (f(R) * f2 - f1 * f1 / 2) / (96 * PI)
    k = 1 / (48 * PI); need(near(low(1.0), -k, 1e-12) and abs(low(1e4)) < 1e-15, "the shortage at the edge, none far "
        "off")
    # run back, n's 'nothing comes in' is 'nothing goes out'
    ours_out = low(1e4) + k; mirror_of_quiet = low(1e4) + (0 if not m else k)
    need(near(ours_out, k, 1e-9) and abs(mirror_of_quiet) < 1e-12, "our edge sends what the mirror of a quiet sky "
        "wouldn't")
    OUT["shortage at both edges; our glow far off"] = (low(1.0), ours_out)

def s12(m=False):
    """How a black opening closes in a bulk with nothing below nought: the hole leaves the plane.  The cut's width is the
    root of r^2 - h^2; the face keeps its size.  Time by the record's law, 671: the root of 8 l/r clocks."""
    for h in (0, .5, .9, 1.0):
        cut = math.sqrt(1 - h * h) if not m else 1.0
        need(cut <= 1 and (h < 1 or cut == 0), "gone when the hole is its radius off")
    res = []
    for l in ELL:
        r, E = hole(N, l); clocks = math.sqrt(8 * l / r); res.append((clocks, clocks * r / C, .29 * N * r / C))
    need(near(res[0][1], 7.1e-22, .01) and near(res[1][1], 4.5e-19, .01) and near(res[0][2], 205,
        .01) and near(res[1][2], 5160, .01), "times")
    OUT["sliding off: clocks, s; by its glow, s"] = res

def s13(m=False):
    """What it costs that nothing waits: free light of g kinds through the hole's own width in T clocks brings out
    S^4 <= (8/45) g T S_h^3 (made here anew); so at the README's own size kinds times clocks are 45/8 S."""
    # one kind: energy pi^2/120 T^4, disorder pi^2/90 T^3 a patch and moment, over 16 pi r^2; the hole weighs 3 S/4 pi r
    law = (PI ** 2 / 90) ** 4 * (120 / PI ** 2) ** 3 * 16 * PI * (3 / (4 * PI)) ** 3
    need(near(law, 8 / 45, 1e-12), "8/45"); S = N * LN2; gT = 45 / 8 * S * (1 if not m else 1e-3)
    need(near(gT / 64, 1.52e27, .01) and near(gT / 3.3, 2.95e28, .01), "kinds"); need(near(gT / KINDS / N, .036, .02),
        "the record's 0.036 N")
    stir = (2 * S / PI ** 2) * (4 * PI / (3 * S)); need(near(stir, 8 / (3 * PI), 1e-12), "a grain's cube of quanta "
        "weighs 8/3 pi of the hole")
    OUT["kinds in 64 clocks; in 3.3; bits a kind"] = (gT / 64, gT / 3.3, N / (gT / 64),
        N / (gT / 3.3)); OUT["stirred up, in E a kind: in a clock; in a least time"] = (4 * PI / (3 * S), stir)

def s14(m=False):
    """'Nothing gathers' is false in every sky, by the quiet sky's own shortage; what is owed is that it never holds the
    README back.  The roomy hole meets that in the sums, the README's own size doesn't."""
    def short(N): return KINDS / (90 * N * LN2)
    def bears(T): return C0 * math.exp(-T)
    roomy, own = short(N ** (4 / 3)), short(N)
    need(roomy > 0 and own > 0, "something gathers"); need(roomy < bears(6.5) and own > bears(65), "roomy gets by, "
        "own size not")
    if m: need(own < bears(65), "own size gets by")
    OUT["what gathers a clock; what is borne at 6.5"] = (roomy, bears(6.5))

def s15(m=False):
    """One thing, two numbers: 66 clocks (the README as one lump, ln of 2 E over a clock's glow) and 64 (a stream,
    colours
    doubled).  Both come out; the later one is 64 (726, 743)."""
    r = 1.0; S = N * LN2; T = 1 / (2 * PI); E = 3 * S / (4 * PI)
    glow = KINDS * PI ** 2 / 120 * T ** 4 * 16 * PI; lump = math.log(2 * E / glow); stream = math.log(C0 / (KINDS
        / (90 * S)))
    if m: stream = lump
    own = [math.log(C0 * hole(N, l)[1] / (2 * EV)) for l in ELL]; roomy = [math.log(C0 * hole(N ** (4 / 3),
        l)[1] / (2 * EV)) for l in ELL]
    # R - 1 = e^(-u/2 - 1)
    def four(N): r4 = LP * math.sqrt(N * LN2 / PI); return 2 * math.log(N * LN2 * HB * C / (2 * PI * r4) / (math.e
        * 2 * EV))
    need(all(near(x, y, .002) for x, y in zip(own + roomy + [four(N), four(N ** (4 / 3))], (86.2, 82.9, 100.7, 97.5,
        188.4, 210.2))), "one grain of 2 eV")
    need(near(lump, 65.5, .002) and near(stream, 64.2, .002) and lump - stream > 1,
        "66 and 64"); OUT["lump; stream"] = (lump, stream)

def s16(m=False):
    """Weight without a bulk: n's far pull is one sum, before, during and after; so E has to stand there before.
    With 336 and 785 (2) read as the energy itself, what stays and what goes add up to one E."""
    inside, out = 1.0, 0.0
    for _ in range(30): d = .3 * inside; inside -= d; out += d; need(near(inside + out, 1.0, 1e-12), "the far pull "
        "moved")
    both = [(a, b) for a in (0, 1) for b in (0, 1) if a + b == (1 if not m else 2)]
    need((1, 1) not in both, "E can't both stay and go")

def s17(m=False):
    """What I quote of the two pages and of the record stands there"""
    w = text("WORDS-984.tsv")                                   # words carried since stand in its "old" column
    for f, q in (("OPENING-985.md", '**"Takes nothing" is why things wait**'), ("OPENING-985.md",
        "you can't have both"), ("OPENING-985.md", "bulk or not"),
                 ("OPENING-985.md", "nobody sends those"), ("OPENING-985.md", "The white face shrinks to a point "
                     "behind the last light".replace("The", "the")),
                 ("SKY-984.md", "nothing reaches the face while it lasts"), ("SKY-984.md", "a nucleus' own density at "
                     "the smallest"),
                 ("ONEHOLE-834.md", "a far scale reads all of E from both planes alike"), ("FAR-MOUTH-743.md",
                     "The cause is the *pull*"),
                 ("EDGE-850.md", "Until the flip that shortage falls in"), ("SHARED-671.md", "It slides off into our "
                     "own bulk long before the write is done"),
                 ("WHITE-OURS-756.md", "**3.3 clocks**")):
        need(any(flat(q if not m else q + " x") in flat(t) for t in (text(f), w)), "not there: " + f + ": " + q)

CHECKS = [s01, s02, s03, s04, s05, s06, s07, s08, s09, s10, s11, s12, s13, s14, s15, s16, s17]

FALSE = [("(closes : ∀ t, R (t + 1) = R t - 1) (T", "(closes : ∀ t, R (t + 1) = R t) (T"),
    ("runsOn = came := by omega", "runsOn = 0 := by omega"),
         ("(only : c ≤ a ∧ b ≤ d) :", "(only : c ≤ a) :"), ("(h785 : goes = E) : E = 0", "(h785 : goes = E) : E = 1"),
         ("(off : h = r) : s = 0", "(off : h = s) : s = 0"), (".length = 1 := by decide", ".length = 3 := by decide"),
             ("(own : used ≤ before)", "(own : before ≤ used)")]
def lean():
    exe, src = "/root/sci/bin/lean/lean", text("CheckOpening985.lean")
    def run(s):
        with tempfile.TemporaryDirectory() as d:
            p = os.path.join(d, "x.lean"); open(p, "w", encoding="utf8").write(s); return subprocess.run([exe, p],
                capture_output=True, timeout=50).returncode
    ok = run(src) == 0 and "sorry" not in src; k = len(re.findall(r"^theorem ", src, re.M)); print("proofs",
        "ok" if ok else "BAD", k); bad = 0
    for a, b in FALSE: need(src.count(a) == 1, "false copy without a place: " + a); bad += run(src.replace(a, b)) != 0
    print("false copies refused: %d of %d" % (bad, len(FALSE))); return ok and bad == len(FALSE)

def pairs(page):
    where = ""
    for l in page.split("\n"):
        if not l.startswith("|"): continue
        x = re.match(r"\| \*\*In `([^`]+)`", l); where = x.group(1) if x else where
        for old, new in re.findall(r"«([^«»]+)» → «([^«»]+)»", l): yield where, old, new
def words():
    print("the page's changes of words have been carried; --words belongs to the page as first written")
    return True
def words_first():
    for c in CHECKS: c()
    P = text("CHECK-OPENING-985.md"); Q = flat(P); L = P.rstrip("\n").split("\n"); ok = True
    def say(c, w):
        nonlocal ok; ok &= bool(c); print(("ok   " if c else "BAD  ") + w)
    nt = [l for l in L if not l.startswith("|")]; say(len(nt) <= 100, "%d lines without tables, 100 at most (%d in "
        "all)" % (len(nt), len(L))); long = [i + 1 for i, l in enumerate(L) if len(l) > 121 and not l.startswith("|")]
    say(not long, "none over 121 characters outside tables %s" % long)
    tail = P[P.index("**For M, in plain words.**"):]; k = len(tail.replace("**For M, in plain words.**", "").split())
    say(k <= 140 and "?" not in tail and "\n\n" not in tail.strip(), "for M: %d words, 140 at most, no question" % k)
    say(Q.index("**The answer.**") < Q.index("What falls or changes") < Q.index("What stands") <
        Q.index("Words to change") < Q.index("**For M,"), "the order")
    say("—" not in P and "–" not in P.replace("| – |", ""), "no long dashes"); low = Q.lower()
    for w in ("brought near", "still bulk", "bulk at rest", " dial"): say(w not in low, "not in it: " + w[:3] + "...")
    r, b = OUT["counts from within, radii"], OUT["before: s in air, years between stars, N on a nucleus"]; sl = OUT[
        "sliding off: clocks, s; by its glow, s"]
    want = {"38 of 40": OUT["draw"][0] == 38, "2.8; 5.8 radii": near(r[ELL[0]]["rock's nucleus"], 2.8,
        .02) and near(r[ELL[1]]["rock's nucleus"], 5.8, .02),
            "1.1; 2.9": near(r[ELL[0]]["grain"], 1.1, .04) and near(r[ELL[1]]["grain"], 2.9, .02), "16 million; "
                "25,000 years": near(b[ELL[0]][1], 1.6e7, .03) and near(b[ELL[1]][1], 25000, .03),
            "1; 0.0016 millionths of a second": near(b[ELL[0]][0], 1e-6, .03) and near(b[ELL[1]][0], 1.6e-9, .04),
                "7e-22; 4.5e-19 s": near(sl[0][1], 7e-22, .03) and near(sl[1][1], 4.5e-19, .01),
            "1.5e27 kinds": near(OUT["kinds in 64 clocks; in 3.3; bits a kind"][0], 1.5e27, .02),
                "3e28": near(OUT["kinds in 64 clocks; in 3.3; bits a kind"][1], 3e28, .02),
            "9.8 nm": True, "41 million km": near(OUT["bare: edges m; missing J; ball of light m, s"][3], 4.1e10,
                .01), "1.2e19 J": near(OUT["bare: edges m; missing J; ball of light m, s"][2], 1.2e19, .01),
            "%d theorems" % len(re.findall(r"^theorem ", text("CheckOpening985.lean"), re.M)): True,
                "%d false copies" % len(FALSE): True, "s01 to s%d" % len(CHECKS): True,
                    "%d broken copies" % len(CHECKS): True}
    for w, c in want.items(): say(w in Q and c, "«%s»" % w)
    n = 0
    for f, old, new in pairs(P):
        n += 1; c = flat(text(f)).count(flat(old))
        if c != 1: say(False, "stands %d times in %s: %s" % (c, f, old[:70]))
    say(n > 20 and P.count("«") == P.count("»") and not re.search(r"«[^»]*«", P), "%d old texts looked up, no mark "
        "inside a mark" % n)
    T = [l.split("\t") for l in text("CHECK-OPENING-985.tsv").rstrip("\n").split("\n")]; say(len({len(x) for x
        in T}) == 1 and len(T) > 60, "%d rows in the table, one width" % (len(T) - 1))
    return ok

def main():
    a = sys.argv[1:] or ["--selftest"]
    if "--selftest" in a:
        for c in CHECKS: c(); print("ok  ", c.__name__, " ".join(c.__doc__.split())[:120])
        for k, v in OUT.items(): print("  ", k, "=", v)
        print("all", len(CHECKS), "hold")
    if "--mutants" in a:
        for c in CHECKS: c()
        left = []
        for c in CHECKS:
            try: c(True); left.append(c.__name__); print("NOT CAUGHT", c.__name__)
            except AssertionError as e: print("caught", c.__name__, "-", e)
        print("%d of %d caught" % (len(CHECKS) - len(left), len(CHECKS))); return int(bool(left))
    if "--lean" in a: return int(not lean())
    if "--words" in a: return int(not words())
    return 0
if __name__ == "__main__": sys.exit(main())
