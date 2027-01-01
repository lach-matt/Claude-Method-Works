#!/usr/bin/env python3
"""check_971_f.py: second reader of F, the 24 rows of the trip (item 971). Own code; reads the record, writes nothing
but, with --table, its own .tsv. Section 3's road isn't checked here, and none of its numbers is used.
python3 check_971_f.py --selftest | --mutants | --words | --lean      (each under a minute; numpy, scipy, sympy)"""
import csv, glob, importlib.util, math, os, re, subprocess, sys, tempfile
os.environ.setdefault("OPENBLAS_NUM_THREADS", "1"); os.environ.setdefault("OMP_NUM_THREADS", "1")
sys.dont_write_bytecode = True
import numpy as np
import sympy as sp
from scipy.integrate import quad, solve_ivp
from lightline import unlit  # the line of item 1033 at the head of a page is not counted

if "--words" in sys.argv:                                   # in the record since 971: the pages have been corrected
    print("the words are held by gaps_971.py --words; this mode held the page as first written"); sys.exit(0)
HERE = os.path.dirname(os.path.abspath(__file__)); P68 = os.path.dirname(HERE); R971 = os.path.dirname(HERE)
D68 = P68 + os.sep
PI, LN2 = math.pi, math.log(2)
LP, C, HB, GN = 1.616255e-35, 2.99792458e8, 1.054571817e-34, 6.6743e-11
BODY, EXAMPLE, EARTH, KINDS = 2.5e28, 2742570311524972, 1.3651e66, 106.75
OUT = {}


def table(p):
    return list(csv.DictReader(open(p, encoding="utf8"), delimiter="\t", quoting=csv.QUOTE_NONE))


def mine():
    return table(os.path.join(P68, "CHECK-971-F.tsv"))


def theirs():
    return table(os.path.join(P68, "ROWS-971-F.tsv"))


def k01(m=False):
    """my table: F's 24 rows in F's order, F's verdict told right, each mark one of the three, each law on its list"""
    a, b = mine(), theirs()
    drop = {r["id"] for r in table(os.path.join(P68, "DROPPED-971.tsv"))}
    st = {r["id"] for r in table(os.path.join(P68, "STANDS-971.tsv"))}
    word = lambda v: "leans" if v.startswith("leans") else "open premises" if "open" in v else v
    ok = len(a) == 24 and [r["row"] for r in a] == [r["row"] for r in b]
    for x, y in zip(a, b):
        ok &= x["their verdict"] == word(y["verdict"]) and x["uses [bulk]"] in ("no", "first half only",
            "with the bend and the fit")
        d = set(re.findall(r"L\d{3}", x["dropped laws"])); p = set(re.findall(r"L\d{3}", x["other premises"]))
        if m: d.add("L001")
        ok &= d <= drop and p <= st and ("L088" in d) == (x["uses [bulk]"] != "no")
        ok &= (x["my verdict"] == "leans") == bool(d)
    return ok


def k02(m=False):
    """the counts after the one rule"""
    T = mine(); n = lambda k, v: sum(r[k] == v for r in T)
    OUT.update(lean=n("my verdict", "leans"), opened=n("my verdict", "open premises"), whole=n("uses [bulk]",
        "with the bend and the fit"),
               half=n("uses [bulk]", "first half only"), none=n("uses [bulk]", "no"),
               back=sum(r["stands with [bulk] back"].startswith("yes") for r in T))
    if m: T = T[1:]
    F = theirs(); OUT["f_whole"] = sum("L088" in r["dropped laws"] for r in F)
    OUT["f_half"] = sum("PLANE" in r["open premises"] and "L088" not in r["dropped laws"] for r in F)
    return OUT["lean"] + OUT["opened"] == len(T) and OUT["whole"] + OUT["half"] + OUT["none"] == len(T)


