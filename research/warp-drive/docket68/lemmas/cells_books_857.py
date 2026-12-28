#!/usr/bin/env python3
"""cells_books_857.py -- the 36 cells of the wall table, worked out anew, and set beside gravity's 36 parts.

Item 857, brief 36-B.  Own code; nothing is imported from the record.  Stdlib only.
    python3 cells_books_857.py             the report
    python3 cells_books_857.py --selftest  every check
    python3 cells_books_857.py --mutants   broken copies, each must fail at least one check
    python3 cells_books_857.py --tsv FILE  all 36 cells, one a row
"""
import itertools, os, subprocess, sys

SYM = """H He Li Be B C N O F Ne Na Mg Al Si P S Cl Ar K Ca Sc Ti V Cr Mn Fe Co Ni Cu Zn Ga Ge As Se Br Kr Rb Sr Y Zr Nb Mo
Tc Ru Rh Pd Ag Cd In Sn Sb Te I Xe Cs Ba La Ce Pr Nd Pm Sm Eu Gd Tb Dy Ho Er Tm Yb Lu Hf Ta W Re Os Ir Pt Au Hg Tl Pb Bi Po
At Rn Fr Ra Ac Th Pa U Np Pu Am Cm Bk Cf Es Fm Md No Lr Rf Db Sg Bh Hs Mt Ds Rg Cn Nh Fl Mc Lv Ts Og""".split()
L = "spdfgh"
cap = lambda l: 2 * (2 * l + 1)                                       # seats of a subshell (Pauli)
allowed = lambda n, l: l <= n - 1                                     # the law that shuts cells


# ---------------------------------------------------------------- the elements, by the n + l rule
def fill(zmax):
    """(Z, n, l, k) in the order n + l, then n."""
    order = sorted(((n, l) for n in range(1, 10) for l in range(0, n)), key=lambda s: (s[0] + s[1], s[0]))
    out, z = [], 0
    for n, l in order:
        for k in range(1, cap(l) + 1):
            z += 1
            if z > zmax:
                return out
            out.append((z, n, l, k))
    return out


def period(n, l):
    """The row in which the wall table draws subshell (n, l)."""
    return n if l <= 1 else n + l - 1


def group(n, l, k, helium=18):
    if (n, l, k) == (1, 0, 2):
        return helium
    return {0: k, 2: 2 + k, 1: 12 + k}[l]


def wall(helium=18):
    """The table on the wall: 18 columns, the f-block set aside."""
    return {(period(n, l), group(n, l, k, helium)) for z, n, l, k in fill(118) if l != 3}


def wide():
    """32 columns, the f-block in line."""
    c = set()
    for z, n, l, k in fill(118):
        g = 32 if (n, l, k) == (1, 0, 2) else {0: k, 3: 2 + k, 2: 16 + k, 1: 26 + k}[l]
        c.add((period(n, l), g))
    return c


def janet(end="s"):
    """The left-step table: row n + l; columns counted from the s end, or from the f end."""
    c = set()
    for z, n, l, k in fill(120):
        pos = {0: 0, 1: 2, 2: 8, 3: 18}[l] + k
        c.add((n + l, pos if end == "s" else 33 - pos))
    return c


# ---------------------------------------------------------------- the book's operator (main volume, 6.1)
def R(X):
    """All x whose every coordinate lies under the envelopes that X itself shows."""
    X = set(X)
    d = len(next(iter(X)))
    vals = [sorted({x[i] for x in X}) for i in range(d)]
    env = {}
    for i in range(d):
        for j in range(d):
            if i != j:
                env[i, j] = {v: max(x[i] for x in X if x[j] <= v) for v in vals[j]}
    return {x for x in itertools.product(*vals) if all(x[i] <= env[i, j][x[j]] for i, j in env)}


E = lambda X: len(R(X)) - len(set(X))


def closed_under(X, op):
    X = set(X)
    while True:
        new = {tuple(map(op, a, b)) for a in X for b in X} - X
        if not new:
            return X
        X |= new


# ---------------------------------------------------------------- the 36, one by one
LBL = lambda g: 0 if g <= 2 else 2 if g <= 12 else 1                  # block of a column


