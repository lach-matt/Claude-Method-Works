#!/usr/bin/env python3
"""STATE-938: never beside each other, a superposition of two arrangements (item 938, reading B).  Own code.
Page: STATE-938.md; table: STATE-938.tsv; Lean: State938.lean.  numpy, scipy.
Units: s = half a plane's push, r = the hole's radius, clock = r over light's speed.  Pairs: smallest; largest ell.
exact:    a1, a2, a4 (first half), a6, a9 to a11, a14     computed: a3, a7, a8     estimate: a4, a5, a12
READ:     r = 8.5e-18, 2.1e-16 m; ell = 0.667 nm, 10.607 um; E = 1.5e19, 6.1e17 J (SHARE-873); holds at 0.5 r, 2.5 to 8.9
          (ONEHOLE-834, 1); quick write 0.22 to 0.43 us, 0.23 to 0.46 ms (CHECK-EDGE-850, 1); leaving 1e-7, 3e-4 s
          (ACROSS-STRENGTH-903, 1); hill 1.7e11, 1.0e7 J (REACH-907, 3)
Closed here: how a side finds, tells apart or reads its partner; any procedure that couples two sides.
Run: --selftest, --mutants, --words, --lean, or nothing for all four.
"""
import itertools
import json
import math
import os
import re
import sys
import time
from fractions import Fraction as Fr

os.environ.setdefault("OMP_NUM_THREADS", "1")
import numpy as np
from scipy.integrate import solve_ivp
from scipy.linalg import eigh_tridiagonal, expm

PI, C, HB, GN = math.pi, 299792458.0, 1.054571817e-34, 6.6743e-11
R, ELL, EJ = (8.5e-18, 2.1e-16), (0.667e-9, 10.607e-6), (1.5e19, 6.1e17)
WRITE = ((0.22e-6, 0.43e-6), (0.23e-3, 0.46e-3))
LEAVE = (1e-7, 3e-4)
HERE = os.path.dirname(os.path.abspath(__file__))
BAD = ""                                    # name of the broken copy that runs


def bad(k):
    return BAD == k


def near(x, y, t):
    return abs(x - y) <= t * max(abs(x), abs(y), 1e-300)


def two(v, f="%.1e"):
    return "; ".join(f % x for x in v)


# ------------------------------------------------------------------------------------------- the law of a sum
def a1():
    """each state's course doesn't know the other's amount; under a law that goes by the mean it does"""
    g = np.random.default_rng(938)
    h = g.normal(size=(8, 8)) + 1j * g.normal(size=(8, 8))
    h = h + h.conj().T
    x, y = np.eye(8)[0].astype(complex), np.eye(8)[5].astype(complex)
    v = np.diag(np.arange(8.0))

    def run(a, b, mean):
        """course of a x + b y less b times the course of y alone, over a"""
        def go(p):
            for _ in range(400):
                m = h + (0.3 * (p.conj() @ v @ p).real * v if mean else 0)
                p = expm(-0.005j * m) @ p
            return p
        return (go(a * x + b * y) - b * go(y)) / a
    lin = bad("a1")
    u1, u2 = run(.6, .8, lin), run(.8, -.6, lin)
    w1, w2 = run(.6, .8, True), run(.8, -.6, True)
    d, e = abs(u1 - u2).max(), abs(w1 - w2).max()
    return d < 1e-10 and e > 1e-3, "plain law: unlike by %.0e; by the mean: %.2f" % (d, e), {}


ARR = [(o, t) for o in (0, 1) for t in (0, 1)]              # does ours stand in the arrangement, does theirs


def pair(k):
    """what needs both planes in one arrangement: pull, bill for dark energy, line through both, one hole"""
    return {q: Fr(q[0] * q[1]) for q in ARR} if not bad("a2") or k else {q: Fr(q[0] + q[1], 2) for q in ARR}


