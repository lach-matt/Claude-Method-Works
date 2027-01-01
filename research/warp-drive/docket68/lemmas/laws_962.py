#!/usr/bin/env python3
"""laws_962.py -- the one table of the project's laws (items 962, 963): its form, the counts told in LAWS-962.md, the
register's
rows that hang on the heavy ones, M's words as quoted, the word list, and the few sums that the page rests on. Own
code, stdlib.
  --selftest   every check, each with its result        --mutants   a broken copy for every check; each must be caught
  --words      the word list held against the pages: how many old quotes stand, how many are carried already
Files: LAWS-962.md, LAWS-962.tsv, WORDS-962.tsv, PROPOSALS-962.tsv, beside this program or one folder up. The record:
docket68."""
import collections, math, os, re, sys
from lightline import unlit  # the line of item 1033 at the head of a page is not counted

HERE = os.path.dirname(os.path.abspath(__file__))
UP = [HERE, os.path.join(HERE, ".."), os.path.join(HERE, "data")]
D68 = os.path.join(HERE, "..")
HEAD = ["id", "law", "home page", "item", "whose", "grade", "picked for", "rival", "hangs on it", "cure", "where told "
    "wrongly", "source",
        "parts", "second reader", "register and maps, looked up"]
GRADES = ["B-hidden", "out of range", "can't tell", "B-told", "ruled", "sound"]
PARTS = dict(A=58, B=72, C=64, D=65, E=81, F=67)                          # rows of the six tables
HEAVY = 17                                                                # by weight; after them by grade
# the 103 rows that the six had as hidden or out of range (from their tables), and where one of a merged law differs
# from the rest
HID = {"A": "1-13", "B": "1-19", "C": "1-17", "D": "1-17", "E": "1-20", "F": "1-17"}
ONE = {"C13": "DROPPED", "C15": "DROPPED", "F15": "DROPPED", "F17": "DROPPED", "D11": "STANDS", "E17": "MENDED"}
SAID = {630: ["this sounds like a law of observation"], 653: ["I accept the law"], 676: ["the bulk is filled with "
    "this field"],
        641: ["pulls the whole of the bulk together"], 839: ["the primordial gravity constant we have so far"],
            656: ["both, they are the same"],
        684: ["i don't think so"], 686: ["Not yet"], 705: ["still to derive"], 328: ["confirmed"],
        755: ["to the README only and not the mouths or corridor"], 111: ["one energy read from two sides"],
            240: ["not equal to ours"],
        664: ["a weak/light field", "likely"], 667: ["we need to derive it"], 606: ["unphysical for any 4D object or "
            "smaller"],
        133: ["only one exact energy needed"], 432: ["It is the README itself"], 162: ["only the size that is needed"],
        163: ["All together, one whole"], 183: ["never violated as a pair"], 814: ["I suspect that this is true for "
            "all universes"],
        877: ["one pole shows every pole in a chain"]}


def find(name):
    return next((os.path.join(p, name) for p in UP if os.path.exists(os.path.join(p, name))), None)


def read(path):
    with open(path, encoding="utf-8") as f:
        return unlit(f.read())


def later(p, n):
    """words of 962 that item 968 changed again: WORDS-968.tsv has the newer ones"""
    q = os.path.join(D68, "WORDS-968.tsv")
    rows = [r.split("\t") for r in read(q).split("\n")] if os.path.exists(q) else []
    return any(r[0] == p and len(r) > 2 and flat(r[1]) in flat(n) for r in rows)


def flat(t):
    return " ".join(t.split())


def whole(p, t):
    """in a program a text may be cut into pieces: join them"""
    return t.replace('" "', "") if p.endswith(".py") else t