def missing(helium=18):
    X = wall(helium)
    rows = []
    for p, g in sorted(R(X) - X):
        l = LBL(g)
        k = g if l == 0 else g - 2 if l == 2 else g - 12
        n = p                                                         # the row's own shell, as the book reads it
        shut = not allowed(n, l)
        rows.append(dict(p=p, g=g, n=n, l=l, k=k, shut=shut, holder=None if shut else holder(n, l, k)))
    return rows


def holder(n, l, k):
    """The element that has this very seat (n, l, k) by the n + l rule, and where the wall draws it."""
    for z, a, b, c in fill(118):
        if (a, b, c) == (n, l, k):
            return SYM[z - 1], period(a, b), group(a, b, c)
    return None


def ml_ms(l, k):
    """Seat k by the usual order: first all spins up, from ml = +l down (a convention, not the books')."""
    m = 2 * l + 1
    return (l - (k - 1) % m, "+1/2" if k <= m else "-1/2")


# ---------------------------------------------------------------- the founding cube, 7 x 5 x 18 (Register 4, 10-12)
def cube_class(n, l, k):
    if l >= n:
        return "void"
    if k > cap(l):
        return "reactive"
    return "occupied" if (n, l, k) in {(a, b, c) for _, a, b, c in fill(118)} else "reserved"


def census():
    occ = {(a, b, c) for _, a, b, c in fill(118)}
    out = dict(void=0, reactive=0, reserved=0, occupied=0)
    for n in range(1, 8):
        for l in range(5):
            for k in range(1, 19):
                t = "void" if l >= n else "reactive" if k > cap(l) else "occupied" if (n, l, k) in occ else "reserved"
                out[t] += 1
    return out


# ---------------------------------------------------------------- the family: widest row 2 N^2
def family_E(N, helium_far=True):
    """Rows 2, 8, 8, 18, 18, ..., 2N^2, 2N^2; each row pushed to both walls; helium at the far wall or beside hydrogen."""
    W = 2 * N * N
    rows = [2] + [2 * m * m for m in range(2, N + 1) for _ in (0, 1)]
    X = set()
    for p, r in enumerate(rows, 1):
        if p == 1:
            X |= {(1, 1), (1, W if helium_far else 2)}
        else:
            X |= {(p, 1), (p, 2)} | {(p, W - i) for i in range(r - 2)}
    return E(X), rows, W


tri = lambda d: d * (d + 1) // 2


# ---------------------------------------------------------------- gravity's parts in 8 dimensions
OURS, DEPTH, WALLS = range(4), 4, (5, 6, 7)
PARTS = [(a, b) for a in range(8) for b in range(a, 8)]


def kind(p):
    a, b = p
    return "ours" if b < 4 else "mixed" if a < 4 else "outside"


def group96():
    """16 mirrors of the outside directions times 6 swaps of the three walls (COPIES-667, 1)."""
    for s in itertools.product((1, -1), repeat=4):
        for w in itertools.permutations(WALLS):
            yield {**{i: (i, 1) for i in OURS}, DEPTH: (DEPTH, s[0]), **{WALLS[i]: (w[i], s[i + 1]) for i in range(3)}}


def fixed_count(keep=lambda p: True):
    """How many independent combinations of the parts are left alone by all 96 (average of the traces)."""
    tot = n = 0
    for g in group96():
        n += 1
        for a, b in PARTS:
            if keep((a, b)):
                (x, s), (y, t) = g[a], g[b]
                if tuple(sorted((x, y))) == (a, b):
                    tot += s * t
    assert tot % n == 0
    return tot // n


def fixed_single():
    """Parts that no mirror turns round: what can be there at rest before the swaps are asked."""
    out = []
    for a, b in PARTS:
        if all(g[a][1] * g[b][1] == 1 for g in group96() if all(g[i][0] == i for i in range(8))):
            out.append((a, b))
    return out


