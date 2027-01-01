#!/usr/bin/env python3
"""check_gaps_824.py: second reader's own code for GAPS-824.md (items 824 to 827).  Beside CHECK-GAPS-824.md.

COMPUTED here, by own roads: H1 to H8.  READ from the record (read only): the map, the rulings, B1-MATTER, MOVED-776.
TAKEN from the record: B* l = 6.026e18 T m (776), the README's r_h 8.5e-18; 2.1e-16 m and colour 1.03/r_h, b = 1.25.
TAKEN from CLAIM-824.md, not done again: its W2 (form 4) and V1 to V3 (form 5).
  sums     H1 the first-order part of light's stress in lines   H2 how fast each swing turns, by dimension
           H3 how large, and that it is 776's   H4 what a bare beam shows   H5 the bulk's part has no trace, any matter
           H6 our matter keeps its own books   H7 their mass through an empty bulk   H8 the walls' pushes look like mass
  record   R1 my sorting against the page's   R2 25 rows at random   R3 the count   R4 827's places, live or dated
           R5 every quote stands   R6 length and words
  python3 check_gaps_824.py [--selftest | --mutants]
"""
import glob
import html
import math
import os
import random
import re
import subprocess
import sys

import numpy as np
from lightline import unlit  # the line of item 1033 at the head of a page is not counted

sys.dont_write_bytecode = True
HERE = os.path.dirname(os.path.abspath(__file__))
MAP = "7ddbc1b691c5:research/warp-drive/docket68/"
REC = os.environ.get("REC68") or (glob.glob("/home/user/*/research/warp-drive/docket68") + [HERE])[0]
PLACES = [HERE, os.path.join(HERE, "..", "gaps"), os.path.join(HERE, "..", "claim"), REC, os.path.join(REC, "lemmas")]
C, G, HB, MU0 = 299792458.0, 6.6743e-11, 1.054571817e-34, 1.25663706212e-6
ELL, RH, BL, LINES = (0.667e-9, 10.607e-6), (8.5e-18, 2.1e-16), 6.026e18, 1.25


# ------------------------------------------------------------------ the sums
def eta(n):
    return np.diag([-1.0] + [1.0] * (n - 1))


def T1(F, f):
    """the part of light's stress of first order in f, over a still field F (both marks down)"""
    g = eta(len(F))
    return F @ g @ f.T + f @ g @ F.T - 0.5 * g * np.sum(F * (g @ f @ g))


def beam(n, e):
    k = np.zeros(n)
    k[0], k[1] = -1, 1
    v = np.zeros(n)
    v[2:] = e
    return np.outer(k, v) - np.outer(v, k)


def still(n, kind, rng):
    """still lines: 'mag' only space marks, 'el' only time marks, 'along' magnetic with no part across the beam"""
    F = np.triu(rng.normal(size=(n, n)), 1)
    F = F - F.T
    if kind == "el":
        F[1:, 1:] = 0
    else:
        F[0, :] = F[:, 0] = 0
    if kind == "along":
        F[1, :] = F[:, 1] = 0
    return F


def runs(T, trace=True):
    """what of a stress can set a wave of gravity going along the beam: across it, and without its trace"""
    S = T[2:, 2:].copy()
    return S - np.eye(len(S)) * np.trace(S) / len(S) if trace else S


