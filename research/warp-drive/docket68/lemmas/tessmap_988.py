#!/usr/bin/env python3
"""tessmap_988.py -- the bulk map's drawing "The same 81 places as a tesseract" (item 988), held to tesseract_988.json.

p1  the page's rule for the picture, made again here, puts each of the 81 marks where the .json's own rest view has it.
p2  the 81 are 1, 8, 24, 32, 16 by open ways; with position n's plane 135, and no two of them closer than a dot's width.
p3  the lobe that each mark is likened to, shell by shell: 1, 2, 4, 8, 16 lobes; 16 waves, 81 lobes.
p4  the page's words: the counts, the web's shares, "the eye goes round", the inward big cube, what goes against it.
p5  the steps from us to n are two, and the one place between lies in the cube that both share.

python3 tessmap_988.py [--selftest | --mutants | --browser]   (--browser asks the page itself for its marks and card)
"""
import collections
import itertools
import json
import math
import os
import re
import subprocess
import sys
import tempfile

HERE = os.path.dirname(os.path.abspath(__file__))
PAGE = os.environ.get("BULKMAP") or os.path.join(HERE, "..", "bulkmap.html")
V = (-1, 0, 1)
MUT = ""


def rest():
    return json.load(open(os.path.join(HERE, "tesseract_988.json"), encoding="utf8"))


def proj(x, turn, yaw, pitch, eye):
    """the page's rule: a turn of the depth with wall 1, the eye along the depth, then the look from the side and
    above"""
    t, a, b = map(math.radians, (turn, yaw, pitch))
    d, w = x[0] * math.cos(t) + x[1] * math.sin(t), -x[0] * math.sin(t) + x[1] * math.cos(t)
    k = eye / (eye - d) if MUT != "p1" else 1
    p = k * w, k * x[2], k * x[3]
    X, Y = p[0] * math.cos(a) - p[1] * math.sin(a), p[0] * math.sin(a) + p[1] * math.cos(a)
    return X, Y * math.cos(b) - p[2] * math.sin(b), Y * math.sin(b) + p[2] * math.cos(b)


def open_ways(x):
    return abs(x[0]) % 2 + sum(abs(v) for v in x[1:])


def p1():
    J = rest()
    off = 0
    # the .json holds wall 2 upright, the page wall 3, and looks from below
    for m in J["marks"]:
        a, b, c, d = m["x"]
        X, Y, Z = proj((a, b, d, c), 10, 20, -25, J["turn"]["eye"])
        off = max(off, *(abs(u - v) for u, v in zip((X, Z, Y), m["rest"])))
    return off < 2e-4 and len(J["marks"]) == 81, "off by %.0e at the most" % off


def p2():
    n = collections.Counter(open_ways(x) for x in itertools.product(V, repeat=4))
    both = [x for x in itertools.product((-1, 0, 1, 2, 3), V, V, V)]
    turn = 24 if MUT != "p2" else 0
    q = [proj(x, turn, 0, 19, 4.6) for x in both]
    gap = min(math.dist((a[0], a[2]), (b[0], b[2])) for a, b in itertools.combinations(q, 2))
    ok = [n[k] for k in range(5)] == [1, 8, 24, 32, 16] and len(both) == 135 and gap > .02
    return ok, "%s; %d with n's; the nearest two marks lie %.3f apart" % (dict(n), len(both), gap)


def p3():
    waves = collections.defaultdict(int)
    for x in itertools.product(V, repeat=4):
        waves[tuple(bool(v) for v in x)] += 1
    ok = len(waves) == 16 and all(c == 2 ** sum(k) for k, c in waves.items()) and sum(waves.values()) == 81
    names = {"1s": 1, "2s": 1, "2p": 3, "3p": 3, "3d": 3, "4d": 3, "4f": 1, "5f": 1}
    shell = {(0, 0): "1s", (0, 1): "2p", (0, 2): "3d", (0, 3): "4f",
             (1, 0): "2s", (1, 1): "3p", (1, 2): "4d", (1, 3): "5f"}
    got = collections.Counter(shell[int(k[0]), sum(k[1:])] for k in waves)
    js = open(PAGE, encoding="utf8").read()
    row = re.search(r"\(off\[0\] \? \{(.*?)\} : \{(.*?)\}\)", js)
    page = {(1 - i, int(a)): b.strip() for i, g in enumerate(row.groups()) for a, b in re.findall(r"(\d): '([^']*)'", g)}
    if MUT == "p3":
        page[1, 3] = "4f"
    return ok and got == names and page == shell, "%d waves, 81 lobes; the page's names as here" % len(waves)