def load():
    s = dict(page=read(find("LAWS-962.md")),
        laws=[l.split("\t") for l in read(find("LAWS-962.tsv")).rstrip("\n").split("\n")],
             words=[l.split("\t") for l in read(find("WORDS-962.tsv")).rstrip("\n").split("\n")],
             ask=[l.split("\t") for l in read(find("PROPOSALS-962.tsv")).rstrip("\n").split("\n")], pages={},
                 cos=lambda u: math.cos(u) ** 2,
             charge=-2, thin=0.5)
    s["theorem"] = read(os.path.join(D68, "WARPTHEOREM.md")); s["said"] = read(os.path.join(D68,
        "M-RULINGS-2026-10-03.md"))
    for p in {w[0] for w in s["words"][1:] + s["ask"][1:]}:
        q = os.path.join(D68, p); s["pages"][p] = whole(p, flat(read(q))) if os.path.exists(q) else ""
    s["words"] = [[w[0], whole(w[0], w[1]), whole(w[0], w[2])] + w[3:] for w in s["words"]]
    return s


def register(s):
    t = s["theorem"].split("\n"); i = next(k for k,
        l in enumerate(t) if l.startswith("## The register as it stands")); rows = {}
    for l in t[i:]:
        if l.startswith("## Energy at both ends"):
            break
        m = re.match(r"\| ([A-Z]) \| (\S+) (.*?) \| ([^|]*) \| ([^|]*) \| (.*) \|\s*$", l)
        if m:
            rows[m.group(2)] = (m.group(4).strip(), [] if m.group(5).strip() == "--" else m.group(5).split())
    return rows


def under(rows, name):
    def anc(r, seen):
        for q in rows[r][1]:
            if q not in seen:
                seen.add(q); anc(q, seen)
        return seen
    return {r for r in rows if name in anc(r, set())}


def told(s, pat):
    m = re.search(pat, flat(s["page"])); return [int(x) for x in m.groups()] if m else None


def hidden():
    return ["%s%02d" % (k, i) for k, v in HID.items() for i in range(int(v.split("-")[0]), int(v.split("-")[1]) + 1)]


# ---- the checks
def c1(s):
    """the table's form: 15 columns, ids in order, known grades, worst first, no empty field"""
    L = s["laws"]; g = [r[5] for r in L[1:]]
    return (L[0] == HEAD and all(len(r) == 15 and all(r) for r in L) and [r[0] for r in L[1:]] == ["L%03d" % i for i
        in range(1, len(L))]
            and set(g) <= set(GRADES) and [GRADES.index(x) for x in g[HEAVY:]] == sorted(GRADES.index(x) for x
                in g[HEAVY:])
            and all(x in GRADES[:2] for x in g[:HEAVY]))


def c2(s):
    """every row of the six tables is in the one table, once"""
    c = collections.Counter(i for r in s["laws"][1:] for i in r[12].split())
    return c == collections.Counter("%s%02d" % (k, i) for k, n in PARTS.items() for i in range(1, n + 1))


def c3(s):
    """the counts told in the page: rows, laws, grades, verdicts, words, drawn"""
    L = s["laws"][1:]; g = collections.Counter(r[5] for r in L); v = {}
    for r in L:
        for i in r[12].split():
            v[i] = ONE.get(i, r[13].split(".")[0].split(":")[0].split()[0])
    k = collections.Counter(v[i] for i in hidden()); n = [g[x] for x in ("B-hidden", "out of range", "B-told",
        "ruled", "sound", "can't tell")]
    src = [sum(r[11].startswith("READ") for r in L), sum("READ" in r[11] and not r[11].startswith("READ") for r in L),
        sum("READ" not in r[11] for r in L)]
    return (told(s, r"found (\d+) laws hidden or used out of range\. (\d+) stand, (\d+) are mended, (\d+) fall")
            == [len(hidden()), k["STANDS"], k["MENDED"], k["DROPPED"]] and told(s,
                r"(\d+) rows are (\d+) laws") == [sum(PARTS.values()), len(L)]
            and told(s, r"\| laws \| (\d+) \| (\d+) \| (\d+) \| (\d+) \| (\d+) \| (\d+) \| (\d+) \|") == n + [len(L)]
            and told(s, r"(\d+) laws have one that was opened, (\d+) for a part, (\d+) none") == src
            and told(s,
                r"Of (\d+) laws (\d+) are sound, (\d+) are yours, (\d+) are ours and said so\. But (\d+)") == [len(L),
                    g["sound"], g["ruled"], g["B-told"], g["B-hidden"]]
            and told(s, r"All (\d+) old quotes") == [len(s["words"]) - 1] and told(s, r"`WORDS-962\.tsv`: (\d+) "
                r"changes") == [len(s["words"]) - 1])


