#!/usr/bin/env python3
"""GAPS-824: would the claim of item 824 simplify the work and close gaps?  Checks for GAPS-824.md and its two tables.

COMPUTED here: S1 to S10, the sums that the verdicts lean on (own code, numpy).
READ from the record (read only): the map's open list, the pages quoted, the rows and rulings named.
RECALLED: the strength of light from a closed hidden way, alpha = 4 (l_P/R)^2, and its pole's weight, m_P/(4 sqrt alpha).
TAKEN from the record: the tube's bill, 44 to 85 half pushes x a^3 (LACK-769.md, 2; 62 at b = 1.25, BRIDGE-790.md, 2).
K1 to K9 hold the tables and the page against the record: each open point of the map has its row, each quote stands.

  python3 gaps_824.py              the numbers, and what 825 moves
  python3 gaps_824.py --selftest   one line a check
  python3 gaps_824.py --mutants    a wrong version of each check, which has to be caught
"""
import glob
import html
import math
import os
import re
import subprocess
import sys

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
MAP = "7ddbc1b691c5:research/warp-drive/docket68/"
PLACES = [HERE, os.path.dirname(HERE), os.path.join(os.path.dirname(HERE), "lit"),
          os.environ.get("REC68", ""), *glob.glob("/home/user/*/research/warp-drive/docket68")]
PLACES += [os.path.join(p, "lemmas") for p in PLACES]
C, G, HB, QE = 299792458.0, 6.6743e-11, 1.054571817e-34, 1.602176634e-19
EPS0, MU0, ME = 8.8541878128e-12, 1.25663706212e-6, 9.1093837e-31
LP, MP = math.sqrt(HB * G / C ** 3), math.sqrt(HB * C / G)
ALPHA = QE ** 2 / (4 * math.pi * EPS0 * HB * C)
ELL = (0.667e-9, 10.607e-6)          # the window: smallest, largest
L8 = (4.9e-27, 2.5e-25)              # the bulk's grain, LIGHT-823.md, 2
WORDS = ("closed", "easier", "same", "harder")
COLS = ("weak", "middle", "strong", "strong_with_825")


# ---------------------------------------------------------------- the sums
def basis(n):
    out = []
    for i in range(n):
        for j in range(i + 1, n):
            m = np.zeros((n, n))
            m[i, j], m[j, i] = 1, -1
            out.append(m)
    return out


def flat(n):
    return np.diag([-1.0] + [1.0] * (n - 1))


def stress(F, odd=False):
    """weight and push of the lines F, all that gravity feels of them (odd: a wrong law that feels which way they run)"""
    g = flat(len(F))
    A = F @ g @ F.T
    T = A - 0.25 * g * np.trace(g @ A)
    if odd:
        x = F @ np.ones(len(F))
        T = T + np.outer(x, np.ones(len(F))) + np.outer(np.ones(len(F)), x)
    return T


def rank_of_map(n, seed=1):
    rng = np.random.default_rng(seed)
    F0 = sum(rng.normal() * b for b in basis(n))
    J = np.array([(stress(F0 + 1e-4 * b) - stress(F0 - 1e-4 * b)).ravel() / 2e-4 for b in basis(n)])
    s = np.linalg.svd(J, compute_uv=False)
    return int((s > 1e-7 * s[0]).sum()), len(J)


def beam(n, swing):
    k, e = np.zeros(n), np.zeros(n)
    k[0], k[1] = 1, -1
    e[2:2 + len(swing)] = swing
    return np.outer(k, e) - np.outer(e, k)


def s1(m=False):
    """lines of any kind but a beam: the shape holds all but one angle of them in 4D, and all (but signs) in 8D"""
    r4, r8 = rank_of_map(4), rank_of_map(8)
    want = (5, 6) if not m else (6, 6)
    return (r4, r8) == (want, (28, 28)), f"held: {r4[0]} of {r4[1]} in 4D, {r8[0]} of {r8[1]} in 8D"