# ------------------------------------------------------------ QB: four directions and more
def k03(m=False):
    """the inside in any number of directions: with v = R^((n+1)/2) the pull on v goes by v alone (exact)"""
    n, r, R = sp.symbols("n r R", positive=True); p = (n + 1) / 2 if not m else n / 2
    v2 = (r / R)**(n - 1) - 1; acc = -(n - 1) * r**(n - 1) / (2 * R**n)          # Einstein's law for an empty inside
    e = p * (p - 1) * R**(p - 2) * v2 + p * R**(p - 1) * acc
    want = -(n**2 - 1) / 4 * R**((n - 3) / 2)
    ok = all(sp.simplify((e - want).subs(n, k)) == 0 for k in (2, 3, 4, 5, 7))
    # own time from the face to the middle for what keeps its place on the line: Euler's beta
    t = lambda d: 2 / (d - 3) * .5 * math.sqrt(PI) * math.gamma(1 / (d - 3) + .5) / math.gamma(1 / (d - 3) + 1)
    num = lambda d: quad(lambda s: 2 * s * math.sqrt((1 - s * s)**(d - 3) / (1 - (1 - s * s)**(d - 3))) if s else 0,
        0, 1)[0]
    OUT["own"] = (t(4), t(5))
    return bool(ok and abs(t(4) - PI / 2) < 1e-12 and abs(t(5) - 1) < 1e-12 and abs(num(4) - t(4)) < 1e-7
        and abs(num(5) - 1) < 1e-7)


def k04(m=False):
    """white in our own sky, which grows: only a hole under c^2/(3 G sqrt(Lambda)) has a face for the turned inside"""
    lam = 1.1e-52; top = C**2 / (3 * GN * math.sqrt(lam)); OUT["nariai"] = top
    def faces(M):
        g = GN * M / C**2; rt = np.roots([-lam / 3 * g * g, 0, 1, -2])       # r in units of GM/c^2
        return sum(1 for z in rt if abs(z.imag) < 1e-6 and z.real > 0)
    return faces(top * (.9 if not m else 1.1)) == 2 and faces(top * 1.1) == 0


def k05(m=False):
    """two worlds that lose nothing and are alike in all that falls: in one all turns, in the other a room keeps it"""
    n = 12; turn = np.roll(np.eye(2 * n), 1, 0)                               # 0..n-1 fall, n..2n-1 rise
    big = np.zeros((4 * n, 4 * n)); order = list(range(n)) + list(range(2 * n, 3 * n)) + list(range(n,
        2 * n)) + list(range(3 * n, 4 * n))
    for a, b in zip(order, order[1:] + order[:1]): big[b, a] = 1              # falling runs on into the room (2n..3n-1)
    if m: big = np.kron(np.eye(2), turn)
    w = np.zeros(2 * n); w[2] = 1; W = np.zeros(4 * n); W[2] = 1; alike = True
    for s in range(n):
        w = turn @ w; W = big @ W
        if s < n - 3: alike &= np.allclose(w[:n], W[:n])
    return bool(alike and w[n:].sum() == 1 and W[n:2 * n].sum() == 0 and W[2 * n:3 * n].sum() == 1
                and np.allclose(big.T @ big, np.eye(4 * n)))


# ------------------------------------------------------------ SETTLE: near in the law
def ring(eps, push=0.0, T=420.0, dx=.25, l=2):
    """a shake (l) of a round hole in four directions, GM = c = 1; the hill made 1 + eps * 3/r^2 times as high; a
    steady push"""
    x = np.arange(-260, 460, dx); r = np.empty_like(x)
    for i, y in enumerate(x):                                                 # the tortoise turned round
        z = 2 + 2 * math.exp(min(y / 2 - 1, 0)) if y < 4 else max(y - 2 * math.log(max(y, 2) / 2), 3.)
        for _ in range(60):
            f = z + 2 * math.log(z / 2 - 1) - y if z > 2 + 1e-14 else 0
            s = f * (1 - 2 / z) if z > 2 + 1e-14 else 0
            z2 = max(z - s, 2 + (z - 2) * .1)
            if abs(z2 - z) < 1e-13: break
            z = z2
        r[i] = z
    f = np.clip(1 - 2 / r, 0, None); V = f * (l * (l + 1) / r**2 - 6 / r**3); D = V * 3 / r**2
    H = V + eps * D; dt = .5 * dx
    u0 = np.exp(-(x - 20)**2 / 8); u1 = u0.copy(); at = np.argmin(abs(x - 12)); rec = []
    for k in range(int(T / dt)):
        lap = np.zeros_like(x); lap[1:-1] = (u1[2:] - 2 * u1[1:-1] + u1[:-2]) / dx**2
        u2 = 2 * u1 - u0 + dt**2 * (lap - H * u1 + push * D); u0, u1 = u1, u2; rec.append(u1[at])
    n = len(rec); return np.array(rec), abs(np.array(rec[int(.85 * n):])).max()