def h1(m=0):
    """to first order gravity feels every swing where lines lie across, magnetic or electric; on the mean nothing"""
    rng, out = np.random.default_rng(1), {}
    for n in (4, 8):
        for kind in ("mag", "el", "along"):
            F = still(n, "along" if m and kind == "mag" else kind, rng)
            J = np.array([runs(T1(F, beam(n, e))).ravel() for e in np.eye(n - 2)])
            out[n, kind] = int((np.linalg.svd(J, compute_uv=False) > 1e-9).sum())
        F = still(n, "along", rng)
        out[n, "bend"] = np.abs(T1(F, beam(n, np.eye(n - 2)[0]))).max() > 1e-3
        F = still(n, "mag", rng)
        w = [T1(F, beam(n, math.cos(u) * np.eye(n - 2)[0])) for u in np.arange(16) * math.pi / 8]
        out[n, "mean"] = np.abs(np.mean(w, axis=0)).max()
    ok = all(out[n, k] == n - 2 for n in (4, 8) for k in ("mag", "el")) and all(
        out[n, "along"] == 0 and out[n, "bend"] and out[n, "mean"] < 1e-12 for n in (4, 8))
    return ok, (f"swings felt, 4D and 8D: magnetic {out[4, 'mag']}, {out[8, 'mag']}; electric {out[4, 'el']}, "
                f"{out[8, 'el']}; lines along the beam 0 (they bend, and set no wave going); mean over a wave 0")


def h2(m=0):
    """how fast a swing turns, along the lines' push p against across it: 1 in 4D, root 4/3 in 5D, root 5/3 in 8D"""
    got = []
    for n in (4, 5, 8):
        F = np.zeros((n, n))
        F[1, 2], F[2, 1] = 1, -1                                    # p = F.k lies along the first way across
        size = [np.linalg.norm(runs(T1(F, beam(n, e)), not m)) for e in np.eye(n - 2)[:2]]
        got.append(size[0] / size[1])
    want = [1.0, math.sqrt(4 / 3), math.sqrt(5 / 3)]
    return np.allclose(got, want), "ratio " + ", ".join(f"{x:.4f}" for x in got)


def h3(m=0):
    """the turn per metre from the first-order part is 776's; its size for the README's light in the record's lines"""
    rate = math.sqrt((4 if not m else 16) * math.pi * G / MU0) / C ** 2
    same = abs(rate - math.sqrt(3) / BL) / rate < 2e-3              # 776: root 3 x (B/B*) x (length/l)
    whole = math.pi / 2 / rate
    turned, ratio = [], []
    for ell, r in zip(ELL, RH):
        B = LINES * BL / ell
        turned.append((rate * B * 3 * r) ** 2)
        k = 1.03 / r
        u = HB * C * k * k / (2 * math.pi ** 2 * r * r)             # one quantum a wave, over the README's width
        ratio.append(2 * B / math.sqrt(2 * MU0 * u))
    ok = same and 5.4e18 < whole < 5.5e18 and 5e-15 < turned[0] < 1e-14 and 1e-20 < turned[1] < 3e-20
    ok = ok and 2e10 < ratio[0] < 3e10 and 8e8 < ratio[1] < 1.1e9
    return ok, (f"{rate:.4e} a T m, whole after {whole:.2e} T m; within 3 r_h {turned[0]:.0e}; {turned[1]:.0e} of it; "
                f"at each moment {ratio[0]:.1e}; {ratio[1]:.0e} times what the light weighs by itself")


def h4(m=0):
    """a bare beam: the shape has its brightness at each moment, so a straight swing shows its colour, a round one not"""
    u = np.linspace(0, 2 * math.pi, 64, endpoint=False)

    def bright(a, b):
        return np.array([(beam(4, [x, y]) @ eta(4) @ beam(4, [x, y]).T)[0, 0] for x, y in zip(a, b)])
    s1, s5 = bright(np.cos(u), 0 * u), bright(np.cos(5 * u), 0 * u)
    r1, r5 = bright(np.cos(u), np.sin(u)), bright(np.cos(5 * u), np.sin(5 * u) * (1.2 if m else 1))
    tone = [int(np.argmax(np.abs(np.fft.rfft(s - s.mean())))) for s in (s1, s5)]
    turned = np.abs(bright(np.cos(u), 0 * u) - bright(0 * u, np.cos(u))).max()
    ok = tone == [2, 10] and np.abs(r1 - r5).max() < 1e-12 and turned < 1e-12
    return ok, f"straight swings throb at {tone[0]} and {tone[1]} (twice the colour); round ones alike; which way: no"