def s2(m=False):
    """turn all lines over at once and nothing in the shape changes; two fields over one another: the cross term turns"""
    rng = np.random.default_rng(2)
    d, x = 0.0, 0.0
    for n in (4, 8):
        F, H = (sum(rng.normal() * b for b in basis(n)) for _ in range(2))
        d = max(d, np.abs(stress(F, m) - stress(-F, m)).max())
        cross = [stress(F + s * H) - stress(F) - stress(H) for s in (1, -1)]
        x = max(x, np.abs(cross[0] + cross[1]).max() / np.abs(cross[0]).max())
    return d < 1e-12 and x < 1e-9, f"all turned: moves by {d:.0e}; one of two turned: the cross term turns, to {x:.0e}"


def s3(m=False):
    """a bare beam: swinging in a round, colour 1 or colour 5, one brightness: the same shape at every moment"""
    worst = 0.0
    for n in (4, 8):
        for u in np.linspace(0, 7, 40):
            a = beam(n, [math.cos(u), math.sin(u)])
            b = beam(n, [(1.1 if m else 1.0) * math.cos(5 * u), math.sin(5 * u)])
            worst = max(worst, np.abs(stress(a) - stress(b)).max())
    return worst < 1e-12, f"the stress differs by {worst:.0e}"


def s4(m=False):
    """the same beam in magnetic lines: the stress holds the swing itself, sign and all, to first order"""
    B = np.zeros((4, 4))
    if not m:
        B[1, 2], B[2, 1] = 1, -1
    out = []
    for sw in ([1, 0], [0, 1]):
        f = beam(4, sw)
        out.append(np.abs(stress(B + 1e-4 * f) - stress(B - 1e-4 * f)).max() / 2e-4)
    return min(out) > 0.5, f"part of the stress that goes with the swing: {out[0]:.2f}, {out[1]:.2f} (no lines: 0)"


def s5(m=False):
    """what is alike at every speed has one stress only, a number times the metric: a constant, and it doesn't stream"""
    counts = []
    for n in (4, 8):
        S = []
        for i in range(n):
            for j in range(i, n):
                q = np.zeros((n, n))
                q[i, j] = q[j, i] = 1
                S.append(q)
        gens = [flat(n) @ w for w in basis(n) if not m or not w[0].any()]      # mutant: turns only, no speeds
        M = np.vstack([np.array([(L.T @ q + q @ L).ravel() for q in S]).T for L in gens])
        counts.append(len(S) - int((np.linalg.svd(M, compute_uv=False) > 1e-9).sum()))
    return counts == [1, 1], f"such stresses: {counts[0]} in 4D, {counts[1]} in 8D"


def s6(m=False):
    """one extra term in the bulk's law: gravity's parts on three cones (RULED-PROOF.md, 3), light's off spin two's"""
    A = 1.0 if m else 1.01
    cT, cV, cS = 3 - 2 * A, A, 2 * A - 1
    ok = abs(2 * (cT - 1) + 2 * (cV - 1) + (cS - 1)) < 1e-12 and abs(cT - cV) > 1e-6
    return ok, f"A = {A}: speeds squared {cT:.3f}, {cV:.3f}, {cS:.3f}"


def half_push(ell):
    return 3 * C ** 4 / (4 * math.pi * G * ell ** 2) / 2


def tube(ell, b=1.25, bill=62.0):
    """the record's tube with one step of electric charge on its lines: throat in m, energy in J"""
    a = math.sqrt(QE / (4 * math.pi * math.sqrt(EPS0 * half_push(ell)) * b))
    return a, bill * half_push(ell) * a ** 3


def lines_in_tube(ell, l5, N, b):
    a = (2 * N * math.log(2) / math.pi ** 2) ** (1 / 3) * l5
    return 4 * math.pi * a * a * b * math.sqrt(MU0 * half_push(ell)) / (2 * math.pi * HB / QE)