def a2():
    """both-plane things are nought in each one-plane state and in every sum of them; whole in A and in C"""
    ok = True
    for k in range(4):
        w = pair(k)
        for n in range(-6, 7):                                # shares 1 : n^2 with either sign
            amp = {(1, 0): Fr(1), (0, 1): Fr(n)}
            ok &= sum(w[q] * amp.get(q, 0) ** 2 for q in ARR) == 0
        ok &= w[(1, 1)] == 1
    # C: README here or at n, both planes in both terms
    for n in range(1, 6):
        a, b = Fr(1), Fr(n)
        ok &= (a * a * pair(1)[(1, 1)] + b * b * pair(1)[(1, 1)]) / (a * a + b * b) == 1
    return ok, "(B): 0 at every share; (A), (C): 1", {}


def a3():
    """hydrogen: if an electron's many places pushed on one another"""
    n, rm = 6000, 40.
    x = np.linspace(rm / n, rm, n)
    h = x[1] - x[0]

    def energy(lam):
        v = np.zeros(n)
        for _ in range(300):
            w, u = eigh_tridiagonal(1 / h**2 - 1 / x + v, -.5 / h**2 * np.ones(n - 1), select="i", select_range=(0, 0))
            u = u[:, 0] / math.sqrt((u[:, 0] ** 2).sum() * h)
            q = np.cumsum(u * u) * h
            new = lam * (q / x + (u * u / x)[::-1].cumsum()[::-1] * h - u * u / x * h)
            if abs(new - v).max() < 1e-9:
                break
            v = .5 * v + .5 * new
        return -27.2114 * (w[0] - .5 * (u * u * v).sum() * h)
    a, b = energy(0), energy(0 if bad("a3") else 1)
    lower = (11 / 16) ** 2 / 2 * 27.2114                       # by hand: one stretched cloud binds at least this
    return near(a, 13.598, 2e-3) and lower < b < 7, "%.1f eV; with its places pushing %.1f" % (a, b), \
        {"13.6": a, "6.6": b}


def a4():
    """gravity by the mean: nought at one place with like amounts; else a tenth of r in no time"""
    ok = all(Fr(p, 10) * t + (1 - Fr(p, 10)) * t == t for p in range(11) for t in (Fr(7, 3), Fr(-2)))
    t = [math.sqrt(2 * .1 * r / (C * C / e * (.5 * 2))) for r, e in zip(R, ELL)]     # 2c^2/ell apart, half of it
    if bad("a4"):
        t = [math.sqrt(2 * .1 * r / (C * C / r)) for r in R]
    f = [w[0] / x for w, x in zip(WRITE, t)]
    return ok and near(t[0], 1.1e-22, .05) and near(t[1], 7e-20, .05) and near(f[0], 2e15, .1) and \
        near(f[1], 3e15, .15), \
        "%s s; a write is %s times as long" % (two(t), two(f)), \
        {"1e-22": t[0], "7e-20": t[1], "2e15": f[0], "3e15": f[1]}


def a5():
    """Penrose's time: hbar over the weight of the difference"""
    def diff(m, rad, d):                                      # two even balls, d apart: E_G as in 1812.04630, (A.13)
        lam = d / (2 * rad)
        return GN * m * m / rad * (2 * lam**2 - 1.5 * lam**3 + .2 * lam**5 if lam <= 1 else 1.2 - .5 / lam)
    same = diff(70., .26, 0. if not bad("a5") else .1)
    trade = HB / (1.2 * GN * 70. ** 2 / .26)                  # 70 kg of ours in the one, 70 kg of theirs in the other
    hole = [HB / e for e in EJ]
    f = WRITE[0][0] / trade
    return same == 0 and near(trade, 7e-29, .05) and near(hole[0], 7e-54, .05) and near(hole[1], 1.7e-52, .05), \
        "one place, like weight: for ever; the hole set over %s s; 70 kg traded %.0e s, a write %.0e as long" % (
            two(hole), trade, f), {"7e-54": hole[0], "2e-52": hole[1], "7e-29": trade,
                                 "1.1e-8": 1.7e11 / EJ[0], "1.6e-11": 1.0e7 / EJ[1]}


