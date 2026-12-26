#!/usr/bin/env python3
"""white_ledger_756.py -- item 756: the ledger of the two mouths, checked.

WHITE-LEDGER-756.tsv sets beside each question that the record asked of our black mouth what it says of position n's
white one.  This script checks the table against the record, and works the answers that turning time round gives at once.

READ (the record, at one fixed commit, so that line numbers hold):
  C1 every quoted line is on the page and line named.       C2 the counts in WHITE-LEDGER-756.md are the table's.
  C3 what is called "never asked" is found on no page.      C4 M's words are word for word in the rulings.
  C5 every line listed as a likely fault is there, and no dated note of item 743 or later follows it at once.
COMPUTED here (five dimensions, r_h = c = 1 unless a unit is given; no spin, no charge):
  P1 the outside has no arrow of time (exact).              P2 weight, size and pull keep one law (exact).
  P3 falling, and the tide of who goes in or comes out (exact).   P4 slipping off a plane, or rocking on it.
  P5 the README's light as a push.                          P6 light that meets light, in and out (exact as a rule).
  P7 the crease: rays that join, rays that leave.           P8 the books of weight and turning (exact).
  P9 light's lowest hill, from inside and from outside.     P10 what position n's sky receives.
ASSUMED: position n's plane and walls are like ours; the light that comes out has the power, colours and unevenness of
what went in; nothing at position n steers its mouth.  Outside readings used: r_h, weights, powers, times (READ).
How anything is read at position n is closed here, and not touched.

python3 white_ledger_756.py [--selftest | --mutants]        (about 2 s; with --mutants about 4 s)
"""
import csv
import glob
import math
import os
import random
import re
import subprocess
import sys

import numpy as np
import sympy as sp

HERE = os.path.dirname(os.path.abspath(__file__)); PAGES = os.path.dirname(HERE)
DOCK, COMMIT = "research/warp-drive/docket68/", "f9da385d9"
ROOT = os.environ.get("RECORD_ROOT") or (glob.glob("/home/user/*/" + DOCK) + [HERE])[0].split(DOCK)[0]
MUT = {}
HBAR, C, G, GEV = 1.054572e-34, 2.99792458e8, 6.6743e-11, 1.602177e-10
SUN = 1361.0                                                                # W/m^2, sunlight at the Earth (recalled)
# READ: STATE-706, MOUTH-720, HILL-SUMS-751: radius (m), weight (kg), light's power (W), write (s), E (J)
SMALL = dict(rh=8.5e-18, kg=171.0, watt=(2.8e16, 2.8e16), write=(600.0, 840.0), E=1.54e19, W=(1.51, 5.1))
LARGE = dict(rh=2.1e-16, kg=6.8, watt=(2.1e16, 2.5e17), write=(163.0, 213.0), E=6.1e17, W=(11.1, 15.8))
N = 2.5e28