def s7(m=False):
    """an electron as a mouth with one step of charge: in plain space, and in the record's own tube (estimate)"""
    plain = math.sqrt(ALPHA) * MP / ME
    heavy = [tube(e)[1] / (ME * C * C) for e in ELL]
    thr = [tube(e)[0] for e in ELL]
    n = [lines_in_tube(ELL[0], 5.585e-27, 2.5e28 * (100 if m else 1), b) for b in (1.0, 1.5)]
    ok = 2.0e21 < plain < 2.1e21 and 3e8 < heavy[0] < 4e8 and 2.5e6 < heavy[1] < 3.2e6
    ok = ok and 1.3e9 < n[0] < 1.5e9 and 2.0e9 < n[1] < 2.2e9          # the record: 1.4e9 to 2.1e9 lines
    return ok, (f"too heavy by {plain:.2e} (plain), {heavy[0]:.1e}; {heavy[1]:.1e} (our tube, throat {thr[0]:.1e}; "
                f"{thr[1]:.1e} m); the record's own lines come back: {n[0]:.1e} to {n[1]:.1e}")


def s8(m=False):
    """the pole of a closed hidden way at light's strength, against the record's 410 TeV"""
    w = MP * C ** 2 / QE / 1e9 / (4 * math.sqrt(1.0 if m else ALPHA))
    return 3.5e19 < w < 3.7e19 and 8e13 < w / 4.1e5 < 9.5e13, f"{w:.1e} GeV, {w / 4.1e5:.0e} of the record's"


def s9(m=False):
    """light as motion round a closed hidden way: the ring it takes, its charge's weight, its strength at every depth"""
    ring = 2 * LP / math.sqrt(ALPHA)
    under = [x / ring for x in L8]
    weak = [ALPHA / (4 * (LP / x) ** 2) for x in L8]
    # powers of the stretch: root of the metric 8, the ring squared 2, two metrics turned over -4; gravity: 8 - 2
    light, grav = 8 + 2 - 4 + (1 if m else 0), 8 - 2
    kk = HB / (ring * C) / ME
    ok = light == grav and 3.7e-34 < ring < 3.9e-34 and 1.2e7 < under[0] < 1.4e7 and 6e8 < under[1] < 7e8
    ok = ok and 1.0e21 < kk < 1.1e21 and 1.6e14 < weak[0] < 1.8e14 and 4.2e17 < weak[1] < 4.5e17
    return ok, (f"ring {ring:.1e} m, {under[0]:.1e}; {under[1]:.1e} times under the grain; a ring of one grain gives "
                f"light {weak[0]:.1e}; {weak[1]:.1e} times too weak; its charge: {kk:.1e} electrons; {light} = {grav}")


def s10(m=False):
    """if the shape gives the light back, one shape can't go with light here and light there"""
    here, there = np.zeros((2, 4, 4)), np.zeros((2, 4, 4))
    here[0], there[0 if m else 1] = beam(4, [1, 0]), beam(4, [1, 0])
    d = np.abs(np.array([stress(x) for x in here]) - np.array([stress(x) for x in there])).max()
    return d > 0.5, f"what the two shapes answer to differs by {d:.1f}"


# ---------------------------------------------------------------- the record
def at(p):
    """a page as it stood when this was written, for places given by line"""
    return subprocess.run(["git", "-C", os.path.dirname(HERE), "show", MAP + p], capture_output=True, check=True,
                          text=True, encoding="utf-8").stdout


def read(p):
    if p == "chainmap.html":                     # the map as it stood when this was written, not today's
        return at(p)
    for d in PLACES:
        if os.path.exists(os.path.join(d, p)):
            return open(os.path.join(d, p), encoding="utf-8").read()
    raise FileNotFoundError(p)


def norm(t):
    t = html.unescape(re.sub(r"</?[a-zA-Z][^<>]*>", "", t)).replace("’", "'").replace("“", '"').replace("”", '"')
    return re.sub(r"\s+", " ", re.sub(r"[*`|]", "", t)).strip()


def table(name="GAPS-824.tsv"):
    L = read(name).rstrip("\n").split("\n")
    head = L[0].split("\t")
    return [dict(zip(head, x.split("\t"))) for x in L[1:]]


def section(name):
    t = read("chainmap.html")
    i = t.index(f'id="{name}"')
    i = t.rfind("<section", 0, i)
    return t[i:t.index("</section>", i)]