def h5(m=0):
    """whatever matter lies on our plane, what the bulk's gravity adds to its shape has no trace (sides alike)"""
    rng, g, worst = np.random.default_rng(5), eta(4), 0.0
    for _ in range(50):
        lam, k2 = rng.uniform(1, 3), rng.uniform(0.5, 1.5)
        t = rng.normal(size=(4, 4)) * 0.3
        t = t + t.T
        L5 = -rng.uniform(1, 2)
        S = -lam * g + t
        trS = np.sum(g * S)
        K = -k2 / 2 * (S - trS * g / 3)
        KK, trK = np.sum(K * (g @ K @ g)), np.sum(g * K)
        R4 = 2 * L5 + (trK ** 2 - KK) * (-1 if m else 1)            # Gauss, with the bulk's law
        trt = np.sum(g * t)
        pi = np.sum(g * (-t @ g @ t / 4 + trt * t / 12 + g * np.sum(t * (g @ t @ g)) / 8 - g * trt ** 2 / 24))
        L4 = (L5 + k2 ** 2 * lam ** 2 / 6) / 2
        own = -4 * L4 + k2 ** 2 * lam / 6 * trt + k2 ** 2 * pi      # trace of the law on the plane, bulk part left out
        worst = max(worst, abs(-R4 - own))
    return worst < 1e-9, f"trace of the bulk's part: {worst:.0e} for 50 random kinds of matter"


def h6(m=0):
    """matter on our plane loses and gains nothing to the bulk's light: its books close by themselves, any amount"""
    rng, worst = np.random.default_rng(6), 0.0
    for _ in range(50):
        a, v, acc, mass = rng.uniform(1, 3), rng.uniform(0.1, 1), rng.normal(), rng.uniform(-0.5, 2)
        f, df = a * a - mass / a ** 2, 2 * a + 2 * mass / a ** 3
        s = math.sqrt(f + v * v)
        rho, p = 6 * s / a, -2 * (2 * s / a + (acc + df / 2) / s)
        drho = 6 * ((df * v + 2 * v * acc) / (2 * s * a) - s * v / a ** 2)
        gain = 0.1 * mass / a ** 4 if m else 0.0                    # mutant: matter fed by the bulk's light
        worst = max(worst, abs(drho + 3 * v / a * (rho + p) - gain))
    return worst < 1e-9, f"left over: {worst:.0e}, for bulk light above and below nought"


def h7(m=0):
    """a weak still shape without a trace: light bends three quarters of what the pull says (stones here: all)"""
    # R of -(1+2P)dt^2 + (1-2S)dx^2, to first order, is 2 lap(2S - P); on P = q r^2, S = s r^2 by own finite steps
    e, h = 1e-4, 1e-2

    def metric(x, q, s):
        r2 = float(np.dot(x[1:], x[1:]))
        return np.diag([-(1 + 2 * e * q * r2)] + [1 - 2 * e * s * r2] * 3)

    def scalar(q, s):
        x0 = np.array([0.0, 0.1, 0.0, 0.0])

        def gam(x):
            gi = np.linalg.inv(metric(x, q, s))
            d = np.array([(metric(x + h * u, q, s) - metric(x - h * u, q, s)) / (2 * h) for u in np.eye(4)])
            return 0.5 * np.einsum("ad,bcd->abc", gi, d + d.transpose(1, 0, 2) - d.transpose(1, 2, 0))
        g0 = gam(x0)
        dg = np.array([(gam(x0 + h * u) - gam(x0 - h * u)) / (2 * h) for u in np.eye(4)])
        ric = (np.einsum("aabc->bc", dg.transpose(0, 1, 2, 3)) - np.einsum("caba->bc", dg.transpose(0, 1, 2, 3)).T
               + np.einsum("aad,dbc->bc", g0, g0) - np.einsum("acd,dba->bc", g0, g0))
        return float(np.sum(np.linalg.inv(metric(x0, q, s)) * ric)) / e
    a, b = scalar(1, 0), scalar(0, 1)
    s = -a / b                                                      # the S that takes the trace away, for P = 1
    if m:
        s = 1.0
    bend = (1 + s) / 2
    return abs(s - 0.5) < 1e-2 and abs(bend - 0.75) < 1e-2, f"space part {s:.3f} of the pull's, light bends {bend:.3f}"