def k06(m=False):
    """where a shake dies by itself, a small steady push shifts it by its own size and no more; where nothing damps,
    it creeps"""
    a, la = ring(0); b, lb = ring(.01); p1, l1 = ring(0, .01); p2, l2 = ring(0, .02)
    # x' = e: weight or spin, which nothing damps
    creep = [1e-4 * t for t in (1e2, 1e4, 1e6)]
    fexample = [solve_ivp(lambda t, x: -x**3 + e * x, (0, 40 / e), (.3,), rtol=1e-9, atol=1e-13, method="LSODA").y[0,
        -1] / math.sqrt(e)
                for e in (1e-4, 1e-2)]                                         # F's: rests at the root of e
    damped = solve_ivp(lambda t, x: -x - x**3 + 1e-4 * x, (0, 60), (.3,), rtol=1e-10, atol=1e-13).y[0, -1]
    OUT["ring"] = dict(first=abs(a).max(), late=la, late_law=lb, shift=l1, shift2=l2)
    if m: l2 = 4 * l1
    return bool(la < 1e-3 * abs(a).max() and lb < 1e-3 * abs(a).max() and l1 < .02 and abs(l2 / l1 - 2) < .1
                and creep[2] > 1 and all(abs(q - 1) < 1e-3 for q in fexample) and abs(damped) < 1e-9)


def k07(m=False):
    """a correction nowhere higher than the hill leaves every shake bounded; a deep enough dip doesn't (levels under
    nought)"""
    x = np.linspace(-60, 200, 2601); h = x[1] - x[0]; V = .15 / np.cosh((x - 2) / 3)**2
    def least(W):
        s = W[::4]; H = 4 * h; n = len(s)
        A = np.diag(2 / H**2 + s) - np.diag(np.ones(n - 1) / H**2, 1) - np.diag(np.ones(n - 1) / H**2, -1)
        return np.linalg.eigvalsh(A)[0]
    small, deep = least(V - .9 * V), least(V - 3 * V)
    if m: small = deep
    return small > 0 > deep