def map_points():
    """every open point of the map: rows of its table, points of its lists, cards without a list, next, the story"""
    out = []
    o = section("open")
    cut = o.index("</table>")
    for r in re.findall(r"<tr>(.*?)</tr>", o[:cut], re.S):
        if "<th" not in r:
            out.append(("map:open", norm(re.sub(r"</td>.*", "", r, flags=re.S))))
    rest = o[cut:]
    rest = rest[:rest.index("What was open here and is answered")]
    for card in re.split(r'(?=<div class="card)', rest)[1:]:
        lis = re.findall(r"<li>(.*?)</li>", card, re.S)
        h = re.search(r"<h3[^>]*>(.*?)</h3>", card, re.S)
        if not lis and h:
            out.append(("map:open", norm(h.group(1))))
        out += [("map:open", norm(x)) for x in lis]
    n = section("now")
    a = n.index('id="next"')
    out += [("map:next", norm(x)) for x in re.findall(r"<li>(.*?)</li>", n[a:n.index("<h3", a)], re.S)]
    out += [("map:explain", norm(y)) for y in re.findall(r"<li[^>]*>(.*?)</li>", section("explain"), re.S)]
    return out


def k1(m=False):
    """every open point of the map has just one row, and no row is without its point"""
    pts, rows = map_points(), [r for r in table() if r["where"].startswith("map:")]
    if m:
        rows = rows[:-1]

    def same(r, p):
        return r["where"] == p[0] and p[1].startswith(norm(r["thing"]))
    miss = [p[1][:40] for p in pts if sum(same(r, p) for r in rows) != 1]
    lone = [r["thing"][:40] for r in rows if sum(same(r, p) for p in pts) != 1]
    return not miss and not lone and len(pts) == len(rows), f"{len(pts)} points, {len(rows)} rows; {(miss + lone)[:3]}"


PAIRS = [("QB: quantum", "QB the quantum"), ("MB, the bulk", "MB the bulk"), ("MB, the bulk", "the bulk is filled"),
         ("B8, one", "B8 the bulk"), ("What holds a plane", "What holds a universe"), ("RL, the", "RL the README"),
         ("I3s, I3", "I3s our"), ("SETTLEs, SETTLEa", "SETTLEs the"), ("Like sides", "O3 the corridor"),
         ("What holds the lines", "What could hold the lines"), ("What the three walls", "the bulk is 8D"),
         ("Which universes sit next to us, and how", "Which universes sit next to us, and what"),
         ("How one plane's values", "What keeps the two planes apart, and how"),
         ("How the tube opens", "How the tube opens")]


def k2(m=False):
    """each verdict is one of the four words; one question has one verdict wherever it stands"""
    T = table()
    bad = [r["thing"][:30] for r in T if any(r[c] not in WORDS for c in COLS) or len(r["why"]) < 5]
    for a, b in PAIRS:
        A, B = ([[r[c] for c in COLS] for r in T if r["thing"].startswith(x)] for x in (a, b))
        if m and a == "MB, the bulk":
            B = [["closed"] * 4]
        if not A or not B or A[0] != B[-1]:
            bad.append(a)
    return not bad, f"{len(T)} rows, {len(PAIRS)} pairs; {bad[:3]}"


def k3(m=False):
    """what a row calls open stands so, word for word, where the row says (outside the map)"""
    bad = [r["thing"][:40] for r in table() if not r["where"].startswith("map:")
           and norm(r["thing"] + ("x" if m else "")) not in norm(read(r["where"]))]
    return not bad, f"{bad[:3]}"


def k4(m=False):
    """every quote in the page stands in the record"""
    page = norm(read("GAPS-824.md"))
    names = sorted(set(re.findall(r"[A-Z][A-Za-z0-9-]*\.md", page)) - {"GAPS-824.md"})
    text = " ".join(norm(read(p)) for p in names + ["M-RULINGS-2026-10-03.md", "chainmap.html"]).replace('"', "").lower()
    q = [x.strip(" .,;?").lower() for x in re.findall(r'"([^"]{12,}?)"', page)]
    if m:
        q.append("light is gravity's rest state and this is proved")
    bad = [x for x in q if x not in text]
    return len(q) >= 12 and not bad, f"{len(q)} quotes; {bad[:3]}"