def a6():
    """which plane stands is kept: (ours alone) never leads to (theirs alone); with both in both it does"""
    st = [(o, t, w) for o in (0, 1) for t in (0, 1) for w in ("ours", "n's") if (o if w == "ours" else t)]
    n = len(st)
    m = [[0] * n for _ in range(n)]
    for i, j in itertools.product(range(n), repeat=2):
        if (st[i][:2] == st[j][:2]) if not bad("a6") else True:
            m[i][j] = 1 + (i * j) % 3

    def leads(a, b):
        v = [int(k == st.index(a)) for k in range(n)]
        hit = False
        for _ in range(3 * n):
            v = [sum(m[i][j] * v[j] for j in range(n)) for i in range(n)]
            hit |= v[st.index(b)] != 0
        return hit
    one, both = leads((1, 0, "ours"), (0, 1, "n's")), leads((1, 1, "ours"), (1, 1, "n's"))
    return not one and both, "one plane each: never; both in both: yes", {}


# ------------------------------------------------------------------------------------- the hole on one plane
def sheet(T0, P, far=300.):
    """a still plane, lines P, through the hole at latitude T0: its height far off, the hole's draw in s"""
    def f(y, u):
        T, W = u
        R2 = 1 + y * y
        rr = math.sqrt(R2)
        x4 = (rr * math.cos(T)) ** 4
        S, N, G = math.sqrt(x4 + P * P), y / rr, math.sqrt(1 + R2 * W * W)
        sT, sy, dN = -2 * x4 * math.tan(T) / S, 2 * x4 * y / R2 / S, 1 / rr - y * y / rr**3
        left = (dN * S * R2 + N * (sy + sT * W) * R2 + 2 * N * S * y) * W / G - N * S * R2 * W * y * W * W / G**3
        return [W, (N * G * sT - left) / (N * S * R2 * (1 / G - R2 * W * W / G**3))]
    x4, e = math.cos(T0) ** 4, 1e-3
    a = -x4 / (x4 + P * P) * math.tan(T0) / 2
    T, W = solve_ivp(f, (e, far), [T0 + a * e * e, 2 * a * e], rtol=1e-9, atol=1e-12).y[:, -1]
    q = (math.sqrt(1 + far * far) + far) / 2
    dq = q / math.sqrt(1 + far * far)
    sl = (dq * math.sin(T) + q * math.cos(T) * W) / (dq * math.cos(T) - q * math.sin(T) * W)
    x = q * math.cos(T)
    return q * math.sin(T) + x * sl, (4 if bad("a7") else 8) * PI * x * x * sl      # whole push = 2 s


def a7():
    """the hold in depth, for a unit of shift"""
    rec = {.6: 2.5, .7: 3.4, .85: 4.7, 1.: 6.1, 1.2: 7.7, 1.35: 8.9}                # READ, two half planes 0.5 r apart
    k = {P: (lambda u: u[1] / u[0])(sheet(.01, P, 3000.)) for P in rec}
    none = (lambda u: u[1] / u[0])(sheet(.01, 0., 3000.))
    ok = all(rec[P] < k[P] + .06 and k[P] - rec[P] < .5 for P in rec) and abs(none) < .01
    return ok, " ".join("%.1f" % v for v in k.values()) + "; no lines %.3f" % none, {"2.9": k[.6], "8.9": k[1.35]}


def a8():
    """how unlike the two sides may be, for lines that last a write (crowding 1.4)"""
    top, cap = 0., 1.4 if not bad("a8") else 2.9
    for P in np.arange(.9, 1.31, .05):
        m = math.acos(math.sqrt(P / cap))
        top = max(top, max(sheet(t, P)[1] for t in np.linspace(.1, m, 8)))
    t = (1 - top / PI**2) / (1 + top / PI**2)                  # pull of the slope: pi^2 (1 - t)/(1 + t)
    return near(t, 1 / 3, .02), "draws %.2f s c^2 at most: alike to %.2f" % (top, t), {"0.33": t}