def c4(s):
    """the register: 99 rows; 16 name the bounce, 39 carry it, and the page's table of section 1 has just those; 11
    and 22 for the field; 8 bare"""
    R = register(s); q, m = under(R, "QB"), under(R, "MB"); lab = {r for r in R if "qb" in R[r][0]}
    sec = s["page"].split("## 1.")[1].split("## 2.")[0]; named = set()
    for l in sec.split("\n"):
        if l.startswith("|") and "what they need" not in l:
            named |= {x for x in re.findall(r"[A-Z][A-Za-z0-9]*", l.split("|")[1]) if x in R}
    rl = {r for r in q if r == "RL" or "RL" in R[r][1] or r in under(R, "RL")} - lab
    bare = {r for r in R if R[r][0] == "proved" and (r in q or r in under(R, "GMID"))}
    return (len(R) == 99 and len(lab) == 16 and len(q) == 39 and named - {"QB"} == lab | {"RL", "Z1t", "Z2r", "B2t",
        "E4r"} and len(rl) == 19
            and q == lab | rl | {"Z1t", "Z2r", "B2t", "E4r"} and len(m) == 22 and sum("MB" in R[r][1] for r in R) == 11
            and bare == {"G1", "G3", "H2txs", "H2tx", "Z1t", "Z2r", "B2t", "E4r"})


def c5(s):
    """the clock's row of the table names the sixteen, and rows named under 'hangs on it' of the heavy laws are rows"""
    R = register(s); clock = next(r for r in s["laws"][1:] if r[12].startswith("A01")); lab = {r for r in R if "qb"
        in R[r][0]}
    inside = set(re.search(r"16 rows name it \(([^)]*)\)", clock[8]).group(1).split(", "))
    like = next(r for r in s["laws"][1:] if "B40" in r[12].split())
    return inside == lab and all(x in R for x in ("O3", "WRITE", "GMID", "G1", "G3", "B3", "B4d", "I3")) and all(
        x in like[8] for x in ("O3", "WRITE", "GMID", "G1", "G3", "B3", "B4d",
            "I3")) and {r for r in R if "like sides" in R[r][0]} == {"O3", "WRITE", "GMID"}


def c6(s):
    """each old quote stands once (or is carried already), none overlaps another, and the list of 744 keeps its first
    words"""
    pos = collections.defaultdict(list)
    for p, o, n, k in s["words"][1:]:
        t = s["pages"][p]; c = t.count(o)
        if o == n or not o.strip() or not n.strip():
            return False
        if c == 1:
            i = t.index(o); pos[p].append((i, i + len(o)))
        elif not (c == 0 and (flat(n) in t or later(p, n))):
            return False
        if p.endswith("conditions.json") and '"state": "holds by ruling' not in n:
            return False
    return all(y[0] >= x[1] for l in pos.values() for x, y in zip(sorted(l), sorted(l)[1:]))


def c7(s):
    """the page's form: 140 lines at most with dated notes, 121 signs, the last paragraph for M with 150 words at most"""
    L = s["page"].rstrip("\n").split("\n"); last = s["page"].rstrip("\n").split("\n\n")[-1]
    return (len(L) <=140 and all(len(l) <= 121 or l.startswith("|") for l in L) and last.startswith("**For M, in "
        "plain words.**")
            and len(last.replace("**For M, in plain words.**", "").split()) <= 150)