def k5(m=False):
    """every sum and every page that a row names is there"""
    bad = []
    for r in table():
        for x in re.split(r"[;,]\s*", r["by"] + ("; NOPAGE-999.md" if m else "")):
            if re.fullmatch(r"S\d+", x):
                if x.lower() not in globals():
                    bad.append(x)
                continue
            try:
                read(x)
            except FileNotFoundError:
                bad.append(x)
    return not bad, f"{sorted(set(bad))[:3]}"


def tally(where=None):
    T = [r for r in table() if where in (None, r["where"]) and r["answered_827"] != "answered (827)"]
    return len(T), {c: {w: sum(r[c] == w for r in T) for w in WORDS} for c in COLS}


def k6(m=False):
    """the page's counts are the table's (points that 827 answers left out)"""
    page = norm(read("GAPS-824.md"))
    (n, t), (n1, t1) = tally(), tally("map:open")
    bad = [w for w in WORDS
           if f"{w} " + " ".join(f"{t1[c][w]} ({t[c][w] + (1 if m else 0)})" for c in COLS) not in page]
    moved = sum(r["strong"] != r["strong_with_825"] for r in table())
    bad += [x for x in (f"{n1} points of the map's open list ({n} rows in all)", f"moves {moved} rows") if x not in page]
    return not bad, f"open list {n1}, all {n}; 825 moves {moved}; {bad}"


# what the model has now, and under each strength: weak, middle, strong, strong with 825
A1 = (1, 1, 1, 1)
FIELDS = [
    ("gravity", "WAVE-753.md", "is free to run is 20 kinds of wave", *A1),
    ("our light", "FIELD-PROOF.md", "Light is kept", 1, 1, 0, 1),                # X: its ways to shake stay
    ("676's filling", "FIELD-PROOF.md", "The bulk on both sides is filled with condensed magnetic charge", 1, 1, 0, 1),
    ("the heavy field", "HEAVY-659.md", "One field with no direction and no charge", *A1),
    ("the separate field, six copies", "COPIES-667.md", "three walls times two", *A1),
    ("the light field", "LIGHTLAW-665.md", "The light field is an angle", *A1),
    ("the field of each cell's push", "HEAVY-659.md", "held by a four-index field", *A1),
    ("the three walls", "MAGNET-754.md", "It takes a field for each wall", *A1)]
NUMBERS = [
    ("gravity's strength", "WAVE-753.md", "gives our strength of gravity", *A1),
    ("light's strength (or its ring)", "BRIDGE-790.md", "light's strength", *A1),
    ("the dark energy", "chainmap.html", "It is measured. It cannot be derived", *A1),
    ("the bulk's depth", "chainmap.html", "gravity's leak, is held to a window and derived by nothing", *A1),
    ("the walls' reach", "chainmap.html", "which alone sets their reach", *A1),
    ("the heavy field's strength", "chainmap.html", "Between about 0.001 and 3", *A1),
    ("the leaks' swing", "chainmap.html", "This is the main unknown between us and", *A1),
    ("the light field's reach", "LIGHTLAW-665.md", "Where the light field is now, and its reach", *A1),
    ("the step of a plane's push", "chainmap.html", "how big a step is", *A1)]
