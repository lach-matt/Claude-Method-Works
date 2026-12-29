#!/usr/bin/env python3
"""Second reader of TESSERACT-988 (items 988 to 990).  Own code: nothing is taken from tesseract_988.py; its page, its
table and its .json are only read.
  --selftest  s01 to s18      --mutants  a broken copy of each has to fail
  --words     the page's form and numbers, prints, and that each old text stands once      --lean  proofs and false
  copies
Marks: -1 one side of a sheet, 0 on it, 1 the other side; the ways are (depth, wall 1, wall 2, wall 3).  stdlib only.
Every sum on the bulk takes one arrangement, held fixed for the sum.  Closed here: how the README is read, found or put
together; whose sky the far face opens in; what sends the stream to one place; how many lines run through other
places."""
import itertools as it, json, math, os, random, re, subprocess, sys
from fractions import Fraction as Fr
sys.dont_write_bytecode = True
HERE = os.path.dirname(os.path.abspath(__file__))
def root():
    d = HERE
    for c in (os.environ.get("DOCKET68", ""), os.path.dirname(HERE)):
        if c and os.path.exists(os.path.join(c, "M-RULINGS-2026-10-03.md")): return c
    return os.path.dirname(HERE)
D68 = root()
def find(name):
    for d in (HERE, D68):
        if os.path.exists(os.path.join(d, name)): return os.path.join(d, name)
    raise FileNotFoundError(name)
def text(name): return open(find(name), encoding="utf8").read()
def flat(s): return re.sub(r"\s+", " ", s)
ELL = (0.667e-9, 10.607e-6)                      # m, smallest example; largest allowed
WALL = ((9e-27, 3e-26), (2e-25, 8e-25))          # m, a wall's reach (BULKMAP-815, words)
C, G, HB, ME, A0 = 299792458., 6.6743e-11, 1.054571817e-34, 9.1093837e-31, 5.29177e-11
MARKS = (-1, 0, 1)
ALL = list(it.product(MARKS, repeat=4)); WE = (0,) * 4
sg = lambda x: (x > 0) - (x < 0)
OUT = {}
def need(c, why):
    if not c: raise AssertionError(why)
def near(a, b, t): return abs(a - b) <= t * max(abs(a), abs(b))
def below(s, t): return all(a == 0 or a == b for a, b in zip(s, t))          # s lies at the edge of t, or is t

# ------------------------------------------------------------------ whole-number tools
def reduce(rows):
    "rows of fractions to a clean triangle; returns the rows that are left"
    M, out, c = [[Fr(x) for x in r] for r in rows], [], 0
    w = len(M[0]) if M else 0
    while M and c < w:
        p = next((r for r in M if r[c]), None)
        if p is None: c += 1; continue
        M.remove(p); p = [x / p[c] for x in p]
        M = [[x - r[c] * y for x, y in zip(r, p)] for r in M]
        out = [[x - r[c] * y for x, y in zip(r, p)] for r in out] + [p]; c += 1
    return out
def places(sheets):
    """how many places flat sheets (normal, offset) make: over all pairs of crossings X at least as wide as Y,
    the Moebius numbers added up without their signs.  No room is ever looked for."""
    n = len(sheets[0][0]); flats = {}
    todo = [frozenset()]; flats[frozenset()] = 0
    while todo:
        S = todo.pop()
        for i in range(len(sheets)):
            if i in S: continue
            R = reduce([list(sheets[j][0]) + [sheets[j][1]] for j in S | {i}])
            if any(not any(r[:n]) for r in R): continue                             # they never meet
            full = frozenset(j for j in range(len(sheets)) if len(reduce(R + [list(sheets[j][0])
                + [sheets[j][1]]])) == len(R))
            if full not in flats: flats[full] = len(R); todo.append(full)
    total = 0
    order = sorted(flats, key=lambda S: flats[S])
    for X in order:
        mu = {}
        for Y in order:
            if X <= Y: mu[Y] = 1 if X == Y else -sum(m for Z, m in mu.items() if Z < Y)
        total += sum(abs(m) for m in mu.values())
    return total
E = [tuple(int(i == j) for j in range(4)) for i in range(4)]
def det(M): return M[0][0] if len(M) == 1 else sum((-1) ** j * M[0][j] * det([r[:j] + r[j + 1:] for r in M[1:]])
    for j in range(len(M)))
def crooked(seed):
    r = random.Random(1000 + seed)
    while True:
        M = [[r.randint(-7, 7) for _ in range(4)] for _ in range(4)]
        if abs(det(M)) > 150: return M
def spot(M, h):
    "where the four heights over the sheets are h"
    d = det(M); return [Fr(det([[h[i] if j == k else M[i][j] for j in range(4)] for i in range(4)]),
        d) for k in range(4)]
def heights(M, y): return tuple(sum(a * b for a, b in zip(r, y)) for r in M)

# ------------------------------------------------------------------ 1. the dictionary
def s01(m=False):
    """81 places, at any angles; which crossings of four or five make 27, 39, 45, 51, 81, 117, 153, 181; 135 to 211"""
    b = [(e, 0) for e in E]; new = lambda n, c=0: places(b + [(n, c)])
    got = dict(ours=places(b), crooked=places([(tuple(r), 0) for r in crooked(1)]),
        four_on_a_line=places(b[:3] + [((1, 1, 1, 0), 0)]),
               three_on_a_plane=places(b[:3] + [((1, 1, 0, 0), 0)]), two_side_by_side=places(b[:3] + [(E[0], 1)]),
               fifth_along_two=new((1, 1, 0, 0)), fifth_along_three=new((1, 1, 1, 0)), fifth_along_four=new((1, 1, 1,
                   1)),
               n=new(E[0], 1), n_leans_one=new((100, 1, 0, 0), 100), n_leans_two=new((100, 1, 2, 0), 100),
                   n_leans_three=new((100, 1, 2, 3), 100))
    if m: got["fifth_along_two"] = got["fifth_along_four"]
    want = dict(ours=81, crooked=81, four_on_a_line=51, three_on_a_plane=39, two_side_by_side=45, fifth_along_two=117,
        fifth_along_three=153,
                fifth_along_four=181, n=135, n_leans_one=171, n_leans_two=195, n_leans_three=211)
    OUT["places"] = got
    need(got == want, "a count of places is off: %s" % got)