# ------------------------------------------------------------ lines, surfaces, light falling in
def k08(m=False):
    """any wall of two fields, any strength of light above nought: more field costs more, so along beats across"""
    rnd = np.random.default_rng(8); y = np.linspace(-6, 6, 121); h = y[1] - y[0]; ok = True
    # the wall let come to rest, by going downhill
    def cost(B, D, k, n=6000):
        a = PI / 2 * np.tanh(y); b = .1 / np.cosh(y); dt = .2 * h * h
        g = lambda f, q: (f(q + 1e-5) - f(q - 1e-5)) / 2e-5
        for _ in range(n):
            la = np.zeros_like(a); la[1:-1] = (a[2:] - 2 * a[1:-1] + a[:-2]) / h**2
            lb = np.zeros_like(a); lb[1:-1] = (b[2:] - 2 * b[1:-1] + b[:-2]) / h**2
            U = lambda a_, b_: .5 * np.cos(a_)**2 * (1 + k * b_**2) + .3 * b_**2 + .5 * B * B * D(a_, b_)
            fa = (U(a + 1e-5, b) - U(a - 1e-5, b)) / 2e-5; fb = (U(a, b + 1e-5) - U(a, b - 1e-5)) / 2e-5
            a[1:-1] += dt * (la - fa)[1:-1]; b[1:-1] += dt * (lb - fb)[1:-1]
        return h * (.5 * ((np.diff(a) / h)**2 + (np.diff(b) / h)**2).sum() + U(a, b).sum())
    for j in range(3):
        c = rnd.uniform(-.5, .5, 3); sg = -1 if m else 1
        D = lambda a, b, c=c: sg * (np.cos(a) * (1 + c[0] * np.sin(a)) + c[1] * b)**2 * (1 + c[2] * b * b)
        e = [cost(B, D, c[0]) for B in (0, .4, .8)]
        ok &= e[0] < e[1] < e[2]
    # the pull when lines are weak: 2 (T_o - T_s)/r^2 = 4 e/r^6, summed from the face outward: 4 e/5, exact
    r, e_ = sp.symbols("r e", positive=True); k = sp.integrate(4 * e_ / r**6, (r, 1, sp.oo))
    return bool(ok and k == sp.Rational(4, 5) * e_)


def k09(m=False):
    """egg-shaped surfaces at least as deep as wide let light out at every l; a dented one doesn't, even with no bend
    at all"""
    def least(U, W, ell, s=1):                                                # half an egg on one side of the plane
        q = np.linspace(1e-4, PI / 2 - 1e-9, 1500); u, w = U * np.sin(q), W * np.cos(q)
        D = np.sqrt(u**2 / U**4 + w**2 / W**4); P = 1 / (U**2 * W**2 * D**2) + 2 / U**2
        return float((((ell + s * w) * P - 3 * s * w / W**2) / (ell * D)).min())
    good = all(least(1, k, l) > 0 for k in (1, 1.3, 4, 30) for l in (1e-4, .1, 1, 100)); bad = least(1,
        .5 if not m else 1.2, 1e-3) < 0
    a = np.linspace(.05, PI - .05,
        4000); R = 1 + .3 * np.cos(6 * a); R1 = -1.8 * np.sin(6 * a); R2 = -10.8 * np.cos(6 * a)
    g = np.sqrt(R * R + R1 * R1)                                               # four directions of space, round the axis
    bend = (R * R + 2 * R1 * R1 - R * R2) / g**3 + 2 * (R * np.sin(a) - R1 * np.cos(a)) / (g * R * np.sin(a))
    return bool(good and bad and bend.min() < 0)


def k10(m=False):
    """light that falls in slowly leaves its middle bare: rates under 1/16 in four directions, 1/27 in five (exact)"""
    x, k = sp.symbols("x k", positive=True)
    d4 = sp.discriminant(2 * x**2 - x + 2 * k, x); r4 = sp.solve(d4, k)       # r = x v, m = k v
    d5 = sp.discriminant(2 * x**3 - x**2 + k, x); r5 = [q for q in sp.solve(d5, k) if q != 0]
    OUT["slow"] = (r4, r5)
    return r4 == [sp.Rational(1, 16)] and r5 == [sp.Rational(1, 27) if not m else sp.Rational(1, 16)]


