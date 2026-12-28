#!/usr/bin/env python3
"""kinds_872.py -- the numbers of the bulk map's section "How many there are" (item 872).  Page: bulkmap.html.

Nothing new is worked here.  It takes the count from regions_872.py, seated with a second reader, makes it small, and
puts it into the page as one block.

  k1  the block in the page is what regions_872.py gives                                                    exact
  k2  16 ways for our plane and our walls; 8 of them in our bulk, on 81 places, walked here once more       exact
  k3  the 64 numbers that the ticks can show, those of both readers among them                              exact
  k4  with no sheet at all a push can only be too small                                                     exact
  k5  the eleven studied sit where the page puts them, and the hatched stretches hold none                  exact
  k6  the sentences of the section carry the same numbers as the data; the page says no word it mustn't     exact

python3 kinds_872.py --selftest | --mutants | --put PAGE
"""
import itertools
import json
import os
import re
import sys
from collections import Counter

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import regions_872 as R                                                                               # noqa: E402

PAGE = os.path.join(os.path.dirname(HERE), "bulkmap.html")
OPEN, SHUT = '<script type="application/json" id="data872">', "</script>"
MUT = set()
ID = {"x(n), ours": "x", "d(n), a bend of its own": "d", "2b as built": "2b", "2c as built": "2c", "2P as built": "2P"}
SIDE = ("push", "jump", "sign", "sky", "lean")          # what the ticks add; lean: walls may borrow and share as well


def many(ticks, alike):
    """kinds, told apart by how they are held and by the ticked amounts alone"""
    seen = set()
    for st, s, jump, sign in R.kinds_a(alike, R.skies(), 2):
        if "lean" not in ticks and any(w in (R.LEAN, R.SHARED) for w in st[1:]):
            continue
        seen.add((st, s[0] if "push" in ticks else None, jump if "jump" in ticks else None,
                  sign if "sign" in ticks else None, s[1:] if "sky" in ticks else None))
    return len(seen)


def ours():
    """our bulk's 81 places walked one by one: each hidden direction open on either side, or held"""
    c = Counter()
    for p in itertools.product((R.OPEN, R.OWN, R.OPEN), repeat=4):
        c[(p[0], sum(x == R.OWN for x in p[1:]))] += 1
    return c


def build():
    here, grid = ours(), []
    for plane in range(4):
        for walls in range(4):
            st = (plane,) + (R.OPEN,) * (3 - walls) + (R.OWN,) * walls
            fits = sorted({s for q, s, j, g in R.kinds_a(True, None, 1) if q == st})
            grid.append([plane, walls, here.get((plane, walls), 0), fits])
    count = {}
    for r in range(len(SIDE) + 1):
        for t in itertools.combinations(SIDE, r):
            count["+".join(t)] = [many(t, True), many(t, False)]
    if "count" in MUT:
        count["push"][0] += 1
    if "grid" in MUT:
        grid[-1][2] = 0
    who = {}
    for name, (a, b) in R.studied().items():
        st, sky, jump, sign = a
        who[ID.get(name, name[0])] = {"held": [st[0], st[1]], "push": sky[0], "stuff": sky[1], "curve": sky[2],
                                      "fate": sky[3], "jump": jump, "sign": sign, "in": list(b)}
    if "who" in MUT:
        who["c"]["sign"] = 0
    return {"grid": grid, "count": count, "who": who}


def text(d):
    return json.dumps(d, ensure_ascii=False, separators=(",", ":"), sort_keys=True)


def cut(page):
    with open(page, encoding="utf-8") as f:
        s = f.read()
    i = s.index(OPEN) + len(OPEN)
    j = s.index(SHUT, i)
    return s[:i], s[i:j], s[j:]


def put(page):
    a, _, z = cut(page)
    with open(page, "w", encoding="utf-8") as f:
        f.write(a + text(build()) + z)


def k1():
    return json.loads(cut(PAGE)[1]) == json.loads(text(build()))


def k2():
    g = build()["grid"]
    lit = {(p, w): n for p, w, n, f in g if n}
    return (len(g) == 16 and sum(lit.values()) == 81 and len(lit) == 8 and lit[(R.OWN, 3)] == 1
            and lit[(R.OPEN, 0)] == 16 and lit[(R.OPEN, 3)] == 2 and lit[(R.OWN, 0)] == 8)


def k3():
    c = build()["count"]
    full = "push+jump+sign+sky+lean"
    one_less = {t: c["+".join(x for x in SIDE if x != t)][0] for t in SIDE}
    return (len(c) == 32 and c[full] == [3970, 12770] and c["push+lean"] == [238, 766] and c["lean"] == [80, 256]
            and c["push"] == [46, 94]
            and one_less == {"push": c["jump+sign+sky+lean"][0], "jump": 2538, "sign": 1985, "sky": 794, "lean": 770}
            and c[""][0] == 16 and c["push+jump+lean"][0] == 397)


def k4():
    return all((f == [-1]) == (p == R.OPEN and w == 0) and (f == [-1] or f == [-1, 0, 1]) for p, w, n, f in
        build()["grid"])


def k5():
    w = build()["who"]
    at = lambda f: Counter(f(x) for x in w.values())
    return (len(w) == 11 and all(x["held"] == [3, 3] and x["stuff"] == 1 and x["curve"] == 0 and x["jump"] == 1
                                 for x in w.values())
            and at(lambda x: x["push"]) == {1: 7, 0: 1, -1: 3} and [i for i in w if w[i]["sign"]] == ["c"]
            and [i for i in w if w[i]["in"][2]] == ["a"] and [i for i in w if w[i]["in"][3] or w[i]["in"][4]] == ["z"]
            and [i for i in w if w[i]["in"][9]] == ["2c"]
            and len({(tuple(x["held"]), x["push"], x["sign"], tuple(x["in"])) for x in w.values()}) == 7)


def k6():
    with open(PAGE, encoding="utf-8") as f:
        s = f.read()
    a = s.index('id="many"')
    part = " ".join(s[a:s.index("</section>", a)].split())
    want = ["16 ways", "8 of them are here", "seven regions", "82,740", "3,970", "109"]
    if "words" in MUT:
        want.append("8,888")
    page = re.sub(r"<script.*?</script>", "", s, flags=re.S)
    code = " ".join(s.split())
    return (all(w in part for w in want) and "infinite universes" in code and "a one with some 550 to 3,700 "
        "zeros" in code
            and not re.search(r"(?i)\bempty\b", page) and "81 regions" not in s)


CHECKS = [k1, k2, k3, k4, k5, k6]
MUTANTS = {"a count off by one": ("count", k3), "ours left out": ("grid", k2), "c(n) not turned": ("who", k5),
           "a number that isn't there": ("words", k6), "the block not refreshed": ("grid", k1)}


def main(argv):
    if "--put" in argv:
        put(argv[argv.index("--put") + 1])
        return 0
    if "--mutants" in argv:
        missed = 0
        for name, (m, c) in MUTANTS.items():
            MUT.clear()
            sound = c()
            MUT.add(m)
            hit = sound and not c()
            missed += not hit
            print("%-28s %s %s" % (name, c.__name__, "caught" if hit else "MISSED"))
        print("%d of %d caught" % (len(MUTANTS) - missed, len(MUTANTS)))
        return missed
    bad = 0
    for c in CHECKS:
        ok = c()
        bad += not ok
        print("%s %s" % (c.__name__, "ok" if ok else "FAILS"))
    print("%d of %d" % (len(CHECKS) - bad, len(CHECKS)))
    return bad


if __name__ == "__main__":
    sys.exit(1 if main(sys.argv[1:]) else 0)