def c8(s):
    """M's words as quoted stand under the items named"""
    t = s["said"].split("\n"); at = collections.defaultdict(list); st = [i for i,
        l in enumerate(t) if re.match(r"\d{1,3}\. ", l)]
    for a, b in zip(st, st[1:] + [len(t)]):
        at[int(t[a].split(".")[0])].append(flat("\n".join(t[a:b])))
    return all(any(w in b for b in at[n]) for n, W in SAID.items() for w in W)


def pulls(V, F, x, n=2000):
    """a one-field wall V with light's strength F: its pull along the lines, and across (flux kept: x goes as 1/area
    squared)"""
    h = math.pi / n; U = [-math.pi / 2 + (i + .5) * h for i in range(n)]
    S = [math.sqrt(V(u) + x * F(u)) for u in U]; return h * sum(S), h * sum(V(u) / y for u, y in zip(U, S))


def c9(s):
    """what holds the hole needs no cos squared: any one-field wall, any fading that is nought outside; ours gives
    Born and Infeld"""
    c = math.cos; F = [s["cos"], lambda u: c(u) ** 6, lambda u: abs(c(u)), lambda u: c(u) ** 2 * (1 + math.sin(u)) ** 2]
    ok = True
    for V in (lambda u: c(u) ** 2, lambda u: c(u) ** 2 * (1.3 + math.sin(3 * u)) ** 2, lambda u: c(u) ** 4):
        for f in F:
            old = None
            for x in (0.01, .3, 1, 4, 50, 3000):
                a, b = pulls(V, f, x)
                ok &= b > 0 and a >= b - 1e-12 and (old is None or (a > old[0] and a - b > old[1])); old = (a, a - b)
    a, b = pulls(lambda u: c(u) ** 2, s["cos"],
        2.0); return ok and abs(a / 2 - math.sqrt(3)) < 1e-5 and abs(b / 2 - 1 / math.sqrt(3)) < 1e-5


def c10(s):
    """clocks (725, Theorem D): a constant that weighs as Y^p is slow, and forces the turn, just when the sum of Y^p
    from nought ends"""
    slow = lambda p: p > -1
    # the clock's time left from Y = 1 down to e
    tail = lambda p, e: (1 - e ** (p + 1)) / (p + 1) if p != -1 else -math.log(e)
    ends = lambda p: abs(tail(p, 1e-12) - tail(p, 1e-9)) < 1e-6
    return ends(0) and ends(1) and not ends(-1) and not ends(s["charge"]) and slow(0) and not slow(s["charge"])


def c11(s):
    """sizes: our plane thins faster than the hole; the most gravity by the walls' reach; a further term at a body's
    hole; the room's three depths"""
    lP, l0 = 1.616255e-35, 0.667e-9; l5 = lambda l: (lP * lP * l) ** (1 / 3); r = lambda l: 1.52e9 * l5(l)
    # 1,100 TeV at 0.667 nm, strength one (659)
    thick = lambda l: 1.97327e-19 / 1100 * (l / l0) ** s["thin"]
    thin = all(thick(l) < 0.1 * r(l) for l in (l0, 1e-12, 1e-16, 1e-20)) and thick(1e-16) / r(1e-16) < thick(l0) / r(l0)
    bound = 1e-19 > 0.1 * r(1.0e-12) and 1e-19 < 0.1 * r(1.2e-12)
    most = lambda a: 9 * l0 / (16 * a * l5(l0))
    room = lambda c: math.pi / math.sqrt(c)
    return (thin and bound and abs(most(6) / 1.1e16 - 1) < .05 and abs(most(200) / 3.4e14 - 1) < .05 and abs((l5(l0)
        / r(l0)) ** 2 / 4e-19 - 1) < .1
            and [round(room(c), 2) for c in (1, 3, 2)] == [3.14, 1.81, 2.22])