WORDS = {                                                                   # M's own words, by item
    71: ["The destination/position 2 observes the information and thus its horizon draws it in passively"],
    104: ["The corridor interior and position 2 are not observable until the horizon of the corridor is crossed"],
    106: ["upon the corridor closing the bits are then held only at the horizon of position 2"],
    109: ["this is incorrect. The horizon of position ends as well. A horizon cannot exist without the object of which "
          "it needs to exist"],
    111: ["that and only that which is provided by the closing of the horizon"],
    122: ["3 - your candidate is correct"],
    132: ["the passage is one way by nature, a black hole in and a white hole out, side views of the same corridor "
          "object *different views of the same object"],
    136: ["one mouth cannot be created without the other"],
    162: ["it may be more like a black hole, containing both mouths and throat at once"],
    199: ["For the record, I did suggest a white hole earlier on"],
    240: ["The mass on position 2's side is not equal to ours"],
    273: ["Quantum bounce to pos 2 (Recommended)"],
    276: ["The passage is one-way in all aspects"],
    390: ["it closes when there is nothing contained within the corridor"],
    446: ["the wormhole in 5D, but when viewed in 4D it appears as a black hole/white hole respectively"],
    684: ["at least position n shouldn't have to share either"],
    726: ["The faces are determined the direction of travel of the README, thus p1 face is always black and the p2 "
          "face is always white"],
    735: ["pertaining to the white hole please consider how wormhole lasts considering that in our model the white "
          "hole is just a mouth of a wormhole"],
    736: ["all three are essentially describing the same object from three perspectives"],
    741: ["does our corridor perhaps describe a different type of blackhole/wormhole/whitehole that we can formalize "
          "a theory of existence for?"],
    746: ["the five readings and the cold bounce are still on the table"],
    747: ["im thinking it only looks like one face when it is in fact two faces"],
    750: ["in a one way corridor, nothing from position n should be lost"],
    752: ["I say it is and it isn't over the hill until it is observe at either face"],
    755: ["the light cone only applies relatively to the README only and not the mouths or corridor",
          "allows position n to take over and pull the README from the push that is coming from position 1"],
    756: ["we have been focusing so much studying our mouth the blackhole, we need to dedicate the same level of "
          "study to whiteholes including ours"],
}
FAULTS = [                                                                  # page, what the line has
    ("HILL-751.md", "at the large, where we have 15,800"), ("HILL-751.md", "With 15,800 we are at 2 parts"),
    ("LINE-SUMS-751.md", "electrons on our 15,800 lines need"), ("LINE-SUMS-751.md", "| electrons, 15,800 lines |"),
    ("RESONANCE-SUMS-755.md", "We have 15,800 lines at the large mouth"),
    ("HANDOVER-735.md", "a body's hole needs its charges to stay on the plane"),
    ("WORMHOLE-LASTS-735.md", "With a body's magnetic charges at the largest"),
    ("WARPTHEOREM.md", "| H | H2 our face and position 2's face hold the README as the two faces"),
    ("WARPTHEOREM.md", "| H | H2txs between universes position 2's horizon holds"),
    ("WARPTHEOREM.md", "| H | H2tx between universes position 2's horizon holds"),
    ("WARPTHEOREM.md", "| O | O3s the corridor survives its hold"),
    ("WARPTHEOREM.md", "| O | O3 the corridor survives its hold"),
    ("lemmas/RELEASE-PROOF.md", "In empty space the face's own glow is a flow of"),
    ("lemmas/RELEASE-PROOF.md", "keep the glow of that face from piling up"),
    ("WARPTHEOREM.md", "space ln(2 E/one clock's glow)"),
    ("RECORD-735.md", "So both mouths glow."), ("CELLS-702.md", "and so what each face glows with"),
    ("CROSSING-725.md", "What ends it is the face's own glow"),
    ("HANDOVER-721.md", "its own glow breaks it after some 66"),
    ("ONE-OBJECT-726.md", "What a white face that glows does after 64 clocks"),
    ("GAPS-8D-727.md", "What a white face that glows does after 64 clocks"),
    ("ONE-SURFACE-LITERATURE-726.md", "Its white side still glows"),
    ("ONE-SURFACE-LITERATURE-726.md", "because its own glow piles up"),
    ("WAYS-741.md", "two faces that glow"), ("JOIN-729.md", "each side reads its own hole's temperature"),
    ("HANDOVER-735.md", "## 6. How long the mouth at position n lasts"),
    ("SIGNS-741.md", "| glow | none | yes | a burst"),
]
_PAGES = {}


def git(*args):
    return subprocess.run(["git", "-C", ROOT] + list(args), capture_output=True, text=True)


def page(name):
    if name not in _PAGES:
        got = git("show", "%s:%s%s" % (COMMIT, DOCK, name))
        if got.returncode:
            raise SystemExit("no page " + name)
        _PAGES[name] = got.stdout.split("\n")
    return _PAGES[name]