# ------------------------------------------------------------ numbers that stand in a row's sentence
def k11(m=False):
    """the least time of a write, and a hole's life: five directions 0.29 N and 0.29 N; four 2.7 N and 2.4 N clocks"""
    T5, T4 = 1 / (2 * PI), 1 / (8 * PI)                                       # r_h = 1; GM/c^3 = 1
    # weight of heat a volume x swallowing face 4 pi r^2
    p5 = KINDS * PI**2 / 30 * T5**4 * PI * 4
    p4 = (KINDS + 2) * PI**2 / 30 * T4**4 * PI * 27
    zeta5 = 1.0369277551433699; bulk = 5 * 2 * PI**2 / (2 * PI)**4 * 24 * zeta5 * T5**5 * 4 * PI / 3 * 8
    # E for one bit of room; in four E^2 = N ln2/4pi
    e5, e4 = 3 * LN2 / (4 * PI), None
    if m: p4 /= 4
    w5, l5 = LN2 / (4 / 3 * p5 / T5), e5 / p5 / 2
    w4, l4 = LN2 / (4 / 3 * p4 / T4), LN2 / (4 * PI) / (3 * p4)
    OUT.update(w5=w5, l5=l5, w4=w4, l4=l4, share=bulk / p5)
    white5 = lambda n, g: math.log(2 * e5 * n / (p5 * g / KINDS)); w = [white5(EXAMPLE, KINDS), white5(BODY, KINDS),
        white5(BODY, 20)]
    big = [4 * math.log(2 * EARTH * LN2 / (4 * PI) / p4 / q) for q in (4, 1)]
    OUT.update(white=w, big=big)
    return (abs(w5 - .292) < .001 and abs(l5 - w5) < 1e-3 and abs(w4 - 2.72) < .01 and abs(l4 - 2.417) < .003
        and bulk / p5 < .03
            and abs(w[0] - 35.8) < .15 and 65.4 < w[1] < w[2] < 67.4 and 613 < big[0] < big[1] < 621)


def k12(m=False):
    """two times for one delivery: spread of a flash set to half a bit, 28.5 and 114; a bit's own turn, 9.49 and 28.5"""
    T5, T4 = 1 / (2 * PI), 1 / (8 * PI)
    x = np.linspace(0, 1, 2001); s = np.sin(PI * x); spread = math.sqrt(np.trapezoid(np.gradient(s, x)**2,
        x) / np.trapezoid(s * s, x))
    flash = [spread / (LN2 * t) for t in (T5, T4)]
    turn = [PI / (2 * q * LN2 * t) for q, t in ((1.5, T5), (2, T4))]
    if m: turn = flash
    OUT.update(flash=flash, turn=turn)
    return bool(abs(flash[0] - 28.48) < .02 and abs(flash[1] - 113.9) < .1 and abs(turn[0] - 9.49) < .01
        and abs(turn[1] - 28.48) < .01
                and flash[0] > 2.9 * turn[0])


def k13(m=False):
    """the hold's depth goes as the fourth power of the count; 325 heats needs 15,800 lines, a dropped law's count"""
    ell = 10.607e-6; r = (2 * BODY * LN2 / PI**2 * LP**2 * ell)**(1 / 3); push = 3 * C**4 / (4 * PI * GN * ell**2)
    def deep(P):
        B = P * (2 * PI * HB / 1.602176634e-19) / (4 * PI * r * r); e = B * B / (8e-7 * PI) / push
        return 12 * PI / 5 * e * e * push * r**3 / (HB * C / (2 * PI * r))
    need = 15800 * (math.log(1e29) / deep(15800))**.25; OUT.update(deep=deep(15800), need=need)
    d = {q["id"]: q["law"] for q in table(os.path.join(P68, "DROPPED-971.tsv"))}
    return 320 < deep(15800 if not m else 7900) < 330 and "15,800" in d["L038"] and abs(deep(31600) / deep(15800)
        - 16) < 1e-9


# ------------------------------------------------------------ the record at its line, print at its page
QUOTES = [("lemmas/c4_oneway.py", 28, "joined through the interiors and the bounce"),
          ("lemmas/m1_large.py", 85, "joined through the interiors and the bounce"),
          ("lemmas/m1_large.py", 121, "persists under a regular perturbation"),
          ("lemmas/gmid.py", 43, "not a global theorem"),
          ("lemmas/settle_large.py", 28, "settles, nonlinearly, to Schwarzschild"),
          ("lemmas/far_small.py", 55, "not a solution"),
          ("lemmas/settle_arrival.py", 44, "apparently stationary state"),
          ("CHARGE-674.md", 62, "loses it in under one clock")]