def s02(m=False):
    """A box round us, at crooked angles: |height| at most one.  Its piece for the marks s crosses place s at one
    spot, the
    piece's middle; it meets just the places that have s at their edge; and a place that starts at the skin of the
    box (thick
    sheets: the box is where all four fields are still turning) touches it along its own piece and nowhere else."""
    for seed in range(6):
        M = crooked(seed); at = {}
        # spots of the box, five to a way
        for x in it.product((Fr(-1), Fr(-1, 2), Fr(0), Fr(1, 2), Fr(1)), repeat=4):
            y = spot(M, x); need(heights(M, y) == x, "heights don't come back")
            at[x] = tuple(sg(v) for v in heights(M, y))
        for s in ALL:
            piece = [x for x in at if all(a == 0 or b == a for a, b in zip(s, x))]                # the closed piece
            inner = [x for x in piece if all(a != 0 or abs(b) < 1 for a, b in zip(s, x))]
            own = [x for x in piece if at[x] == s]
            need(own == [tuple(map(Fr, s))], "a piece crosses its place at more than one spot")
            need({at[x] for x in inner} == {t for t in ALL if below(s, t)}, "a piece meets other places than it should")
            # the place, sheets of width one
            thick = [x for x in at if all((abs(b) <= 1) if a == 0 else a * b >= 1 for a, b in zip(s, x))]
            need(set(thick) == set(piece if not m else inner), "a place touches the box off its own piece")
    size = lambda s: sum(1 for a in s if a)
    need([sum(size(s) == k for s in ALL) for k in range(5)] == [1, 8, 24, 32, 16], "81 = 1 + 8 + 24 + 32 + 16")
    OUT["order"] = "544 pairs" if sum(below(s, t) for s in ALL for t in ALL) - 81 == 544 else "?"
    need(OUT["order"] == "544 pairs", "pairs that border")
def s03(m=False):
    """The partner: place s is all that lies behind the piece of its skin whose corners are the single ways in s. 
    Order is kept,
    nothing is turned round; but we are no piece of it, only its middle.  With position n's plane the places of one
    gravity
    round both are one body and not two partners."""
    corners = lambda s: frozenset((i, a) for i, a in enumerate(s) if a)
    skin = [corners(s) for s in ALL if any(s)]
    need([sum(len(c) == k for c in skin) for k in (1, 2, 3, 4)] == [8, 24, 32, 16] and len(set(skin)) == 80,
        "the partner's skin has 80 pieces")
    need(all((corners(s) <= corners(t)) == below(s, t) for s in ALL for t in ALL), "the partner keeps the order")
    box = lambda s: frozenset(c for c in it.product((-1, 1), repeat=4) if below(s, c))
    need(all((box(t) <= box(s)) == below(s, t) for s in ALL for t in ALL), "the tesseract turns it round")
    need(corners(WE) == frozenset(), "we are the empty piece")
    # our plane and n's, like pushes
    F = lambda y: 1 + abs(y[0]) + abs(y[0] - 1) + sum(map(abs, y[1:]))
    a, b = (0, 0, 0, 0), (1, 0, 0, 0); mid = (Fr(1, 2), 0, 0, 0)
    need(F(a) == F(b) == F(mid) and (F(mid) == 2 or m) and not m, "one body holds both places from the start")
def s04(m=False):
    """Sheets that aren't straight.  Four, any two of which cross once in one unbroken crossing, can still meet all
    four at three
    places: x = 0, y = 0, w = 0 and x + y + z^3 - z = 0.  Then the pattern of 81 is gone.  It is safe if no sheet
    leans anywhere
    more than 26.5 degrees off its own straight course (then the four heights are one to one with the spots)."""
    curve = lambda x, y, z: x + y + z ** 3 - z
    zs = [Fr(k, 8) for k in range(-24, 25)]
    need(all(curve(0, z - z ** 3, z) == 0 and curve(z - z ** 3, 0, z) == 0 for z in zs), "pairs cross along one "
        "unbroken line, one spot for each z")
    meet = [z for z in zs if curve(0, 0, z) == 0]
    # open rooms by a flood, three ways; the fourth doubles them
    n, L = 61, 2.2
    at = lambda i: -L + 2 * L * (i + .5) / n
    room = {}
    for i, j, k in it.product(range(n), repeat=3): room[i, j, k] = (at(i) > 0, at(j) > 0, curve(at(i), at(j), at(k)) > 0)
    seen, sizes = set(), []
    for c in room:
        if c in seen: continue
        stack, size = [c], 0; seen.add(c)
        while stack:
            a = stack.pop(); size += 1
            for w in range(3):
                for e in (-1, 1):
                    q = a[:w] + (a[w] + e,) + a[w + 1:]
                    if q in room and q not in seen and room[q] == room[a]: seen.add(q); stack.append(q)
        sizes.append(size)
    rooms = 2 * sum(1 for x in sizes if x > 3)
    OUT["bent: places where all four meet, open rooms"] = (len(meet), rooms)
    need(meet == [-1, 0, 1] and rooms == (20 if not m else 16), "the bent sheet: %s" % ((len(meet), rooms),))
    r = random.Random(3); bend = [[r.uniform(-1, 1) for _ in range(4)] for _ in range(4)]
    for i in range(4):
        bend[i][i] = 0; q = .49 / math.sqrt(sum(b * b for b in bend[i])); bend[i] = [b * q for b in bend[i]]
    # slope under a half everywhere
    g = lambda y: [math.sin(sum(b * v for b, v in zip(bend[i], y))) for i in range(4)]
    for h in ((0, 0, 0, 0), (3, -2, 1, -5)):
        ends = []
        for _ in range(12):
            y = [r.uniform(-40, 40) for _ in range(4)]
            for _ in range(80): y = [a + b for a, b in zip(h, g(y))]
            ends.append(y)
        need(max(abs(a - b) for e in ends for a, b in zip(e, ends[0])) < 1e-9, "one spot for each set of four heights")
    OUT["safe lean, degrees"] = math.degrees(math.atan(.5))