def standing_E():
    """The index (A, B), A <= B, of the parts that may be there at rest; least and most E over all orders of the 8."""
    held = fixed_single()
    best, worst, zero = 10**9, -1, 0
    tot = 0
    for pos in itertools.combinations(range(8), 4):                   # where our four stand in the order
        rest = [i for i in range(8) if i not in pos]
        new = dict(zip(OURS, pos)) | dict(zip(range(4, 8), rest))
        X = {tuple(sorted((new[a], new[b]))) for a, b in held}
        e = E(X)
        tot += 1
        zero += e == 0
        best, worst = min(best, e), max(worst, e)
    first = {tuple(sorted(p)) for p in held}
    return dict(held=len(held), ours_first=E(first), least=best, most=worst, orders=tot, orders_closed=zero)


def turn_table():
    """Under a turn of space: the table's 36 seats (1p, 1d, 2d, 3d), as counts of l; two spins each."""
    out = {}
    for n, l in ((1, 1), (1, 2), (2, 2), (3, 2)):
        out[l] = out.get(l, 0) + 2
    return out


def turn_gravity():
    """Under a turn of our space: gravity's 36 parts.  Ours: 1 + 1 + 3 + 5; mixed: 4 x (1 + 3); outside: 10 x 1."""
    out = {0: 2, 1: 1, 2: 1}
    out[0] += 4 + 10
    out[1] += 4
    return out


def can_merge(pieces, targets):
    """Can the pieces be put together, whole, into the targets?"""
    pieces = sorted(pieces, reverse=True)

    def go(i, room):
        if i == len(pieces):
            return all(r == 0 for r in room)
        seen = set()
        for j, r in enumerate(room):
            if r >= pieces[i] and r not in seen:
                seen.add(r)
                if go(i + 1, room[:j] + (r - pieces[i],) + room[j + 1:]):
                    return True
        return False
    return sum(pieces) == sum(targets) and go(0, tuple(targets))


# ---------------------------------------------------------------- the bulk's own index
def bulk():
    three = (-1, 0, 1)
    regions = set(itertools.product(three, repeat=4))                 # this side, on it, that side: BULKMAP-815, 2
    one = {(0, 0, 0, 0)}
    two = one | {(1, 0, 0, 0)}                                        # and position n's plane
    nine = one | {tuple(s if i == j else 0 for j in range(4)) for i in range(4) for s in (-1, 1)}   # and the 8 next
    return dict(regions=(len(regions), E(regions)), ours=E(one), two=E(two), nine=(len(nine), E(nine)),
                crossings=len(regions), forced=len(regions) - len(nine), nine_set=nine)