def h8(m=0):
    """no trace on a sheet with three more ways: what pushes along the hidden ways looks like rest mass from here"""
    rho, q = 1.0, np.array([1 / 3] * 3) if not m else np.zeros(3)
    p = (rho - q.sum()) / 3 * np.ones(3)
    seen = rho - p.sum()
    return abs(-rho + p.sum() + q.sum()) < 1e-12 and abs(seen - 1) < 1e-12 and p.max() < 1e-12, (
        f"weight 1, push here {p[0]:.0f}, trace here {seen:.0f}: a stone at rest")


# ------------------------------------------------------------------ the record
def at(p):
    """a page as it stood when this was written, for places given by line"""
    return subprocess.run(["git", "-C", os.path.dirname(HERE), "show", MAP + p], capture_output=True, check=True,
                          text=True, encoding="utf-8").stdout


def read(p):
    if p == "chainmap.html":                     # the map as it stood when this was written, not today's
        return at(p)
    for d in PLACES:
        if os.path.exists(os.path.join(d, p)):
            return unlit(open(os.path.join(d, p), encoding="utf-8").read())
    raise FileNotFoundError(p)


def norm(t):
    t = html.unescape(re.sub(r"</?[a-zA-Z][^<>]*>", "", t)).replace("’", "'").replace("“", '"').replace("”", '"')
    return re.sub(r"\s+", " ", re.sub(r"[*`|]", "", t)).strip()


def table():
    L = read("GAPS-824.tsv").rstrip("\n").split("\n")
    return [dict(zip(L[0].split("\t"), x.split("\t"))) for x in L[1:]]


COLS = ("weak", "middle", "strong_with_825")
# my own verdicts where they differ from the page's: start of the row's words, which file, column, mine
MINE = [("QB", "", "strong_with_825", "same", 2), ("I3s", "", "strong_with_825", "same", 2),
        ("I3s", "", "middle", "same", 2), ("What the README is written in", "", "strong_with_825", "same", 1),
        ("What holds a plane at its depth", "", "strong_with_825", "same", 1),
        ("What holds a universe's plane", "", "strong_with_825", "same", 1),
        ("What a turn does to light", "", "strong_with_825", "same", 1),
        ("Gravity turned round", "", "strong_with_825", "same", 1),
        ("a turned sign makes", "", "strong_with_825", "same", 1), ("What the light within", "", "weak", "same", 1),
        ("What the light within", "", "middle", "same", 1), ("What the light within", "", "strong_with_825", "same", 1),
        ("The primordial field's vacuum", "", "strong_with_825", "same", 1),
        ("the primordial field is a separate", "", "strong_with_825", "same", 1),
        ("there are two leaks", "", "strong_with_825", "same", 1), ("B7 formation", "", "strong_with_825", "easier", 1),
        ("MB", "", "middle", "same", 2), ("the bulk is filled with a magnetic", "", "middle", "same", 1),
        ("Whether a README in superposition", "", "middle", "same", 1), ("R1 one true", "", "middle", "same", 1)]
FORM4 = ["Why gravity is the shape of space", "one light cone for every front", "Deriving what the rows take",
         "The rulings that set the model", "Whether space has one shape"]
FORM5 = ["What the light within the bulk is", "matter cannot travel, only information", "What position n's mass does"]