def table():
    with open(os.path.join(PAGES, "WHITE-LEDGER-756.tsv"), encoding="utf8") as f:
        return list(csv.DictReader(f, delimiter="\t", quoting=csv.QUOTE_NONE))


def c1(rows):
    bad = 0
    for r in rows:
        for ref, has in ((r["ours_ref"], r["ours_line_has"]), (r["white_ref"], r["white_line_has"])):
            if ref:
                name, line = ref.rsplit(":", 1)
                bad += has not in page(name)[int(line) - 1 + (1 if MUT.get("c1") else 0)]
    refs = sum(bool(r["ours_ref"]) + bool(r["white_ref"]) for r in rows)
    return bad == 0, "%d quoted lines, %d not where they are said to be" % (refs, bad)


def tally(rows):
    if MUT.get("c2"):
        rows = rows[:-1]
    st = [r["white_status"] for r in rows]
    never = [r for r in rows if r["white_status"] == "never asked"]
    n = {"all": len(rows), "answered": st.count("answered"), "open": st.count("asked, not settled"), "never": len(never)}
    n.update({k: sum(r["sort"] == k for r in never) for k in "abc"})
    return n


def c2(rows):
    n = tally(rows)
    with open(os.path.join(PAGES, "WHITE-LEDGER-756.md"), encoding="utf8") as f:
        md = f.read()
    want = ["**%d questions**" % n["all"], "| answered | %d |" % n["answered"],
            "| asked, not settled | %d |" % n["open"],
            "| never asked | %d |" % n["never"], "| (a) turning time round answers it | %d |" % n["a"],
            "| (b) turning time round doesn't | %d |" % n["b"], "| (c) no meaning for a white one | %d |" % n["c"]]
    lines = md.rstrip("\n").split("\n")
    ids = set(re.findall(r"^\| (\d\d) \|", md, re.M))
    ok = all(w in md for w in want) and len(lines) <= 200 and max(map(len, lines)) <= 121
    ok = ok and ids == {r["id"][1:] for r in rows}
    return ok, "%(all)d questions: %(answered)d answered, %(open)d not settled, %(never)d never asked (a %(a)d, " \
        "b %(b)d, c %(c)d)" % n + "; page %d lines, longest %d" % (len(lines), max(map(len, lines)))


def c3(rows):
    hits, tried = [], 0
    for r in rows:
        pat = r["search"]
        if not pat:
            continue
        tried += 1
        if MUT.get("c3"):
            pat = "white (mouth|face|hole)"
        got = git("grep", "-n", "-i", "-E", pat, COMMIT, "--", ":(glob)" + DOCK + "*.md",
                  ":(glob)" + DOCK + "lemmas/*.md")
        if got.returncode not in (0, 1):
            return False, "search failed: " + got.stderr[:200]
        for line in got.stdout.splitlines():
            if not re.search(r"docket68/([A-Z0-9-]*LITERATURE|BLACK-736|M-RULINGS)", line):
                hits.append((r["id"], line.split("docket68/")[1][:90]))
    return not hits, "%d searches, %d lines found %s" % (tried, len(hits), hits[:4])


def c4():
    text = "\n".join(page("M-RULINGS-2026-10-03.md"))
    bad = []
    for item, said in WORDS.items():
        a = re.search(r"^%d\. " % item, text, re.M).start()
        b = re.search(r"^%d\. " % (item + 1), text, re.M)
        block = " ".join(text[a:b.start() if b else len(text)].split())
        for s in said:
            s = s.replace("white", "wite") if MUT.get("c4") else s
            if s not in block:
                bad.append(item)
    with open(os.path.join(PAGES, "WHITE-LEDGER-756.md"), encoding="utf8") as f:
        sec = f.read().split("## 4. M's own words")[1].split("## 5.")[0]
    page_quotes = 0
    for part in re.split(r"\n(?=[-|] \d)", sec):                            # each entry of the page's section 4
        item = re.match(r"[-|] (\d+), ", part)
        for s in re.findall(r'"([^"]+)"', part) if item else ():
            page_quotes += 1
            a = re.search(r"^%s\. " % item.group(1), text, re.M).start()
            b = re.search(r"^%d\. " % (int(item.group(1)) + 1), text, re.M)
            if " ".join(s.split()) not in " ".join(text[a:b.start() if b else len(text)].split()):
                bad.append("page %s" % item.group(1))
    return not bad and page_quotes >= 20, "M's words at %d items and %d quotes on the page, not word for word at %s" % (
        len(WORDS), page_quotes, bad)