STEPS = [("given now: " + x, "chainmap.html", y, *A1) for x, y in (
    ("QB", "QB: quantum mechanics where space is bent"), ("SOURCE", "SOURCEs, SOURCE: how the shell"),
    ("I3", "I3s, I3: that the hole's information"), ("SETTLE", "SETTLEs, SETTLEa: that a hole just formed"),
    ("MB", "MB, the bulk's magnetic field"), ("B7, I1", "B7, I1, the sharing"), ("B8", "B8, one light cone"),
    ("like sides", "Like sides (684, 694, 705)"), ("RL", "RL, the README's release"))] + [
    ("new: the shape gives light back whole, beams too", "", "", 0, 0, 0, 0),  # X: shown false, a limit
    ("new: a hidden way closes on itself", "", "", 0, 0, 1, 0),
    ("new: its ring lies far under the grain", "", "", 0, 0, 1, 0),
    ("new: gravity's rest state has lines in it", "", "", 0, 0, 0, 1),
    ("new: whole steps, and 1/137", "", "", 0, 0, 0, 0),                       # X: among the numbers
    ("new: an electron far too light for it", "", "", 0, 0, 1, 1)]


def count(L):
    return [sum(1 for x in L if not x[0].startswith("new"))] + [sum(x[i] for x in L) for i in (3, 4, 5, 6)]


def k7(m=False):
    """the count of fields, numbers and steps: each has its place in the record, and the page has the sums"""
    bad = [x[0] for L in (FIELDS, NUMBERS, STEPS) for x in L if x[1] and norm(x[2]) not in norm(read(x[1]))]
    page = norm(read("GAPS-824.md"))
    got = {"kinds of field": count(FIELDS), "numbers to be measured": count(NUMBERS),
           "steps taken as given": count(STEPS)}
    for k, v in got.items():
        v = [v[0] + (1 if m else 0)] + v[1:]
        if f"{k} " + " ".join(map(str, v)) not in page:
            bad.append(k)
    return not bad, f"{got}; {bad}"


def k8(m=False):
    """length, words to keep out, the last part"""
    t = read("GAPS-824.md")
    L = t.rstrip("\n").split("\n")
    long = [i + 1 for i, x in enumerate(L) if len(x) > (60 if m else 120)]
    low = (t + read("GAPS-824.tsv") + read("ANSWERED-827.tsv") + read("gaps_824.py")).lower()
    out = [w for w in ("cla" + "ude", "gp" + "t", "gem" + "ini", "nothing " + "but gravity", "only an app" + "earance")
           if w in low]
    last = next(i for i, x in enumerate(L) if x.startswith("**For M, in plain words"))
    return len(L) <= 125 and not long and not out and len(L) - last <= 8, f"{len(L)} lines; {long[:4]} {out}"


def k9(m=False):
    """827: each point that M has answered stands where ANSWERED-827.tsv says, at that line"""
    bad, T = [], table("ANSWERED-827.tsv")
    for r in T:
        L, i = at(r["file"]).split("\n"), int(r["line"]) - (0 if not m else 9)
        if norm(r["words"]) not in norm(" ".join(L[i - 1:i + 3])):
            bad.append(f"{r['file']}:{r['line']}")
    n = sum(r["answered_827"] != "" for r in table())
    return not bad and n >= 6, f"{len(T)} places, {n} rows marked; {bad[:3]}"


CHECKS = [s1, s2, s3, s4, s5, s6, s7, s8, s9, s10, k1, k2, k3, k4, k5, k6, k7, k8, k9]


def main():
    arg = sys.argv[1] if len(sys.argv) > 1 else ""
    if arg == "--mutants":
        res = [(f.__name__.upper(), not f(True)[0]) for f in CHECKS]
        for n, c in res:
            print(f"{n:4} {'caught' if c else 'MISSED'}")
        print(f"{sum(c for _, c in res)} of {len(res)} wrong versions caught")
        return 0 if all(c for _, c in res) else 1
    res = [(f, *f()) for f in CHECKS]
    for f, ok, say in res:
        print(f"{f.__name__.upper():4} {'ok  ' if ok else 'FAIL'} {f.__doc__.splitlines()[0]}\n          {say}")
    print(f"{sum(bool(r[1]) for r in res)} of {len(res)} hold")
    if arg != "--selftest":
        for r in table():
            if r["strong"] != r["strong_with_825"]:
                print("825 moves", r["where"], "|", r["thing"], "|", r["strong"], "->", r["strong_with_825"])
    return 0 if all(r[1] for r in res) else 1


if __name__ == "__main__":
    sys.exit(main())