def mine(m=0):
    T, moved = table(), set()
    bad = []
    for start, _, col, word, n in MINE:
        hit = [i for i, r in enumerate(T) if norm(r["thing"]).startswith(start) and r[col] != word]
        if len(hit) != n:
            bad.append((start, col, len(hit)))
        for i in hit:
            T[i][col] = word
            moved.add(i)
    return T, moved, bad


def r1(m=0):
    """my sorting: every row I move is there, and the sums of the page's table come out as I print them"""
    T, moved, bad = mine()
    old = table()
    alive = [i for i, r in enumerate(T) if not norm(r["thing"]).startswith("What makes the changes")]
    tally = {c: [sum(T[i][c] == w for i in alive) for w in ("closed", "easier", "same", "harder")] for c in COLS}
    notsame = sum(any(r[c] != "same" for c in (*COLS, "strong")) for r in old)
    for x in FORM4 + FORM5:
        if not any(norm(r["thing"]).startswith(x) for r in old):
            bad.append(x)
    page = norm(read("CHECK-GAPS-824.md"))
    if m:
        moved.add(-1)
    want = f"{len(moved)} of the {notsame}"
    sums = " ".join(f"{k} " + ", ".join(map(str, tally[c])) for k, c in
                    (("weak", "weak"), ("middle", "middle"), ("strong with 825", "strong_with_825")))
    bad += [x for x in (want, *[s for s in (f"{', '.join(map(str, tally[c]))}" for c in COLS)]) if x not in page]
    return not bad, f"{sums} (closed, easier, same, harder; {len(alive)} rows); moved {want} not all same; {bad}"


def r2(m=0):
    """25 rows at random, seed 824: how many are 'same' all along, and how often I differ"""
    old, (new, moved, _) = table(), mine()
    pick = sorted(random.Random(825 if m else 824).sample(range(len(old)), 25))
    plain = sum(all(old[i][c] == "same" for c in (*COLS, "strong")) for i in pick)
    differ = sum(i in moved for i in pick)
    return (plain, differ) == (24, 0), f"{plain} of 25 are 'same' all along; I differ in {differ}; rows {pick}"


KINDS = [("gravity", 1), ("light", 1), ("676's filling", 1), ("the heavy field", 1), ("the separate field", 6),
         ("the light field", 1), ("the four-index field", 1), ("the walls", 3)]
NOW = {"kinds": 8, "numbers": 9, "steps": 9}
COUNT = {"weak": (8, 9, 9), "middle": (8, 9, 9), "strong with 825": (8, 9, 11), "form 4": (8, 9, 9),
         "form 5": (8, 9, 9)}


def r3(m=0):
    """the count: the map says nine steps; the closed way was barred; ways to shake stay; 1/137 stands in two lists"""
    mp, gp = norm(read("chainmap.html")), read("gaps_824.py")
    ok = "Nine steps are taken as given" in mp and "so the two are one unknown (662)" in mp
    ok = ok and "Whether a hidden direction may close on itself: no (638, 641)" in mp
    ok = ok and "light's strength (or its ring)" in gp and "new: whole steps, and 1/137" in gp
    ok = ok and len(KINDS) == NOW["kinds"] + (1 if m else 0) and COUNT["strong with 825"][2] == NOW["steps"] + 2
    page = norm(read("CHECK-GAPS-824.md"))
    bad = [k for k, v in COUNT.items() if f"{k} {v[0]}, {v[1]}, {v[2]}" not in page]
    return ok and not bad, f"8 kinds, {sum(n for _, n in KINDS)} fields with their copies; {bad}"


MISSED = [("chainmap.html", 3641, "nothing found sets it (667)", "scales"),
          ("chainmap.html", 4429, "nothing we have sets the share", "since"),
          ("chainmap.html", 4470, "and what sets it is open", "since"),
          ("CONTAIN-639.md", 100, "What gives each cell its constant, and why it has the size it", ""),
          ("SECOND-640.md", 87, "What sets the share, and what holds it, are open", ""),
          ("FOURTH-663.md", 21, "Nothing sets that yet", "")]