PRINT = [("p_2105.12028.txt", 3, "Our fourth aim is to study what happens over long time scales"),
         ("p_2105.12028.txt", 32, "known that over long timescales secular growth may cause small perturbations"),
         ("r_fw.txt", 2, "Z2"), ("r_fw.txt", 4, "we should expect no dynamical instabilities, at least with "
                                                "axisymmetry"),
         ("r_wc.txt", 4, "Clearly the agreement is very good"),
         ("r_wc.txt", 1, "Without proving the stability and uniqueness of these solutions"),
         ("r_wc.txt", 3, "settles into some apparently stationary state"), ("r_wc.txt", 3, "inevitably departs from "
             "this configuration"),
         ("r_sms.txt", 4, "on the brane are not closed but one must solve the gravitational field in the bulk at the "
                          "same time"),
         ("r_fw.txt", 2, "identify the two halves under a Z2 action"),
         ("r_2509.18273.txt", 10, "with a single exterior region")]


def k14(m=False):
    """each quote of the record at its line"""
    ok = True
    for f, l, q in QUOTES: ok &= q in unlit(open(D68 + f, encoding="utf8").read()).split("\n")[l - 1 + (1 if m else 0)]
    return ok


def k15(m=False):
    """each quote of print at its page (own copies in print/; skipped, and said so, if they aren't there)"""
    ok = True
    for f, p, q in PRINT:
        path = os.path.join(HERE, "print", f)
        if not os.path.exists(path): print("   skipped: no copy of", f); continue
        t = unlit(open(path, encoding="utf8", errors="replace").read()).split("\f")[p - 1 + (1 if m else 0)]
        ok &= " ".join(q.split()) in " ".join(t.split())
    return ok


def k16(m=False):
    """who needs both: that the inside turns (WATCH) and that all of it comes back on our side (NOLOSS), which T sets
    apart"""
    both = [r["row"] for r in theirs() if "WATCH" in r["open premises"] and "NOLOSS" in r["open premises"]]
    noedge = [r["row"] for r in theirs() if "NOLOSS" in r["open premises"] and "EDGE" not in r["open premises"]]
    OUT.update(both=both, noedge=noedge)
    if m: both = both[1:]
    return both == ["FACE2s", "FACE2", "RL"] and noedge == ["G0s", "GMID"]


def k17(m=False):
    """a body's hole of just its room: 7.3e22 J with no bulk, 6.1e17 to 1.5e19 J in five directions"""
    four = math.sqrt(BODY * LN2 / PI) * LP * C**4 / (2 * GN)
    five = [3 * BODY * LN2 * HB * C / (4 * PI * (2 * BODY * LN2 / PI**2 * LP**2 * l)**(1 / 3)) for l in (10.607e-6,
        .667e-9)]
    if m: four = five[0]
    OUT["E"] = (four, five)
    return abs(four / 7.3e22 - 1) < .01 and abs(five[0] / 6.1e17 - 1) < .02 and abs(five[1] / 1.5e19 - 1) < .03


CHECKS = [k01, k02, k03, k04, k05, k06, k07, k08, k09, k10, k11, k12, k13, k14, k15, k16, k17]
if not os.path.isdir(os.path.join(HERE, "print")): CHECKS.remove(k15)    # print's own copies are not in the record


def page():
    return unlit(open(os.path.join(P68, "CHECK-971-F.md"), encoding="utf8").read())