# ---------------------------------------------------------------- checks
def checks():
    X, m = wall(), missing()
    book = {(1, g) for g in range(2, 18)} | {(p, g) for p in (2, 3) for g in range(3, 13)}
    ok = []
    add = lambda name, val: ok.append((name, bool(val)))
    add("c1 the wall holds 90, admits 126, E = 36", (len(X), len(R(X)), E(X)) == (90, 126, 36))
    add("c2 the 36 are the book's list", {(r["p"], r["g"]) for r in m} == book)
    by = {}
    for r in m:
        by[f"{r['n']}{L[r['l']]}"] = by.get(f"{r['n']}{L[r['l']]}", 0) + 1
    add("c3 1d 10, 1p 5, 1s 1, 2d 10, 3d 10", by == {"1d": 10, "1p": 5, "1s": 1, "2d": 10, "3d": 10})
    add("c4 25 shut, 11 not", (sum(r["shut"] for r in m), sum(not r["shut"] for r in m)) == (25, 11))
    H = wall(2)
    add("c5 helium at group 2: 20, all of them d", E(H) == 20 and all(3 <= g <= 12 for p, g in R(H) - H))
    add("c6 32 columns: 118 cells, E = 106", (len(wide()), E(wide())) == (118, 106))
    add("c7 left-step: 0 from the s end, 136 from the f end", (E(janet("s")), E(janet("f"))) == (0, 136))
    tight = {(p, i) for p in range(1, 8) for i, _ in enumerate(sorted(g for q, g in X if q == p), 1)}
    add("c8 the same rows pushed left: 0", len(tight) == 90 and E(tight) == 0)
    pl = {(period(n, l), l) for z, n, l, k in fill(118) if l != 3}
    add("c9 (row, l): 0; (row, group, l): 100", E(pl) == 0 and E({(p, g, LBL(g)) for p, g in X}) == 100)
    add("c10 joins ask for none, meets for all 36",
        len(closed_under(X, max)) == 90 and closed_under(X, min) == R(X))
    drop = {x: E(X - {x}) - 36 for x in X}
    add("c11 one element carries 16 of them: helium, and no other lowers E",
        drop[1, 18] == -16 and [x for x, v in drop.items() if v < 0] == [(1, 18)])
    add("c12 the 11 have their elements: Sc to Zn one row down, He at the far end",
        [r["holder"][0] for r in m if not r["shut"]] == ["He"] + SYM[20:30]
        and {r["holder"][1] for r in m if r["l"] == 2 and not r["shut"]} == {4})
    add("c13 the founding cube: 180, 240, 92, 118",
        census() == dict(void=180, reactive=240, reserved=92, occupied=118))
    cl = [cube_class(r["n"], r["l"], r["k"]) for r in m]
    add("c14 of the 36: 25 void, 11 occupied, none reserved",
        (cl.count("void"), cl.count("occupied"), cl.count("reserved")) == (25, 11, 0))
    seats = {s: cap(L.index(s[1])) for s in ("1p", "1d", "2d", "3d")}
    add("c15 by seats 26 + 10 = 36", sum(seats.values()) == 36 and sum(v for s, v in seats.items() if s != "3d") == 26)
    fam = [family_E(N)[0] for N in (1, 2, 3, 4, 5)]
    add("c16 the family of tables: 0, 6, 36, 106, 232", fam == [0, 6, 36, 106, 232])
    add("c17 of those only 6 and 36 are counts of gravity's parts", [e in {tri(d) for d in range(2, 40)} for e in fam]
        == [False, True, True, False, False] and 20 not in {tri(d) for d in range(40)})
    ends = {(row, max(g for q, g in X if q == row and g <= 2), min(g for q, g in X if q == row and g > 2))
            for row in (1, 2, 3)}
    add("c18 the three gaps stand at H|He, Be|B, Mg|Al", ends == {(1, 1, 18), (2, 2, 13), (3, 2, 13)})
    cube = {(n, l, k) for _, n, l, k in fill(118)}
    ask = R(cube) - cube
    add("c19 the founding cube asks for 38 others (6f, 7d, 7f), every one allowed and empty; only joins ask",
        len(ask) == 38 and {cube_class(*c) for c in ask} == {"reserved"} and closed_under(cube, min) == cube
        and closed_under(cube, max) == R(cube) and {c[:2] for c in ask} == {(6, 3), (7, 2), (7, 3)})
    old = {(n, l, k) for _, n, l, k in fill(86)}
    ask86 = R(old) - old
    add("c20 with the first 86 elements alone it asked for 38, and 24 of those have been found since",
        len(ask86) == 38 and len(ask86 & cube) == 24)
    add("c21 the wall's box is refused nothing: 126 = 90 + 36 + 0", len(R(X)) == 7 * 18)
    # gravity
    k = [kind(p) for p in PARTS]
    add("g1 36 parts: ours 10, mixed 16, outside 10",
        (len(PARTS), k.count("ours"), k.count("mixed"), k.count("outside")) == (36, 10, 16, 10))
    add("g2 the 96 leave 10 of ours and 2 more",
        (fixed_count(lambda p: kind(p) == "ours"), fixed_count(lambda p: kind(p) != "ours")) == (10, 2))
    rows = sorted(sum(r["p"] == p for r in m) for p in (1, 2, 3))
    add("g3 the table's rows are 16, 10, 10: the same three numbers",
        rows == sorted((k.count("ours"), k.count("mixed"), k.count("outside"))))
    shut_there = {p: (sum(r["shut"] for r in m if r["p"] == p), sum(not r["shut"] for r in m if r["p"] == p)) for p in (1, 2, 3)}
    nought_there = {t: (sum(kind(p) == t for p in PARTS) - fixed_count(lambda p, t=t: kind(p) == t),
                        fixed_count(lambda p, t=t: kind(p) == t)) for t in ("ours", "mixed", "outside")}
    agree = lambda o: sum(min(x, y) for p, t in o for x, y in zip(shut_there[p], nought_there[t]))
    add("g3b laid row on group, shut on nought: 33 of 36 agree, or 17 the other way",
        (agree([(1, "mixed"), (2, "outside"), (3, "ours")]), agree([(1, "mixed"), (2, "ours"), (3, "outside")])) == (33, 17))
    hits = []
    for N in range(2, 7):
        e, rs, W = family_E(N)
        hr = sorted(W - r for r in rs if W - r)
        for d in range(1, 12):
            for o in range(1, 12):
                if hr == sorted((tri(d), d * o, tri(o))):
                    hits.append((N, d, o))
    add("g4 in the two families they meet at one size only", hits == [(3, 4, 4)])
    pieces = [10, 12, 4, 1, 1, 2, 3, 3]                               # gravity's groups, swaps used
    add("g5 no whole-group map either way",
        not can_merge(pieces, (10, 10, 10, 5, 1)) and not can_merge((10, 10, 10, 5, 1), (10, 2, 24))
        and not can_merge(pieces, (10, 10, 10, 6)) and not can_merge((10, 10, 10, 6), (10, 2, 24)))
    add("g6 25 + 11 can't be made from 10, 2, 24, nor the other way",
        not can_merge((10, 2, 24), (25, 11)) and not can_merge((25, 11), (10, 2, 24)))
    a, b = turn_table(), turn_gravity()
    dim = lambda t: sum((2 * l + 1) * c for l, c in t.items())
    add("g7 both are 36 under turns, and nothing alike", dim(a) == dim(b) == 36
        and a == {1: 2, 2: 6} and b == {0: 16, 1: 5, 2: 1})
    s = standing_E()
    add("g8 14 parts may stand at rest; with ours together their index is closed",
        (s["held"], s["ours_first"], s["least"]) == (14, 0, 0))
    add("g9 drawn mixed it asks for parts that are nought", s["most"] > 0)
    add("g10 the triangle: subshells to shell D = parts in D dimensions, D = 2 to 12",
        all(sum(allowed(n, l) for n in range(1, D + 1) for l in range(0, D)) == tri(D) for D in range(2, 13)))
    B = bulk()
    add("b1 81 regions, all there, E = 0; ours alone 0; with position n's plane 0",
        B["regions"] == (81, 0) and B["ours"] == B["two"] == 0)
    add("b2 with the eight next places: 9 held, closure asks for 22, running sheets give 72", B["nine"] == (9, 22)
        and B["forced"] == 72)
    add("b3 those 22 are all among the 72", len(R(B["nine_set"]) - B["nine_set"]) == 22)
    return ok