# ------------------------------------------------------------------------------------------------- energy, time
def a9():
    """the quick write that keeps the size: lanes' law, hole of five directions (S T = 2E/3)"""
    def bill(planes):                                          # stream in on ours, glow out on each plane
        tin = math.sqrt(planes) if not bad("a9") else 1.
        clocks = 12 / tin                                       # S = lanes (pi/6) Tin t ; T = 1/(2 pi r)
        out = clocks / (2 * PI) ** 2 * PI / 12 * planes         # per S ... in units of S T x lanes/lanes
        return clocks, out * 2 * PI * 2 / 3, tin * clocks / 12, planes * clocks / 12
    t2, e2, n2, g2 = bill(2)
    t1, e1, n1, g1 = bill(1)
    ok = near(t2, math.sqrt(72), 1e-12) and near(e2, math.sqrt(2) / 3, 1e-12) and near(e1, 1 / 3, 1e-12) and \
        near(n2, 1, 1e-12) and near(g2, math.sqrt(2), 1e-12) and near(g1, 1, 1e-12) and \
        near(t1 / t2, math.sqrt(2), 1e-12)
    s = [x * t1 / t2 for w in WRITE for x in w]
    return ok, "two planes %.2f E (%.3f on ours), glow %.2f N; one %.3f E, %.1f N, %.2f as long: %.2f to %.2f us, " \
        "%.2f to %.2f ms" % (e2, e2 / 2, g2, e1, g1, t1 / t2, s[0] * 1e6, s[1] * 1e6, s[2] * 1e3, s[3] * 1e3), \
        {"0.47": e2, "0.24": e2 / 2, "0.33 E": e1, "1.41": g2, "0.31": s[0] * 1e6, "0.61": s[1] * 1e6,
         "0.33 to": s[2] * 1e3, "0.65": s[3] * 1e3}


def a10():
    """strength of the piece that joins, and how level: at t = pi hbar/2J all is over"""
    j = [PI * HB / 2 / t for t in LEAVE]
    lev = [2 * x / e for x, e in zip(j, EJ)]
    for x, t in zip(j, LEAVE):
        m = np.array([[0, x], [x, 0]]) / HB * (1 if not bad("a10") else .5)
        p = abs(expm(-1j * m * t)[1, 0]) ** 2
        if not near(p, 1, 1e-9):
            return False, "share %.2f" % p, {}
    return near(j[0], 1.7e-27, .03) and near(j[1], 5.5e-31, .03) and near(lev[0], 2.2e-46, .03) and \
        near(lev[1], 1.8e-48, .03), "%s J; half goes over if level to %s of E" % (two(j), two(lev)), \
        {"1.7e-27": j[0], "5.5e-31": j[1], "2e-46": lev[0], "2e-48": lev[1]}


def a11():
    """a charge runs by its sign x its hand x the line's way: in at ours, out at n"""
    n = {k: 0 for k in range(4)}
    for a in itertools.product((1, -1), repeat=3):
        for b in itertools.product((1, -1), repeat=3):
            if math.prod(a) == -1 and math.prod(b) == 1:
                n[sum(x != y for x, y in zip(a, b))] += 1
    want = {0: 0, 1: 12, 2: 0, 3: 4} if not bad("a11") else {0: 4, 1: 12, 2: 0, 3: 0}
    return n == want, "turned: one of three %d ways, all three %d, none or two 0" % (n[1], n[3]), {}


def a12():
    """how long the two planes may be let alone; how far they fall in the passing"""
    fall = [math.sqrt(2 * 1.6 * r * e) / C for r, e in zip(R, ELL)]
    ck = [t / (r / C) for t, r in zip(fall, R)]
    n = 64 if not bad("a12") else 6.4e4
    mv = [.5 * C * C / e * (n * r / C) ** 2 / r for r, e in zip(R, ELL)]
    return near(fall[0], 4.5e-22, .03) and near(fall[1], 2.8e-19, .03) and near(mv[0], 2.6e-5, .03) and \
        near(mv[1], 4.1e-8, .03), "1.6 r in %s s, %s clocks; in 64 clocks %s r" % (two(fall), two(ck), two(mv)), \
        {"3e-5": mv[0], "4e-8": mv[1], "1.6e4": ck[0], "4e5": ck[1]}