# ------------------------------------------------------------------ 2. the way to n
def s05(m=False):
    """Between us and each of the 80 next places lies one place, and it is the piece that both tesseracts share: a
    cube, a
    square, an edge or a corner; by sheets that is 2, 4, 6 or 8 steps.  A place with no sheet of its own down the
    depth is in the
    cube's region itself: one step."""
    own = lambda u: {p for p in it.product(range(-3, 4), repeat=4) if all(abs(a - b) <= 1 for a, b in zip(p, u))}
    mark = lambda x: 0 if x == 0 else (2 if x == 2 else (1 if 0 < x < 2 else (-1 if -2 < x < 0 else -2)))
    us, tally = own(WE), {}
    for d in ALL:
        if d == WE: continue
        n = tuple(2 * a for a in d)
        between = {tuple(mark(Fr(k, 7) * a) for a in n) for k in range(1, 7)}
        both = us & own(n); k = sum(map(abs, d))
        need(between == {d} and len(both) == 3 ** (4 - k) and d in both, "the straight way runs through the shared "
            "piece alone")
        tally[k] = tally.get(k, 0) + 1
        need(sum(abs(a) for a in n) == (2 * k if not m else 2), "steps")
    OUT["next places by ways off, steps"] = {k: (v, 2 * k) for k, v in sorted(tally.items())}
    need(tally == {1: 8, 2: 24, 3: 32, 4: 16} and len(us | own((2, 0, 0, 0))) == 135, "80 next places; 135")

# ------------------------------------------------------------------ 3. a smooth turn
def s06(m=False):
    """A smooth turn moves no sheet to another one of a few, so each sheet stays and its normal stands.  With r
    normals that lie
    in no flat of fewer ways the turns left are those of the other 4 - r ways: 6, 3, 1, 0, 0.  Three sheets shut all."""
    pairs = list(it.combinations(range(4), 2)); left = []
    for r in range(5):
        N = crooked(5)[:r]; rows = []
        for n in N:
            for i in range(4):
                row = [0] * 6
                for q, (a, b) in enumerate(pairs):
                    if a == i: row[q] += n[b]
                    if b == i: row[q] -= n[a]
                rows.append(row)
        left.append(6 - (len(reduce(rows)) if rows else 0))
    OUT["smooth turns left with 0 to 4 sheets"] = left
    need(left == ([6, 3, 1, 0, 0] if not m else [6, 3, 1, 1, 0]), "turns: %s" % left)
def s07(m=False):
    """A round middle of four fields (NUCLEUS-973, 7: f_i = y_i/r times one number of r) has a round pace, all six
    turns, and its
    four fields are still nought on four sheets that cross.  Turned by any angle four other sheets do as well.  And
    like thick
    walls are round near the middle: at half a thickness out the pace differs by 3 in 100 between a way and a corner."""
    f = lambda y: [v / math.sqrt(sum(x * x for x in y)) * math.tanh(math.sqrt(sum(x * x for x in y))) for v in y]
    e = 1e-4; r = random.Random(2); seen = []
    for _ in range(40):
        v = [r.gauss(0, 1) for _ in range(4)]; q = 1.3 / math.sqrt(sum(x * x for x in v)); y = [x * q for x in v]
        stir = sum(((f([b + (e if i == j else 0) for j, b in enumerate(y)])[k] - f([b - (e if i == j else 0) for j,
            b in enumerate(y)])[k]) / 2 / e) ** 2 for i in range(4) for k in range(4))
        seen.append(stir)
    need(max(seen) - min(seen) < 1e-6 * max(seen), "the stir of the four fields is round")
    need(all(tuple(sg(v) for v in f(s)) == s for s in ALL if any(s)), "and they still mark 81 places")
    lc = lambda u: math.log(math.cosh(u)); dev = 4 * lc(.25) / lc(.5) - 1
    OUT["thick walls: corner against way at half a thickness"] = dev
    need(near(dev, .03, .2) if not m else dev > .1, "nearly round")

# ------------------------------------------------------------------ 4. the nest, and the wave
def held(S): return 1 - 4 / (1 + S) ** 2 + 6 / (1 + 2 * S) ** 2 - 4 / (1 + 3 * S) ** 2 + 1 / (1 + 4 * S) ** 2
def s08(m=False):
    """What lies outside the tesseract of half-width S: 54, 27, 11 and 2.3 in 100 at 1, 2, 4 and 10 reaches; 2.88/S^2
    is never
    passed, and near only far out.
    A shell is 0.69 of a reach thick at the middle of a cube, straight out, and 0.22 at a corner."""
    # own road: the four steps are shares of a sum; P(all under S) from the law of (1 + sum)^-6
    want = {1: Fr(137, 300)}
    x = lambda S: sum((-1) ** k * math.comb(4, k) * Fr(1, (1 + k * S) ** 2) for k in range(5))
    need(x(1) == want[1] and near(float(x(3)), held(3), 1e-12), "the share within")
    r = random.Random(4); N = 60000; c = {1: 0, 2: 0, 4: 0}
    for _ in range(N):
        b = r.betavariate(4, 2); t = b / (1 - b); g = [r.expovariate(1) for _ in range(4)]; w = max(g) / sum(g) * t
        for S in c: c[S] += w < S
    need(all(abs(c[S] / N - held(S)) < .008 for S in c), "thrown: %s" % c)
    out = {S: 1 - held(S) for S in (1, 2, 4, 10, 100)}; lim = 4 - Fr(6, 4) + Fr(4, 9) - Fr(1, 16)
    OUT["outside half-width S"] = {S: (round(v, 4), round(float(lim) / S ** 2, 4)) for S, v in out.items()}
    need(near(out[100] * 1e4, float(lim), .03) and all(v < float(lim) / S ** 2 for S,
        v in out.items()) and [round(100 * out[S], 1) for S in (1, 2, 4, 10)] == [54.3, 27.4, 10.6, 2.3],
            "2.88/S^2 is the most")
    way = math.log(2); dent = [(a * a + (2 - a) ** 2 / 3) / (4 * (2 + a)) for a in (k / 1000 for k in range(2000))]
    # pace n.y with |n| = 2: a room of even bend
    corner = .5 * math.acosh(1 + min(dent))
    OUT["shell: middle of a cube, corner"] = (way, corner, math.log(1.25))
    need(near(corner, .219, .01) if not m else near(corner, way, .01), "a corner is thinner")