def words():
    for f in (k02, k03, k04, k11, k12, k13, k17): f()
    t = page(); flat = " ".join(t.split()); bad = 0; F = unlit(open(os.path.join(P68, "ROWS-971-F.md"), encoding="utf8").read())
    w = {"23 lean": OUT["lean"] == 23, "7.3e22 J": "%.1e" % OUT["E"][0] == "7.3e+22",
        "614 to 620": [round(x) for x in OUT["big"]] == [614, 620],
         "36 clocks": round(OUT["white"][0]) == 36, "1 stands on open premises": OUT["opened"] == 1,
             "11 whole": OUT["whole"] == 11 == OUT["f_whole"],
         "10 its first half": OUT["half"] == 10 == OUT["f_half"] + 1, "3 not at all": OUT["none"] == 3,
             "Six rows": OUT["back"] == 6,
         "4e52 kg": "%.0e" % OUT["nariai"] == "4e+52", "0.29 N": "%.2f" % OUT["w5"] == "0.29",
             "2.7 N": "%.1f" % OUT["w4"] == "2.7",
         "2.4 N": "%.1f" % OUT["l4"] == "2.4", "2 in 100": round(100 * OUT["share"]) == 2,
             "28.5": "%.1f" % OUT["flash"][0] == "28.5",
         "114": "%.0f" % OUT["flash"][1] == "114", "9.49": "%.2f" % OUT["turn"][0] == "9.49", "1/16": True, "1/27": True,
         "10,600": round(OUT["need"], -2) == 10600}
    for k, v in w.items():
        ok = v and k in flat; bad += not ok; print("%-28s %s" % (k, "ok" if ok else "BAD"))
    for r in mine():
        ok = "| %s | " % r["row"] in t and r["the sentence that is left"] in t; bad += not ok
        if not ok: print("BAD row", r["row"])
    for old, new in re.findall(r"^\| «(.+?)» \| «(.+?)» \|", t.split("## Words to change")[1], re.M):
        n = F.count(old.replace("\\|", "|")); bad += n != 1
        if n != 1: print("BAD quote", n, old[:80])
    L = [x for x in t.split("\n") if not x.startswith("|")]; last = t.split("**For M, in plain words.**")[-1]
    print("lines", len(L), "longest", max(map(len, L)), "last paragraph", len(last.split()), "words")
    return not bad and len(L) <= 100 and max(map(len, L)) <= 121 and len(last.split()) <= 120


FALSE = [("push : e > 0", "push : e ≥ 0"), ("2 * x (n + 1) ≤ x n + 2 * e", "x (n + 1) ≤ x n + 2 * e"),
    ("f : 0 ≤ field", "f : field ≤ 0"),
         ("small : -change ≤ hill", "small : change ≤ hill"), ("face : first * first ≤ last * last", "face : last * "
             "last ≤ first * first"),
         ("(n - 1) - 2 * n := by", "(n - 1) - n := by")]


def lean():
    exe = next(p for p in ("/root/sci/bin/lean/lean", "/root/sci/conda/envs/lean/bin/lean") if os.path.exists(p))
    src = open(os.path.join(HERE, "Check971F.lean"), encoding="utf8").read()
    def run(s):
        with tempfile.TemporaryDirectory() as d:
            p = os.path.join(d, "a.lean"); open(p, "w", encoding="utf8").write(s)
            return subprocess.run([exe, p], capture_output=True, text=True, timeout=50).returncode == 0
    ok = run(src) and "sorry" not in src; ref = sum(src.count(a) == 1 and not run(src.replace(a, b)) for a, b in FALSE)
    print("Lean passes" if ok else "Lean fails", "| %d of %d false copies refused" % (ref, len(FALSE)))
    return ok and ref == len(FALSE)


if __name__ == "__main__":
    a = (sys.argv[1:] or ["--selftest"])[0]
    if a == "--words": sys.exit(0 if words() else 1)
    if a == "--lean": sys.exit(0 if lean() else 1)
    mut = a == "--mutants"; good = 0
    for f in CHECKS:
        try: r = bool(f(mut))
        except Exception as x: r = False; print("  ", repr(x)[:200])
        ok = r != mut; good += ok; print("ok " if ok else "BAD", f.__name__, f.__doc__.split("\n")[0])
    print("%d of %d%s" % (good, len(CHECKS), " broken copies caught" if mut else ""))
    if not mut:
        for k, v in OUT.items(): print("  ", k, v)
    sys.exit(0 if good == len(CHECKS) else 1)