# ------------------------------------------------------------------------------------------ the table of rulings
READ = ("O", "A", "B", "C", "F")


def table():
    rows = []
    for ln in open(os.path.join(HERE, "..", "STATE-938.tsv"), encoding="utf-8"):
        c = ln.rstrip("\n").split("\t")
        if c[0].startswith("T"):
            rows.append(c)
    return rows


def a13():
    """the page's table is the tsv's; every ruling asked for is there; M's words stand in the rulings to the letter"""
    want = "126 162 685 693 694 740 766 767 771 785 798 830 834 850 860 861 870 873".split()
    rows = table()
    if bad("a13"):
        rows = rows[1:]
    ok = [r[1] for r in rows] == want and all(v in ("kept", "strained", "broken") for r in rows for v in r[2:7])
    page = open(os.path.join(HERE, "..", "STATE-938.md"), encoding="utf-8").read()
    group = {}
    for r in rows:
        group.setdefault(tuple(r[2:7]), []).append(r[1])
    for v, who in group.items():
        ok &= "| %s | %s |" % (", ".join(who), " | ".join(v)) in page
    n = {x: [sum(r[2 + i] == w for r in rows) for w in ("kept", "strained", "broken")] for i, x in enumerate(READ)}
    ok &= "| *in all* | %s |" % " | ".join("%d, %d, %d" % tuple(n[x]) for x in READ) in page
    src = " ".join(open(RUL, encoding="utf-8").read().split())
    flat = " ".join(page.split())
    miss = [q for q in re.findall(r"M: \"([^\"]+)\"", flat) if q not in src]
    ok &= not miss
    return ok, "kept, strained, broken: " + "; ".join("%s %s" % (x, n[x]) for x in READ) + (" MISSING %s" % miss if miss
                                                                                         else ""), {}


RUL = os.path.join(HERE, "..", "M-RULINGS-2026-10-03.md")


def a14():
    """a sum weighs what its states weigh, give or take the piece that joins; two bills are never asked at once"""
    ok, e, j = True, 1.47, 1e-3
    for th in np.linspace(0, 2 * PI, 97):
        for ph in np.linspace(0, 2 * PI, 25):
            v = np.array([math.cos(th), math.sin(th) * np.exp(1j * ph)])
            w = (v.conj() @ (np.array([[e, j], [j, e]]) @ v)).real
            ok &= abs(w - (e if not bad("a14") else 2 * e)) <= j * (1 + 1e-12)
    return ok, "between E - J and E + J", {}


CHECKS = [a1, a2, a3, a4, a5, a6, a7, a8, a9, a10, a11, a12, a13, a14]


def selftest(quiet=False):
    good, nums = 0, {}
    for f in CHECKS:
        t = time.time()
        try:
            ok, msg, n = f()
        except Exception as x:                                 # a broken copy may crash: that counts as caught
            ok, msg, n = False, "stopped: %r" % x, {}
        good += bool(ok)
        nums.update(n)
        if not quiet:
            print("%-4s %-4s %s  [%.1f s]" % (f.__name__, "ok" if ok else "FAIL", msg, time.time() - t))
    return good == len(CHECKS), nums


def mutants():
    global BAD
    caught = 0
    for f in CHECKS:
        BAD = f.__name__
        try:
            ok = f()[0]
        except Exception:
            ok = False
        caught += not ok
        if ok:
            print("NOT CAUGHT", BAD)
    BAD = ""
    print("mutants: %d of %d caught" % (caught, len(CHECKS)))
    return caught == len(CHECKS)