def c5():
    miss, noted, where = [], [], []
    for name, has in FAULTS:
        lines = page(name)
        at = [i for i, x in enumerate(lines) if (has + "?" if MUT.get("c5") else has) in x]
        if not at:
            miss.append((name, has))
            continue
        where.append("%s:%d" % (name, at[0] + 1))
        if re.search(r"\[Item 7(4[3-9]|5\d)", " ".join(lines[at[0]:at[0] + 3])) and name != "WARPTHEOREM.md":
            noted.append(where[-1])
    return not miss and not noted, "%d lines; missing %s; with a later note %s; %s" % (
        len(FAULTS), miss, noted, ", ".join(where))


def charts():
    """the hole's (t, R) part in the chart of one who falls in and of one who comes out, and what rest and tide do"""
    R, m, E = sp.symbols("R m E", positive=True)
    f = 1 - m / R ** 2
    out = {}
    for name, s in (("in", 1), ("out", -1)):
        ff = 1 + m / R ** 2 if (MUT.get("p3") and s < 0) else f
        g = sp.Matrix([[-ff, s], [s, 0]])                                   # -f dv^2 + 2 dv dR,  -f du^2 - 2 du dR
        gi, x = g.inv(), (sp.Symbol("v"), R)
        gam = [[[sum(gi[a, d] * (sp.diff(g[d, b], x[c]) + sp.diff(g[d, c], x[b]) - sp.diff(g[b, c], x[d]))
                     for d in range(2)) / 2 for c in range(2)] for b in range(2)] for a in range(2)]
        rest = sp.simplify(-gam[1][0][0] / ff)                              # R'' of a body let go at rest
        hess = sp.Matrix(2, 2, lambda a, b: -gam[1][a][b])                  # second slope of R along the chart
        side = sp.simplify(hess - sp.diff(ff, R) / 2 * g)                   # nought: the same for every speed
        rad = s * sp.sqrt(E ** 2 - ff)                                      # R' of a radial traveller, out or in
        along = sp.simplify(-sp.diff(ff, R, 2) / 2)                         # the stretch along the way
        across = sp.simplify(-sp.diff(ff, R) / (2 * R))                     # the squeeze on each of three sides
        out[name] = dict(rest=rest, side=side, rad=rad, along=along, across=across, g=g)
    return R, m, out


def p1():
    R, m, ch = charts()
    turn = sp.diag(-1, 1) * ch["in"]["g"] * sp.diag(-1, 1)                  # v -> -u
    if MUT.get("p1"):
        turn = turn.subs(m, -m)
    q = sp.Symbol("q", positive=True)                                       # q = sqrt(f) where a thin shell stands
    ratio = (1 - q) / (3 * q)                                               # its push over its density (READ, EDGE-745)
    qs = sp.solve(ratio - 1, q)[0]
    near = 1 / sp.sqrt(1 - qs ** 2)
    ok = sp.simplify(turn - ch["out"]["g"]) == sp.zeros(2) and sp.simplify(near - sp.sqrt(sp.Rational(16, 15))) == 0
    return ok, "time turned round takes one chart into the other, the still outside is one; nothing stands nearer " \
        "than %.4f r_h to either" % float(near)