def p4():
    t = re.sub(r"\s+", " ", re.sub(r"<[^>]+>", "", open(PAGE, encoding="utf8").read()))
    a = t.index("The same 81 places as a tesseract")
    t = t[a:t.index("How each region varies", a)]
    if MUT == "p4":
        t = t.replace("The eye goes round, not the bulk.", "")
    want = ["an inside, 8 cubes, 24 squares, 32 edges and 16 corners: 81 pieces", "The eye goes round, not the bulk.",
            "no wall round the bulk", "still it lies inward", "14, 54, 31 and 2 in 100",
            "Any four cuts give 1, 8, 24, 32 and 16",
            "we, the largest dot, are the smallest place", "stays a premise", "too weak (estimate)"]
    miss = [w for w in want if w not in t]
    return not miss, "%d sentences; missing %s" % (len(want), miss)


def p5():
    us, n = (0, 0, 0, 0), (2, 0, 0, 0) if MUT != "p5" else (2, 1, 0, 0)
    P = list(itertools.product((-1, 0, 1, 2, 3), V, V, V))
    d = lambda a, b: sum(abs(u - v) for u, v in zip(a, b))
    mid = [p for p in P if d(us, p) == 1 and d(p, n) == 1]
    return d(us, n) == 2 and mid == [(1, 0, 0, 0)], "between us and n: %s" % mid


CHECKS = [p1, p2, p3, p4, p5]
JS = """
const { chromium } = require('playwright');
(async () => { const b = await chromium.launch(), p = await b.newPage({ reducedMotion: 'reduce' }), er = [];
p.on('pageerror', e => er.push(String(e))); await p.goto('file://' + process.argv[2]); const o = {};
o.a = await p.evaluate(() => tess988(10, 20, -25)); o.us = await p.textContent('#tsinfo');
await p.click('label:has(#ts1)'); o.b = await p.evaluate(() => tess988(24, 0, 19)); o.n = await p.textContent('#tsinfo');
console.log(JSON.stringify({ ...o, er })); await b.close(); })();
"""


def browser():
    with tempfile.TemporaryDirectory() as d:
        f = os.path.join(d, "t.js")
        open(f, "w").write(JS)
        got = json.loads(subprocess.run(["node", f, os.path.abspath(PAGE)], capture_output=True, text=True).stdout)
    off = max(abs(u - v) for x, q in got["a"] for u, v in zip(proj(x, 10, 20, -25, 2.6), q))
    off = max(off, *(abs(u - v) for x, q in got["b"] for u, v in zip(proj(x, 24, 0, 19, 4.6), q)))
    ok = len(got["a"]) == 81 and len(got["b"]) == 135 and off < 1e-9 and not got["er"]
    ok = ok and "Us, the inside" in got["us"] and "The cube both share" in got["n"]
    print("the page's own marks:", len(got["a"]), len(got["b"]), "off by %.0e" % off, "| errors", got["er"],
        "| holds", ok)
    return ok


if __name__ == "__main__":
    arg = sys.argv[1] if len(sys.argv) > 1 else "--selftest"
    if arg == "--browser":
        sys.exit(not browser())
    if arg == "--mutants":
        left = []
        for c in CHECKS:
            MUT = c.__name__
            left += [c.__name__] if c()[0] else []
        print(len(CHECKS) - len(left), "of", len(CHECKS), "broken copies caught", left)
        sys.exit(bool(left))
    res = [(c.__name__, *c()) for c in CHECKS]
    for r in res:
        print(r[0], "ok " if r[1] else "BAD", r[2])
    print(sum(bool(r[1]) for r in res), "of", len(res), "pass")
    sys.exit(not all(r[1] for r in res))