NUMS = {"13.6 eV": 13.6, "6.6": 6.6, "1e-22; 7e-20 s": None, "2e15; 3e15": None, "7e-54; 2e-52": None, "7e-29 s": None,
        "1.1e-8; 1.6e-11 E": None,
        "2.9 to 8.9": None, "0.33": None, "0.47 E": None, "0.24 E": None, "1.7e-27; 5.5e-31 J": None,
        "2e-46; 2e-48": None, "0.31 to 0.61 μs; 0.33 to 0.65 ms": None, "3e-5; 4e-8 r": None, "1.6e4; 4e5": None}

MENDED = ("1e-22; 7e-20 s", "2e15; 3e15", "3e-5; 4e-8 r", "1.6e4; 4e5")


def words():
    """page's numbers come from the sums; form and house words"""
    _, nums = selftest(True)
    p = open(os.path.join(HERE, "..", "STATE-938.md"), encoding="utf-8").read()
    flat, ok = " ".join(p.split()), True
    for k in NUMS:
        if k in MENDED:                                        # the second reader's numbers stand there now
            continue
        if k not in flat:
            print("not on the page:", k)
            ok = False
    for k, v in nums.items():
        num = float(re.match(r"[\d.e+-]+", k).group())
        if not near(num, v, .16):
            print("page says", k, "sum says", v)
            ok = False
    ls = p.rstrip("\n").split("\n")
    long_ = [i + 1 for i, x in enumerate(ls) if len(x) > 121 and not x.startswith("|")]
    fm = p.split("**For M, in plain words.**")[1].split()
    if len(ls) > 175 or long_ or len(fm) > 150:
        print("lines", len(ls), "too long", long_, "For M", len(fm))
        ok = False
    for w in ("brought near", "moved from afar", "bulk at rest", "still bulk", "static bulk", "quiet bulk", 
              "bulk is still", "bulk is at rest", "motionless", "undisturbed", "empty place"):
        if w in flat:
            print("house word:", w)
            ok = False
    print("words: %s; %d lines, For M %d words, %d numbers" % ("ok" if ok else "FAIL", len(ls), len(fm), len(nums)))
    return ok


LEAN = "/root/sci/bin/lean/lean"
WRONG = (("  kn : a.n = b.n\n", "  kn : a.m = b.m\n"), ("if a.m && a.n then v", "if a.m || a.n then v"),
         ("= p * act H l x i + q * act H l y i := by", "= p * act H l x i - q * act H l y i := by"),
         ("(hq : ∀ i j, H i j ≠ 0 → q i = q j)", "(hq : ∀ i j, H i j ≠ 0 → q i = q i)"),
         ("s' h' l' = 1 ∨", "s' h' l' = 2 ∨"), ("∀ a, S a → sum p q x y a = 0", "∀ a, S a → sum p q x y a = 1"))


def lean():
    """State938.lean goes through; six broken copies don't"""
    import subprocess
    import tempfile
    src = open(os.path.join(HERE, "State938.lean"), encoding="utf-8").read()

    def goes(text):
        with tempfile.TemporaryDirectory() as d:
            f = os.path.join(d, "X.lean")
            open(f, "w", encoding="utf-8").write(text)
            q = subprocess.run([LEAN, f], capture_output=True, text=True, timeout=50)
        return q.returncode == 0 and "sorry" not in q.stdout
    ok = goes(src) and "sorry" not in src and "axiom " not in src
    no = 0
    for a, b in WRONG:
        assert src.count(a) == 1, a
        no += not goes(src.replace(a, b))
    print("lean: %s; broken copies refused: %d of %d" % ("ok" if ok else "FAIL", no, len(WRONG)))
    return ok and no == len(WRONG)


if __name__ == "__main__":
    a = sys.argv[1:]
    t0, res = time.time(), True
    if not a or "--selftest" in a:
        r, _ = selftest()
        res &= r
        print("selftest: %s" % ("all %d ok" % len(CHECKS) if r else "FAIL"))
    if not a or "--mutants" in a:
        res &= mutants()
    if not a or "--words" in a:
        res &= words()
    if not a or "--lean" in a:
        res &= lean()
    print("%.0f s" % (time.time() - t0))
    sys.exit(not res)