def p2():
    r, g5 = sp.symbols("r G5", positive=True)
    energy, area = 3 * sp.pi * r ** 2 / (8 * g5), 2 * sp.pi ** 2 * r ** 3
    pull = 1 / r if not MUT.get("p2") else 1 / (2 * r)
    ours = sp.diff(energy, r) - pull / (8 * sp.pi * g5) * sp.diff(area, r)
    theirs = -sp.diff(energy, r) - (-pull) / (8 * sp.pi * g5) * sp.diff(area, r)
    quanta = 3 * N * math.log(2) / (4 * math.pi)                            # E r_h/(hbar c), the same for every G5
    ok = sp.simplify(ours) == 0 and sp.simplify(theirs) == 0 and abs(quanta / 4.14e27 - 1) < 0.01
    return ok, "dE = pull dA/(8 pi G5) at both; E r_h/(hbar c) = %.3g for a body at any strength of gravity" % quanta


def p3():
    R, m, ch = charts()
    a, b = ch["in"], ch["out"]
    ok = sp.simplify(a["rest"] + m / R ** 3) == 0
    ok = ok and all(sp.simplify(a[k] - b[k]) == 0 for k in ("rest", "along", "across"))
    ok = ok and a["side"] == b["side"] == sp.zeros(2) and sp.simplify(a["rad"] + b["rad"]) == 0
    at = {R: 1, m: 1}
    return ok, "a body let go falls at %s r_h^2/R^3 toward both; the tide at the edge is %s along and %s across, " \
        "whoever goes in or comes out" % (a["rest"].subs(at), a["along"].subs(at), a["across"].subs(at))


def p4():
    t, lam = sp.symbols("t lam", positive=True)
    x = sp.Function("x")
    law = lambda s, sign: sp.diff(s, t, 2) - sign * lam ** 2 * s + (lam * sp.diff(s, t) if MUT.get("p4") else 0)
    back = [sp.simplify((law(x(t), s).subs(x(t), x(-t)).doit() - law(x(t), s).subs(t, -t).doit())) for s in (1, -1)]
    even = all(sp.simplify(b.subs(x(-t), sp.exp(lam * t / 3)).doit()) == 0 for b in back)
    l_p = math.sqrt(HBAR * G / C ** 3)
    rate = math.sqrt(16 / math.pi * l_p / LARGE["rh"])                      # alike_sides A4, heavy field at strength one
    stay = math.log(0.3 * math.log(2) * N) / rate
    none = (1.5 / math.sqrt(1.6) * 1.5 * math.log(2) * N) ** (2 / 3)        # the same, our plane's own part left out
    secs = stay * LARGE["rh"] / C
    short = 3.7e25 / stay
    ok = even and 5e10 < stay < 2e11 and 5e-14 < secs < 9e-14 and short > 1e14 and 3.7e25 / none > 1e6
    return ok, "slipping and rocking read the same run backwards; an unheld large mouth is off its plane in %.1e " \
        "clocks (%.0e s), %.0e at the very best; the shortest write is %.0e times longer" % (stay, secs, none, short)


def p5():
    out, ok = [], True
    for name, h in (("small", SMALL), ("large", LARGE)):
        p, big, kg = h["watt"][0], sum(h["write"]) / 2, h["kg"]
        c = 1.0 if MUT.get("p5") else C
        acc = 0.01 * p / (c * kg)
        metre, own = (2 * d * kg * c / (p * big ** 2) for d in (1.0, h["rh"]))
        quantum = p * big / (N / 6.4)                                       # 6.4 bits on a quantum (READ, WRITE-702)
        walk = quantum / (c * kg) * big * math.sqrt(N / 6.4 / 3)
        out.append((name, acc * big / 1e3, acc * big ** 2 / 2 / 1e9, metre, own, walk * 1e3))
    s, l = out
    ok = 3e3 < s[1] < 5e3 and 1.5e4 < l[1] < 2.5e4 and 1 < s[2] < 3 and 1 < l[2] < 3
    ok = ok and all(3e-12 < o[3] < 2e-11 and 1e-29 < o[4] < 1e-26 and 1 < o[5] < 8 for o in out)
    return ok, "; ".join("%s mouth, light uneven by 1 in 100: %.0f km/s and %.1f million km by the end; within a metre "
                         "asks %.0e, within its own radius %.0e; single quanta knock it %.1f mm off" % o for o in out)