def report():
    m = missing()
    print("the 36:", " ".join(f"({r['p']},{r['g']})" for r in m))
    print("family E for widest row 2N^2, N = 1..5:", [family_E(N)[0] for N in range(1, 6)],
          "| helium beside hydrogen:", [family_E(N, False)[0] for N in range(2, 6)])
    print("standing parts, E by the order of the eight directions:", standing_E())
    print("bulk:", {k: v for k, v in bulk().items() if k != "nine_set"})
    print("turns: table", turn_table(), "gravity", turn_gravity())
    filled = sum(1 for n in range(1, 9) for l in range(n) if n + l <= 8)
    print("subshells to shell 8:", tri(8), "| used by Janet's 120:", filled, "| free parts in D = 8:", 8 * 5 // 2)
    same = [D for D in range(4, 30) if sum(1 for n in range(1, D + 1) for l in range(n) if n + l <= D) == D * (D - 3) // 2]
    print("  the last two agree at D =", same)


SAYS = {
    "shut": "never an element: l <= n-1 forbids it (main 6.1.1; Register 448; Transitions 3.2); void in the founding cube"
            " (Register 10); 'impossible' (main 18.6.1)",
    "3d": "deferred: 3d fills after 4s (main 6.1.1; Register 448; Transitions 3.2; first read as '10 convention', chat"
          " transitions 390); its element is drawn one row down",
    "1s": "deferred: the slot helium leaves, l = 0 passes (Register 448, corrects 26 + 10); with helium here E = 20",
}


def tsv(path):
    head = "no period group block subshell n l seat_k ml ms verdict founding_cube element_of_this_seat drawn_at" \
           " gone_if_helium_at_group_2 passages".split()
    with open(path, "w") as f:
        f.write("\t".join(head) + "\n")
        keep = R(wall(2)) - wall(2)
        for i, r in enumerate(missing(), 1):
            ml, ms = ml_ms(r["l"], r["k"])
            h = r["holder"]
            f.write("\t".join(map(str, (i, r["p"], r["g"], L[r["l"]], f"{r['n']}{L[r['l']]}", r["n"], r["l"], r["k"], ml, ms,
                    "forbidden" if r["shut"] else "deferred", cube_class(r["n"], r["l"], r["k"]), h[0] if h else "none can",
                    f"period {h[1]}, group {h[2]}" if h else "-", "no" if (r["p"], r["g"]) in keep else "yes",
                    SAYS["shut" if r["shut"] else f"{r['n']}{L[r['l']]}"]))) + "\n")


MUTANTS = [
    ("allowed = lambda n, l: l <= n - 1", "allowed = lambda n, l: l <= n"),
    ("cap = lambda l: 2 * (2 * l + 1)", "cap = lambda l: 2 * l + 2"),
    ("return n if l <= 1 else n + l - 1", "return n"),
    ("def wall(helium=18):", "def wall(helium=2):"),
    ("if x[j] <= v) for v in vals[j]", "if x[j] >= v) for v in vals[j]"),
    ("E = lambda X: len(R(X)) - len(set(X))", "E = lambda X: len(R(X)) - len(set(X)) + 1"),
    ("key=lambda s: (s[0] + s[1], s[0])", "key=lambda s: (s[0], s[1])"),
    ("pos if end == \"s\" else 33 - pos", "33 - pos if end == \"s\" else pos"),
    ("LBL = lambda g: 0 if g <= 2 else 2 if g <= 12 else 1", "LBL = lambda g: 0 if g <= 2 else 2 if g <= 13 else 1"),
    ("n = p                 ", "n = p + 1             "),
    ("itertools.product((1, -1), repeat=4)", "itertools.product((1,), repeat=4)"),
    ("itertools.permutations(WALLS)", "[WALLS]"),
    ("return \"ours\" if b < 4", "return \"ours\" if b < 5"),
    ("out = {0: 2, 1: 1, 2: 1}", "out = {0: 1, 1: 2, 2: 1}"),
    ("rows = [2] + [2 * m * m for m in range(2, N + 1) for _ in (0, 1)]",
     "rows = [2] + [2 * m * m for m in range(2, N + 1)]"),
    ("for i in range(4) for s in (-1, 1)}", "for i in range(4) for s in (1,)}"),
    ("else \"mixed\" if a < 4", "else \"mixed\" if a < 3"),
    ("for i in range(d):\n        for j in range(d):\n            if i != j:", "for i in range(d):\n        for j in range(i):\n            if i != j:"),
    ("tri = lambda d: d * (d + 1) // 2", "tri = lambda d: d * (d - 1) // 2"),
    ("if l >= n:\n        return \"void\"", "if l > n:\n        return \"void\""),
]


def mutants():
    src = open(__file__).read()
    cut = src.index("\nMUTANTS = [")
    head, tail = src[:cut], src[cut:]
    here = os.path.dirname(os.path.abspath(__file__))
    caught = tried = 0
    for i, (a, b) in enumerate(MUTANTS, 1):
        assert a in head, a
        tried += 1
        p = os.path.join(here, f"_mut_{i}.py")
        open(p, "w").write(head.replace(a, b, 1) + tail)
        rc = subprocess.run([sys.executable, "-I", p, "--selftest"], capture_output=True, timeout=60).returncode
        os.unlink(p)
        caught += rc != 0
        print(f"mutant {i:2d} {'caught' if rc else 'MISSED'}: {b[:70]!r}")
    print(f"{caught} of {tried} caught")
    return caught == tried


if __name__ == "__main__":
    if "--selftest" in sys.argv:
        res = checks()
        for n, v in res:
            print("ok  " if v else "FAIL", n)
        print(sum(v for _, v in res), "of", len(res))
        sys.exit(not all(v for _, v in res))
    elif "--mutants" in sys.argv:
        sys.exit(not mutants())
    elif "--tsv" in sys.argv:
        tsv(sys.argv[sys.argv.index("--tsv") + 1])
    else:
        report()