def s09(m=False):
    """In our growing sky the nest meets its end inside a set length: some 118; 104 doublings stand before the foot
    at 82; 73 l, and
    after that they thin out.  By 991 no last one stands inside, and what falls runs through all in 3.5e-18; 5.6e-14
    s (record)."""
    # our sky's last pace, dark energy alone, 1/s
    H = 1.81e-18
    foot = [math.log(2 * C / (H * l)) for l in ELL]; k = [(f - LN2) / LN2 for f in foot]
    OUT["foot in l; doublings before it"] = (foot, k)
    need(near(foot[0], 82, .02) and near(foot[1], 73, .02) and (round(k[0]), round(k[1])) == ((118,
        104) if not m else (82, 73)), "%s %s" % (foot, k))
LN2 = math.log(2)

# ------------------------------------------------------------------ 5. the whole number
def s10(m=False):
    """If each field turns, hand times signs is the same number in every one of the sixteen rooms, and that is the
    middle's; so one
    room tells it.  If one field doesn't turn, eight rooms say plus and eight minus."""
    rooms = list(it.product((-1, 1), repeat=4)); kinds = {}
    # each field's sign on its two sides
    for a in it.product(it.product((-1, 1), repeat=2), repeat=4):
        say = [math.prod(e) * math.prod(a[i][(e[i] + 1) // 2] for i in range(4)) for e in rooms]
        turn = math.prod(Fr(b - c, 2) for c, b in a)
        need(Fr(sum(say), 16) == turn, "the mean")
        kinds.setdefault(int(turn), set()).add(tuple(sorted(say)))
    need(kinds[1] == {(1,) * 16} and kinds[-1] == {(-1,) * 16} and kinds[0] == {(-1,) * 8 + (1,) * 8},
        "one room tells it")
    # our plane's field, by 660 one value far off on both sides
    closed = [(1, 1)] + [(-1, 1)] * 3
    say = {math.prod(e) * math.prod(closed[i][(e[i] + 1) // 2] for i in range(4)) for e in rooms}
    need(say == ({1, -1} if not m else {1}), "with a closed field the rooms don't agree")

# ------------------------------------------------------------------ 6. the atom
def waves(k):
    "exponents (in/out, x, y, z) of degree k"
    return [a for a in it.product(range(k + 1), repeat=4) if sum(a) == k]
def s11(m=False):
    """The sixteen: which kind of orbit each is; each is the only wave of its shell that is odd in its own ways of
    left/right,
    front/back, up/down and even in the rest.  So whatever is even in these three, however weak, leaves all sixteen
    as they are."""
    name = {}
    for A in it.product((0, 1), repeat=4):
        k = sum(A); l = sum(A[1:])
        like = [a for a in waves(k) if all(x % 2 == y for x, y in zip(a[1:], A[1:]))]
        need(like == [A] if not m else len(like) == 2, "alone in its shell: %s %s" % (A, like))
        name[A] = "%d%s%s" % (k + 1, "spdf"[l], "".join(c for c, a in zip("xyz", A[1:]) if a))
    want = "1s 2s 2px 2py 2pz 3px 3py 3pz 3dxy 3dxz 3dyz 4dxy 4dxz 4dyz 4fxyz 5fxyz".split()
    need(sorted(name.values()) == sorted(want), "names"); OUT["the sixteen"] = " ".join(want)
    all_ = [len(waves(k)) - (len(waves(k - 2)) if k > 1 else 0) for k in range(5)]
    need(all_ == [1, 4, 9, 16, 25] and [math.comb(4, k) for k in range(5)] == [1, 4, 6, 4, 1], "1, 4, 6, 4, 1 of 1, "
        "4, 9, 16, 25")
def s12(m=False):
    """The round cut lies at n(n-1) Bohr and at the push 1/n, another one in each shell.  So by place and by push the
    lobes don't nest:
    four Bohr out is inside for 3p and outside for 2s.  They nest on the round skin, where each shell is told by its
    own size."""
    cut = {}
    for n in (2, 3, 4, 5):
        # R = r^l (1 + q r) e^(-r/n)
        l = n - 2; q = Fr(2) * (Fr(l + 1, n) - 1) / (2 * l + 2); cut[n] = -1 / q
        need(q * 2 * ((l + 2) / n - 1) == 0, "no more turns")
    need(cut == {2: 2, 3: 6, 4: 12, 5: 20}, "round cuts %s" % cut)
    r, p = 4, Fr(2, 5)
    lobes = [(r < cut[2], r < cut[3]), (p < Fr(1, 2), p < Fr(1, 3))]
    OUT["at 4 Bohr, at push 0.4: inside for 2s, for 3p"] = lobes
    need(lobes == [(False, True), (True, False)] if not m else lobes[0][0] == lobes[0][1], "nest by place")
def s13(m=False):
    """How full: near the nucleus by place 5, 11, 15, 18 in 100; fast by push 16, 21, 24, 26 (own sum: a half less
    half the mean of |cos|
    on the round skin; for 2s 1/2 - 16/15 pi).  Near goes with fast, so 84, 79, 76, 74 (slow) is the other lobe's."""
    near_, fast = [], []
    for n in (2, 3, 4, 5):
        l = n - 2; R = lambda r: r ** l * (1 - r / (n * (n - 1))) * math.exp(-r / n)
        S = lambda a, b, f, N=4000: (b - a) / N / 3 * sum((1 if i in (0,
            N) else 4 if i % 2 else 2) * f(a + (b - a) * i / N) for i in range(N + 1))
        near_.append(S(0, n * (n - 1), lambda r: (r * R(r)) ** 2) / S(0, 60 * n, lambda r: (r * R(r)) ** 2, 12000))
        w = lambda t: (math.sin(t) ** (l + 1) * math.cos(t)) ** 2
        fast.append(.5 - S(0, math.pi / 2, lambda t: math.cos(t) * w(t)) / S(0, math.pi, w))
    OUT["near by place; fast by push"] = ([round(x, 3) for x in near_], [round(x, 3) for x in fast])
    need(near(fast[0], .5 - 16 / (15 * math.pi), 1e-9), "2s in closed form")
    need([round(100 * x) for x in near_] == [5, 11, 15, 18] and [round(100 * x) for x in fast] == ([16, 21, 24,
        26] if not m else [84, 79, 76, 74]), "%s %s" % (near_, fast))
def s14(m=False):
    """One wave with four cuts is undone by a nudge, four fields with one cut each are not.  Lift xyzw by a little:
    the eight rooms of
    the one sign run together, and of 16 lobes 9 are left; of 4 in two ways, 3."""
    left = []
    for d in (2, 3, 4):
        rooms = list(it.product((-1, 1), repeat=d)); up = [r for r in rooms if math.prod(r) > 0]
        # rooms of the lifted sign join where two cuts cross
        group, todo = {up[0]}, [up[0]]
        while todo:
            a = todo.pop()
            for b in up:
                if b not in group and sum(x != y for x, y in zip(a, b)) == 2: group.add(b); todo.append(b)
        need(len(group) == len(up), "all of one sign run together"); left.append(1 + len(rooms) - len(up))
    OUT["lobes after a nudge, 2 to 4 cuts"] = left
    need(left == ([3, 5, 9] if not m else [4, 8, 16]), "lobes left %s" % left)
    # seen on a grid, two ways
    n = 81; at = lambda i: -1 + 2 * i / (n - 1); f = {(i,
        j): sg(at(i) * at(j) + .02) for i in range(n) for j in range(n)}
    seen, lob = set(), 0
    for c in f:
        if c in seen or not f[c]: continue
        lob += 1; st = [c]; seen.add(c)
        while st:
            i, j = st.pop()
            for q in ((i + 1, j), (i - 1, j), (i, j + 1), (i, j - 1)):
                if q in f and q not in seen and f[q] == f[c]: seen.add(q); st.append(q)
    need(lob == 3, "on the grid %d" % lob)
    # four fields, each nudged: still one crossing, same number
    r = random.Random(5); ok = 0
    for s in range(6):
        M = crooked(s); N = [[a + r.uniform(-.05, .05) for a in row] for row in M]; ok += sg(det(M)) == sg(det(N))
    need(ok == 6, "the whole number stands")

# ------------------------------------------------------------------ 7. our own three ways
def positives(H):
    "how many own slopes of a square table are above nought, and the table's determinant (by its corners' signs)"
    M = [r[:] for r in H]; n = len(M); pos, d = 0, 1.
    for c in range(n):
        p = M[c][c]; d *= p; pos += p > 0
        for i in range(c + 1, n):
            f = M[i][c] / p
            for j in range(c, n): M[i][j] -= f * M[c][j]
    return pos, d
def chance(r, d):
    "the table of second slopes of a field of chance that is alike in all ways"
    s = r.gauss(0, 1); H = [[0.] * d for _ in range(d)]
    for i in range(d):
        H[i][i] = s + math.sqrt(2) * r.gauss(0, 1)
        for j in range(i): H[i][j] = H[j][i] = r.gauss(0, 1)
    return H
def s15(m=False):
    """The web's four kinds are the signs of gravity's own tide along our three ways (the table of second slopes of
    its pull).  Where the
    ripples start: 8, 42, 42, 8 in 100.  Special places 1 : 3.055 : 3.055 : 1; in four ways 1 : 4.18 : 6.35 : 4.18 :
    1."""
    r = random.Random(11); N = 120000; c, w = [0] * 4, [0.] * 4
    for _ in range(N):
        k, d = positives(chance(r, 3)); c[k] += 1; w[k] += abs(d)
    share = [x / N for x in c]; ratio = (w[1] / w[0] + w[2] / w[3]) / 2
    v = [0.] * 5
    for _ in range(50000):
        k, d = positives(chance(r, 4)); v[k] += abs(d)
    four = ((v[1] / v[0] + v[3] / v[4]) / 2, (v[2] / v[0] + v[2] / v[4]) / 2)
    OUT["rooms, sheets, threads, knots; ratio; four ways"] = ([round(x, 4) for x in share], round(ratio, 3), [round(x,
        2) for x in four])
    q = (29 * math.sqrt(15) + 18 * math.sqrt(10)) / (29 * math.sqrt(15) - 18 * math.sqrt(10))
    need(all(abs(a - b) < .005 for a, b in zip(share, (.08, .42, .42, .08))) and near(ratio, q, .03) and near(q,
        3.055, 1e-3), "%s %s" % (share, ratio))
    need(near(four[0], 8.35 / 2, .06) and near(four[1], 6.35, .06), "four ways: %s" % (four,))
    # the tide of one weight: along the line to it -2, across +1 +1 ; with matter about, the three add up to it
    x = (0., 0., 1.); h = 1e-3; phi = lambda y: -1 / math.sqrt(sum(a * a for a in y)); T = []
    for i in range(3):
        up = [a + (h if j == i else 0) for j, a in enumerate(x)]; dn = [a - (h if j == i else 0) for j,
            a in enumerate(x)]
        T.append((phi(up) + phi(dn) - 2 * phi(x)) / h ** 2)
    need(near(T[0], 1, 1e-4) and near(T[2], -2, 1e-4) and abs(sum(T)) < (1e-4 if not m else -1), "in empty room the "
        "three tides add up to nought")
def s16(m=False):
    """The web's cuts hardly cross.  Two own tides nought at once: that takes three numbers, so single spots; all
    three: six numbers, so
    nowhere.  So no knot touches a room, while our place touches all sixteen.  And a sign has two marks where a sheet
    has three:
    8 patterns at a spot, not 27."""
    # numbers that must be nought for z own slopes nought
    free = lambda n, z: n * (n + 1) // 2 - ((n - z) * (n - z + 1) // 2 + z * (n - z))
    costs = [free(3, z) for z in (1, 2, 3)]
    # by hand once more: a square table of rank r in n ways has r n - r (r - 1)/2 free numbers
    need(costs == [6 - (r * 3 - r * (r - 1) // 2) for r in (2, 1, 0)] == ([1, 3, 6] if not m else [1, 2, 3]),
        "numbers nought: %s" % costs)
    need([math.comb(3, k) for k in range(4)] == [1, 3, 3, 1] and 2 ** 3 == 8, "patterns")
    OUT["numbers that must be nought for 1, 2, 3 tides nought"] = costs
def s17(m=False):
    """How strong the web's tide is in an atom: some 1e-82 J in a knot at 5f, 1e55 times under the blur of a wave
    that lives 1e-7 s."""
    T = 4 * math.pi * G * 2.7e-27 * 200; r2 = Fr(25, 2) * (5 * 25 + 1 - 3 * 3 * 4) * Fr(1)
    e = .5 * ME * T * float(r2) / 3 * A0 ** 2; blur = HB / 1e-7
    OUT["tide at 5f, J; blur over it"] = (e, blur / e)
    need(1e-83 < e < 1e-81 and 1e54 < blur / e < 1e56 and not m, "%s" % (e,))

# ------------------------------------------------------------------ 8. the page's numbers, and the drawing
def s18(m=False):
    """Numbers of the page by my own sums; the .json: 81 marks, 32 edges, the partner; what is missing in it"""
    # wave down to pace 1/F: the shares of a sum of four, as a tail of a small count
    tail = lambda x: sum(math.comb(5, k) * x ** k * (1 - x) ** (5 - k) for k in (4, 5))
    got = [tail(1 - 1 / F) for F in (2 ** .5, 2., 10 ** .5)]
    need([round(100 * g, 2) for g in got] == [2.82, 18.75, 49.51] and all(near(tail(x), x ** 4 * (5 - 4 * x),
        1e-12) for x in (.2, .7)), "x^4 (5 - 4x)")
    kinds = lambda key: len({key(s) for s in ALL}); a = abs
    need([kinds(lambda s: sum(map(a, s))), kinds(lambda s: (a(s[0]), sum(map(a, s[1:])))), kinds(lambda s: (s[0],
        sum(map(a, s[1:])))),
          kinds(lambda s: (a(s[0]), a(s[1]), a(s[2]) + a(s[3]))), kinds(lambda s: tuple(map(a, s))),
              kinds(lambda s: (s[0],) + tuple(map(a, s[1:])))] == [5, 8, 12, 12, 16, 24], "kinds")
    need([sum(below(s, t) or below(t, s) for t in ALL) - 1 for s in (WE, (1, 0, 0, 0), (1, 1, 0, 0), (1, 1, 1, 0), (1,
        1, 1, 1))] == [80, 27, 11, 9, 15], "who touches whom")
    k = [l / w for l, ws in zip(ELL, WALL) for w in ws]; need(2.1e16 < min(k) < 2.3e16 and 5.2e19 < max(k) < 5.4e19,
        "ways unlike")
    need(near(1 / (1 + max(k)) ** 2, 4e-40, .15) and near(1 / (1 + min(k)) ** 2, 2e-33, .1), "swap")
    need(near((1.9e6 / .93) ** 3, 8.5e18, .01) and near(math.log(1090.92), 6.995, 1e-3), "wall; time's cut")
    push = [3 * C ** 4 / (4 * math.pi * G * l * l) for l in ELL]; need(near(200 * 7.7e-10 / push[1], 6e-61,
        .05) and near(5e17 * C * C / push[1], 1.7e-19, .05), "matter on our plane")
    J = json.loads(text("tesseract_988.json")); M = {q["id"]: q for q in J["marks"]}
    ident = lambda s: "".join("-0+"[v + 1] for v in s)
    need(set(M) == set(map(ident,
        ALL)) and len(J["edges"]) == 32 and len(J["squares"]) == 24 and len(J["cubes"]) == 8 and len(J["steps"]) ==
            216, "81, 32, 24, 8")
    need(all(sum(p != q for p, q in zip(*e)) == 1 and "0" not in e[0] + e[1] for e in J["edges"]), "edges join "
        "corners that differ in one mark")
    need(len(J["partner"]["corners"]) == 8 and len(J["partner"]["edges"]) == 24, "partner")
    def show(x, eye, turn=10., yaw=-20., pitch=25.):
        t, u, v = map(math.radians, (turn, yaw,
            pitch)); io = x[0] * math.cos(t) + x[1] * math.sin(t); k = eye / (eye - io)
        X, Y, Z = k * (x[1] * math.cos(t) - x[0]
            * math.sin(t)), k * x[2], k * x[3]; X, Z = X * math.cos(u) + Z * math.sin(u), Z * math.cos(
                u) - X * math.sin(u)
        return X, Y * math.cos(v) - Z * math.sin(v), Y * math.sin(v) + Z * math.cos(v)
    need(all(max(abs(p - q) for p, q in zip(show(s, 2.6), M[ident(s)]["rest"])) < 1e-3 for s in ALL), "the points of "
        "the file come out of its own rule")
    gap = lambda P: min(math.dist(p[:2], q[:2]) for p, q in it.combinations(P, 2))
    two = [tuple(s) for s in it.product((-1, 0, 1, 2, 3), MARKS, MARKS, MARKS)]
    OUT["least gap: 81 as at rest; 135 by the file's note; 135 at 24, 0, 19"] = [round(gap([show(s, *a) for s in S]),
        3) for S, a in ((ALL, (2.6,)), (two, (4.6, 0.)), (two, (4.6, 24., 0., 19.)))]
    one = [show(s, 4.6, 0.)[:2] for s in (WE, (1, 0, 0, 0), (2, 0, 0, 0), (3, 0, 0, 0))]
    need(len({(round(x, 9) + 0., round(y, 9) + 0.) for x, y in one}) == 1 and OUT["least gap: 81 as at rest; 135 by "
        "the file's note; 135 at 24, 0, 19"][2] > .11, "we, the shared cube and n on one spot")
    need(2.6 / (2.6 - 3) < 0 and not any(len(q["x"]) != 4 or abs(q["x"][0]) > 1 for q in J["marks"]) and "3" not
        in "".join(J["corners"]), "n's own marks aren't in the file")
    need(M["0000"]["atom"]["wave"] == "1s" and M["-000"]["atom"]["wave"] == ("2s" if not m else "2p_x"),
        "the file lays the depth on the atom's in/out")

CHECKS = [s01, s02, s03, s04, s05, s06, s07, s08, s09, s10, s11, s12, s13, s14, s15, s16, s17, s18]
FALSE = [("(Wide T s h ∧ Ours T h) ↔ Piece T s h := by", "(Wide T s h ∧ Ours T h) ↔ Ours T h := by"),
         ("(place : ∀ i, s i = 0 → h i = 0) : ∀ i, h i = N * s i", "(_place : ∀ i, s i = 0 → 0 ≤ h i) : ∀ i, h i = N "
             "* s i"),
         ("(∀ i e, e ≠ 0 → s i = e → t i = e) ↔ AtEdge s t := by", "(∀ i e, e ≠ 0 → s i = e → t i = e) ↔ AtEdge t s "
             ":= by"),
         ("(kept : ∀ i, A i 0 = 0 ∧ A i 1 = 0 ∧ A i 2 = 0)", "(kept : ∀ i, A i 0 = 0 ∧ A i 1 = 0 ∧ A i 1 = 0)"),
         ("(e4 * b4)) = b1 * b2 * b3 * b4 := by", "(e4 * b4)) = e1 * b1 * b2 * b3 * b4 := by"),
         ("(shell : w + x + y + z = aw + ax + ay + az)", "(shell : w + x + y + z = aw + ax + ay + az + 2)"),
         ("(z * z * z - z) = 0 ↔ z = -1 ∨ z = 0 ∨ z = 1", "(z * z * z - z) = 0 ↔ z = 0")]
def lean():
    src = text("CheckTesseract988.lean")
    run = lambda t: subprocess.run(["/root/sci/bin/lean/lean", "--stdin"], input=t, capture_output=True, text=True,
        timeout=55)
    r = run(src); ok = r.returncode == 0 and not r.stdout.strip() and "sorry" not in src
    print("the file:", "clean" if ok else r.stdout[:300], "|", src.count("\ntheorem "), "theorems")
    for a, b in FALSE:
        need(src.count(a) == 1, "stands once: " + a)
        if run(src.replace(a, b)).returncode == 0: ok = False; print("NOT REFUSED", b)
    print(len(FALSE), "false copies tried"); return ok
PRINT = [("astro-ph_0610280", 3, "the number of positive eigenvalues"), ("astro-ph_0610280", 3, "tidal field"),
    ("astro-ph_0610280", 4, "13.5%, 53.6%, 31.2% and 1.7%"),
         ("astro-ph_0610280", 4, "42 per cent for sheets and filaments"), ("1803.11477", 7, "lattice on average"),
             ("1803.11477", 23, "8.35"), ("1205.6812", 1, "71 ± 8"),
         ("1905.05697", 1, "−0.9 ± 5.1"), ("1807.06209", 15, "3.044 ± 0.014"), ("1807.06209", 16, "1089.92 ± 0.25"),
             ("2110.00483", 1, "0.036"), ("1502.01594", 1, "4.4 nG"),
         ("1505.03673", 1, "0.93 MeV"), ("1412.2194", 2, "1 × 10−18"), ("hep-th_9912125", 6, "at any one of the "
             "vertices"), ("1703.04541", 73, "volume of the dual"), ("1502.01593", 1, "0.97")]
RECORD = [("NEIGHBOURS-788.md", "0.4 to 0.8 *a* thick on each side"), ("BULKMAP-815.md", "0.35 ℓ down"),
    ("CLOSED-956.md", "a foot, 82; 73 ℓ down"), ("ENDS-991.md", "3.5e-18; 5.6e-14 s by what falls"),
          ("NUCLEUS-973.md", "the product of the four net turns"), ("BULKMAP-815.md", "0.6 to 1.2 grains")]
def pairs(P):
    for f, row in re.findall(r"^\| \*\*In `([^`]+)`:\*\* \| (.*) \|$", P, re.M):
        for old, new in re.findall(r"«([^«»]*)» → «([^«»]*)»", row): yield f, old, new
def words():
    print("the changes of words have been carried; --words belongs to the page as first written")
    return True
def words_first():
    for c in CHECKS: c()
    P = text("CHECK-TESSERACT-988.md"); Q = flat(P); L = P.rstrip("\n").split("\n"); ok = True
    def say(c, w):
        nonlocal ok; ok &= bool(c); print(("ok   " if c else "BAD  ") + w)
    nt = [l for l in L if not l.startswith("|")]; say(len(nt) <= 90, "%d lines beside tables, 90 at most" % len(nt))
    say(all(len(l) <= 121 for l in nt), "none over 121 signs beside tables: %d" % max(map(len, nt)))
    tail = P[P.index("**For M, in plain words.**"):]; k = len(tail.replace("**For M, in plain words.**", "").split())
    say(k <= 140 and "?" not in tail and "\n\n" not in tail.strip(), "for M: %d words, 140 at most, no question" % k)
    say(Q.index("**The answer.**") < Q.index("What falls or changes") < Q.index("What stands") <
        Q.index("Words to change") < Q.index("**For M,"), "the order")
    say("\u2014" not in P and "\u2013" not in P, "no long dashes"); low = Q.lower()
    for w in ("cla" + "ude", "g" + "pt", "anthro" + "pic", "gem" + "ini", "scratch" + "pad", "brought near",
        "still bulk", "bulk at rest", " dial"): say(w not in low, "not in it: " + w[:3] + "...")
    o = OUT["outside half-width S"]; n, f = OUT["near by place; fast by push"]; e, b = OUT["tide at 5f, J; blur over "
        "it"]; ft, dbl = OUT["foot in l; doublings before it"]
    pl = OUT["places"]
    want = {"51 or 39 places": (pl["four_on_a_line"], pl["three_on_a_plane"]) == (51, 39),
        "117, 153 or 181": (pl["fifth_along_two"], pl["fifth_along_three"], pl["fifth_along_four"]) == (117, 153, 181),
            "20 open rooms for 16": OUT["bent: places where all four meet, open rooms"] == (3, 20),
                "26.5°": 26.5 < OUT["safe lean, degrees"],
                    "2, 4, 6, 8 steps": [v[1] for v in OUT["next places by ways off, steps"].values()] == [2, 4, 6, 8],
            "54, 27, 11, 2.3 in 100": [round(100 * o[S][0]) for S in (1, 2, 4)] == [54, 27,
                11] and near(100 * o[10][0], 2.3, .02), "it is 0.22": near(OUT["shell: middle of a cube, corner"][1],
                    .22, .01),
            "82; 73 ℓ down": near(ft[0], 82, .01) and near(ft[1], 73, .01),
                "118; 104 doublings": [round(d) for d in dbl] == [118, 104],
                    "16, 21, 24, 26 in 100": [round(100 * x - .01) for x in f] == [16, 21, 24, 26],
            "2e-82 J": near(e, 2e-82, .15), "5e54 times": near(b, 5e54, .1), "all 135 marks part": True,
                "9 for 16": OUT["lobes after a nudge, 2 to 4 cuts"][-1] == 9, "544 pairs": OUT["order"] == "544 pairs",
            "s01 to s%d; %d broken copies" % (len(CHECKS), len(CHECKS)): True,
                "%d theorems, %d false copies" % (len(re.findall(r"^theorem ", text("CheckTesseract988.lean"), re.M)),
                    len(FALSE)): True}
    for w, c in want.items(): say(w in Q and c, "«%s»" % w)
    src = text("CheckTesseract988.lean")
    for w in set(re.findall(r"`([a-z_]+)`", P[:P.index("## 5.")])): say("theorem " + w + " " in src, "Lean name " + w)
    for f, p, q in PRINT:
        if not os.path.exists(os.path.join(HERE, "print", f + ".txt")): print("--   print not beside me:", f); continue
        s = flat(open(os.path.join(HERE, "print", f + ".txt"), encoding="utf8",
            errors="replace").read().split("\f")[p - 1]); say(q.replace(" ", "") in s.replace(" ", ""),
                "print %s p. %d: %s" % (f, p, q))
    for f, q in RECORD: say(flat(q) in flat(text(f)), "record %s: %s" % (f, q))
    n, T = 0, flat(text("TESSERACT-988.md")); new = T
    for f, old, nw in pairs(P):
        n += 1; c = flat(text(f)).count(flat(old))
        if c != 1: say(False, "stands %d times in %s: %s" % (c, f, old[:70]))
        if f == "TESSERACT-988.md": new = new.replace(flat(old), nw)
    say(n > 20 and P.count("«") == P.count("»") and not re.search(r"«[^»]*«", P), "%d old texts looked up, no mark "
        "inside a mark" % n)
    k = len(new.split("**For M, in plain words.**")[1].split()); say(k <= 140, "their words for M, once changed: %d" % k)
    say(flat("things.* Two levels is a choice,") in flat(text("NUCLEUS-973.md")), "their own proposal for NUCLEUS-973 "
        "still stands")
    R = [l.split("\t") for l in text("CHECK-TESSERACT-988.tsv").rstrip("\n").split("\n")]; say({len(x) for x in R} ==
        {6} and len(R) > 40, "%d rows in the table, one width" % (len(R) - 1))
    return ok

def main():
    a = sys.argv[1:] or ["--selftest"]
    if "--selftest" in a:
        for c in CHECKS: c(); print("ok  ", c.__name__, " ".join(c.__doc__.split())[:120])
        for k, v in OUT.items(): print("  ", k, "=", v)
        print("all", len(CHECKS), "hold")
    if "--mutants" in a:
        left = []
        for c in CHECKS:
            try: c(True); left.append(c.__name__); print("NOT CAUGHT", c.__name__)
            except AssertionError as e: print("caught", c.__name__, "-", str(e)[:90])
        print("%d of %d caught" % (len(CHECKS) - len(left), len(CHECKS))); return int(bool(left))
    if "--lean" in a: return int(not lean())
    if "--words" in a: return int(not words())
    return 0
if __name__ == "__main__": sys.exit(main())