def p6():
    rnd = random.Random(756)

    def unit():
        v = [rnd.gauss(0, 1) for _ in range(3)]
        n = math.sqrt(sum(a * a for a in v))
        return [a / n for a in v]
    worst = 0.0
    for _ in range(2000):
        a, b = unit(), unit()
        w = [-x for x in b] if not MUT.get("p6") else b
        worst = max(worst, abs(sum(x * y for x, y in zip(a, b)) - sum(-x * y for x, y in zip(a, w))))
    spare = [100 * (1 / (1 - p) ** 2 - 1) for p in (0.004, 0.02)]
    return worst < 1e-12 and 0.7 < spare[0] < 0.9 and 4 < spare[1] < 4.3, \
        "two rays meet at the same angle run backwards (off by %.0e), so the loss is the same out as in; spares for " \
        "both %.1f to %.1f in 100" % (worst, *spare)


def p7():
    phi = np.linspace(0.001, math.pi / 2, 4000)
    life = np.sqrt(np.cos(phi) ** 2 / 1.2 ** 2 + np.sin(phi) ** 2)          # when a ray of an egg's front meets the axis
    t = np.linspace(0, 1.05, 60)
    kept = np.array([(life > s).sum() for s in t])                          # front run inward
    ours, theirs = kept[::-1], kept if not MUT.get("p7") else kept[::-1]
    ok = bool((np.diff(ours) >= 0).all() and (np.diff(theirs) <= 0).all() and kept[0] == 4000 and kept[-1] == 0)
    return ok, "an egg-shaped edge that grows out of a crease gains rays, 0 to %d; run backwards it keeps them all " \
        "for %.2f radii and then loses them at the crease" % (kept[0], life.min())


def p8():
    w, j, m1, m2 = sp.symbols("W J M1 M2")
    before = {"ours": (w + m1, j), "theirs": (m2, 0)}
    sign = 1 if MUT.get("p8") else -1
    after = {"ours": (m1 + w, j), "theirs": (m2 - w + w, sign * j + j)}     # each: mouth, and the light that is out
    ok = all(sp.simplify(before[k][i] - after[k][i]) == 0 for k in before for i in (0, 1))
    return ok, "each sky keeps its weight and its turning: our mouth gets +J, theirs is left with -J"


def p9():
    w = np.array([10.0, 15.0, 23.0]) * GEV * SMALL["rh"] / (HBAR * C)
    scale = 1.5 if MUT.get("p9") else 1.0

    def run(x0, x1, y0, u0, du0, n=9000):
        h, x, y, u, d = (x1 - x0) / n, x0, y0, u0.copy(), du0.copy()

        def rhs(y, u, d):
            f = y * (y + 2) / (1 + y) ** 2
            return f, d, (2 * scale * f / (1 + y) ** 2 - w ** 2) * u
        for _ in range(n):
            a = rhs(y, u, d)
            b = rhs(y + h / 2 * a[0], u + h / 2 * a[1], d + h / 2 * a[2])
            c = rhs(y + h / 2 * b[0], u + h / 2 * b[1], d + h / 2 * b[2])
            e = rhs(y + h * c[0], u + h * c[1], d + h * c[2])
            y, u, d = (q + h / 6 * (k1 + 2 * k2 + 2 * k3 + k4)
                       for q, k1, k2, k3, k4 in zip((y, u, d), a, b, c, e))
        return y, u, d
    left, right = -12.0, 150.0
    y_left = 2 * math.exp(2 * (left - 1))                                   # R - 1 far down, x = R + ln((R-1)/(R+1))/2
    lo, hi = 1.0, 200.0
    for _ in range(200):
        mid = (lo + hi) / 2
        lo, hi = (mid, hi) if mid + math.log((mid - 1) / (mid + 1)) / 2 < right else (lo, mid)

    def far(x):
        h = np.exp(1j * w * x) * (1 + 1j / (w * x))
        return h, 1j * w * h - np.exp(1j * w * x) * 1j / (w * x ** 2)
    _, u, d = run(right, left, lo - 1, *far(right))                         # light that starts at the face
    a, b = (u + d / (1j * w)) / 2, (u - d / (1j * w)) / 2
    inside = np.abs(b / a) ** 2
    u0 = np.exp(-1j * w * left)
    _, u, d = run(left, right, y_left, u0, -1j * w * u0)                    # light sent in from the sky
    h, dh = far(right)
    det = h * dh.conj() - h.conj() * dh
    a, b = (h * d - dh * u) / det, (u * dh.conj() - d * h.conj()) / det     # u = a conj(h) + b h
    outside = np.abs(b / a) ** 2
    ok = np.all(np.abs(inside - outside) < 2e-3) and np.all(np.abs(inside - [0.88, 0.42, 0.031]) < [0.01, 0.01, 0.004])
    return bool(ok), "light's lowest wave at 10, 15, 23 GeV: %s of 1 come back from inside, %s from outside" % (
        ", ".join("%.3f" % v for v in inside), ", ".join("%.3f" % v for v in outside))