LIVE, DATED = (793, 1016, 1074, 2852, 3637), (4145, 4161)


def r4(m=0):
    """827: the 23 places stand; five of the map's lie in its live parts, two in its dated one; six are missed"""
    rows = [x.split("\t") for x in read("ANSWERED-827.tsv").rstrip("\n").split("\n")[1:]]
    bad = [f"{r[0]}:{r[1]}" for r in rows
           if norm(r[2]) not in norm(" ".join(at(r[0]).split("\n")[int(r[1]) - 1:int(r[1]) + 3]))]
    L = read("chainmap.html").split("\n")

    def sec(n):
        return re.findall(r'id="(\w+)"', next(x for x in reversed(L[:n]) if "<section" in x))[0]
    bad += [n for n in LIVE if sec(n) == "since"] + [n for n in DATED if sec(n) != "since"]
    bad += [n for n in LIVE + DATED if str(n) not in [r[1] for r in rows]]
    for f, n, w, s in MISSED:
        near = norm(" ".join(at(f).split("\n")[n - 1 + (40 if m else 0):n + 3 + (40 if m else 0)]))
        if norm(w) not in near or (s and sec(n) != s) or any(r[0] == f and r[1] == str(n) for r in rows):
            bad.append((f, n))
    return not bad and len(rows) == 23, f"{len(rows)} listed, {len(MISSED)} missed; {bad}"


def r5(m=0):
    """every quote on my page stands in the record, the page under review or the claim page"""
    page = norm(read("CHECK-GAPS-824.md"))
    names = sorted(set(re.findall(r"[A-Z][A-Za-z0-9-]*\.md", page)) - {"CHECK-GAPS-824.md"})
    text = " ".join(norm(read(p)) for p in names + ["M-RULINGS-2026-10-03.md", "chainmap.html", "GAPS-824.tsv"])
    text = text.replace('"', "").lower()
    q = [x.strip(" .,;?:").lower() for x in re.findall(r'"([^"]*)"', page) if len(x) > 11]
    q += ["no such words here"] if m else []
    bad = [x for x in q if x not in text]
    return len(q) >= 10 and not bad, f"{len(q)} quotes; {bad[:4]}"


def r6(m=0):
    """at most 90 lines of 120 characters, the last part at most 8, no word that has no place here"""
    t = read("CHECK-GAPS-824.md")
    L = t.rstrip("\n").split("\n")
    long = [i + 1 for i, x in enumerate(L) if len(x) > (70 if m else 120)]
    low = (t + read("check_gaps_824.py")).lower()
    out = [w for w in ("cla" + "ude", "gp" + "t", "gem" + "ini", "op" + "us 5") if w in low]
    last = next(i for i, x in enumerate(L) if x.startswith("**For M, in plain words"))
    return len(L) <= 90 and not long and not out and len(L) - last <= 8, f"{len(L)} lines; {len(L) - last}; {long}"


CHECKS = [h1, h2, h3, h4, h5, h6, h7, h8, r1, r2, r3, r4, r5, r6]


def main():
    if "--mutants" in sys.argv:
        res = [(f.__name__.upper(), not f(1)[0]) for f in CHECKS]
        for n, c in res:
            print(f"{n:3} {'caught' if c else 'MISSED'}")
        print(f"{sum(c for _, c in res)} of {len(res)} wrong versions caught")
        return 0 if all(c for _, c in res) else 1
    res = [(f, *f()) for f in CHECKS]
    for f, ok, say in res:
        print(f"{f.__name__.upper():3} {'ok  ' if ok else 'FAIL'} {f.__doc__}\n         {say}")
    print(f"{sum(bool(r[1]) for r in res)} of {len(res)} hold")
    return 0 if all(r[1] for r in res) else 1


if __name__ == "__main__":
    sys.exit(main())