def c12(s):
    """what is M's to change is only asked: no change in the word list touches a row of the register or a text asked
    of M, and each asked text stands"""
    t = s["pages"]["WARPTHEOREM.md"]; a = t.index("## The register as it stands (item 331)"); b = t.index(
        "## Energy at both ends (item 331)")
    span = lambda p, o: (s["pages"][p].index(o), s["pages"][p].index(o) + len(o)) if o in s["pages"][p] else (-9, -9)
    asked = collections.defaultdict(list)
    for p, w, o, n, why in s["ask"][1:]:
        # item 970 changed four of them once more (PROPOSALS-968.tsv)
        new = flat(n) in s["pages"][p] or w in ("B8", "clause (B)", "MB, ground", "clause (Z)")
        if s["pages"][p].count(o) + new < 1 or s["pages"][p].count(o) > 1 or not why:
            return False
        asked[p].append(span(p, o))
    for p, o, n, k in s["words"][1:]:
        x, y = span(p, o)
        if p == "WARPTHEOREM.md" and a <= x < b or any(x < v and u < y for u, v in asked[p] if u >= 0 and x >= 0):
            return False
    return True


CHECKS = [c1, c2, c3, c4, c5, c6, c7, c8, c9, c10, c11, c12]


# ---- broken copies
def broken(k, s):
    s = dict(s)
    if k == 1:
        s["laws"] = s["laws"][:3] + [s["laws"][3][:5] + ["proved"] + s["laws"][3][6:]] + s["laws"][4:]
    if k == 2:
        s["laws"] = [r[:12] + [r[12].replace("F67", "F66")] + r[13:] for r in s["laws"]]
    if k == 3:
        s["page"] = s["page"].replace("70 stand", "71 stand")
    if k == 4:
        s["theorem"] = s["theorem"].replace("| proved on rl | FACE2s FACE2 RL |", "| proved on rl | -- |", 1)
    if k == 5:
        s["laws"] = [r[:8] + [r[8].replace("H2, O1a, ", "O1a, ")] + r[9:] for r in s["laws"]]
    if k == 6:
        w = s["words"][5]; s["words"] = s["words"] + [[w[0], "a quote that stands nowhere", "nor this", "S"]]
    if k == 7:
        s["page"] = s["page"].rstrip("\n") + " and so on" * 40
    if k == 8:
        s["said"] = s["said"].replace("we need to derive it", "we have derived it")
    if k == 9:
        s["cos"] = lambda u: -0.3 * math.cos(u) ** 2 / 3000                                   # a strength below nought
    if k == 10:
        s["charge"] = 0.5
    if k == 11:
        s["thin"] = 0.2
    if k == 12:
        s["words"] = s["words"] + [["WARPTHEOREM.md", "B8 the bulk's law is taken to be", "B8 the bulk's law",
            "S"]]
    return s


def main():
    if not D68 or not find("LAWS-962.tsv"):
        sys.exit("files not found")
    s = load()
    if "--words" in sys.argv:
        c = collections.Counter("stands once" if s["pages"][p].count(o) == 1 else "carried" if flat(n)
            in s["pages"][p] else "changed again since" if later(p, n) else "LOST" for p, o, n, k in s["words"][1:])
        print(dict(c), "in", len(s["pages"]), "files"); [print("  ", p, o[:100]) for p, o, n,
            k in s["words"][1:] if s["pages"][p].count(o) != 1 and flat(n) not in s["pages"][p]]
        return 0
    if "--mutants" in sys.argv:
        n = 0
        for i, f in enumerate(CHECKS, 1):
            if not f(s):
                print("check %d fails on the true files: nothing to break" % i); continue
            try:
                got = f(broken(i, s))
            # a copy so broken that it can't be read is caught too
            except (ValueError, KeyError, AttributeError):
                got = False
            n += not got; print("mutant %2d %s: %s" % (i, "MISSED" if got else "caught", f.__doc__.split(":")[0]))
        print("%d of %d caught" % (n, len(CHECKS))); return n != len(CHECKS)
    n = 0
    for i, f in enumerate(CHECKS, 1):
        ok = f(s); n += ok; print("%s c%d %s" % ("ok " if ok else "BAD", i, f.__doc__))
    print("%d of %d" % (n, len(CHECKS))); return n != len(CHECKS)


if __name__ == "__main__":
    sys.exit(main())