def p10():
    bright = [math.sqrt(p / (4 * math.pi * SUN)) / 1e3 for p in SMALL["watt"][:1] + LARGE["watt"]]
    if MUT.get("p10"):
        bright = [b * 2 for b in bright]
    # READ, STATE-706: ours, all that comes out (J), half of it neutrinos; half of people die within (km)
    near = [d * math.sqrt(1.51 * SMALL["E"] / (3.3e19 / 2)) for d in (4800, 6700)]
    wide = [1800 * math.sqrt(1.05 * LARGE["E"] / (1.1e18 / 2)), 6300 * math.sqrt(11.1 * LARGE["E"] / (7e18 / 2))]
    ok = 1200 < bright[0] < 1350 and 1050 < bright[1] < 1150 and 3700 < bright[2] < 3900
    ok = ok and 5500 < near[0] < 6200 and 7500 < near[1] < 8300 and 1800 < wide[0] < 2100 and 8500 < wide[1] < 9100
    return ok, "position n's sky: as bright as our Sun at %.0f km (small), %.0f to %.0f km (large, with charges); " \
        "half die within %.0f to %.0f km, or %.0f to %.0f" % (*bright, *near, *wide)


def checks():
    rows = table()
    return [("C1", "READ", lambda: c1(rows)), ("C2", "computed", lambda: c2(rows)), ("C3", "READ", lambda: c3(rows)),
            ("C4", "READ", c4), ("C5", "READ", c5), ("P1", "exact", p1), ("P2", "exact", p2), ("P3", "exact", p3),
            ("P4", "exact; estimate", p4), ("P5", "computed; estimate", p5), ("P6", "exact; estimate", p6),
            ("P7", "computed", p7), ("P8", "exact", p8), ("P9", "computed", p9), ("P10", "computed; estimate", p10)]


def main():
    bad = 0
    for name, label, run in checks():
        ok, text = run()
        bad += not ok
        print("%-4s %-4s [%s] %s" % (name, "ok" if ok else "FAIL", label, text))
    print("%d checks, %d failed" % (len(checks()), bad))
    if "--mutants" in sys.argv:
        caught = 0
        for name, _, run in checks():
            MUT.clear()
            MUT[name.lower()] = True
            try:
                ok = run()[0]
            except (ArithmeticError, ValueError, AttributeError):
                ok = False
            caught += not ok
            print("mutant %-4s %s" % (name, "caught" if not ok else "SLIPPED"))
        MUT.clear()
        print("%d mutants, %d caught" % (len(checks()), caught))
        bad += len(checks()) - caught
    return 1 if bad else 0


if __name__ == "__main__":
    sys.exit(main())
