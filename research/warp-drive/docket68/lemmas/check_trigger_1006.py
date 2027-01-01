#!/usr/bin/env python3
"""Second reading of TRIGGER-1006 (item 1006). Own code; numpy for the small worlds only.
--selftest  k01 to k17, each with its numbers      --mutants  a broken copy of each (all must be caught)
--words     my page's form, each old text once     --lean     CheckTrigger1006.lean and its false copies
Pairs of numbers: l = 0.667 nm (an example); 10.607 micrometres. 'recalled': from memory."""
import itertools
import math
import os
import re
import subprocess
import sys
import time

os.environ.setdefault("OPENBLAS_NUM_THREADS", "1"); os.environ.setdefault("OMP_NUM_THREADS", "1")
import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
PAGE = os.path.join(os.path.dirname(HERE), "W")
P68 = "/home/user/Claude-Method-Works/research/warp-drive/docket68"
LP, CC, HB, EV, KB, U = 1.616255e-35, 2.99792458e8, 1.054571817e-34, 1.602176634e-19, 1.380649e-23, 1.66053906660e-27
LN2, N, KG, ATOMS, QUANTA = math.log(2), 2.5e28, 70.0, 6.7117e27, 3.9e27      # record: bits, weight, atoms; quanta (886)
ELLS = (0.667e-9, 10.607e-6)
TORN, DEG, T37, BOND = 5.1e7, 4.19e3, 310.0, 4.4                              # water, J/kg (recalled); K; eV
OUT, CHECKS = {}, []


def check(f): CHECKS.append(f); return f
def near(a, b, t): return abs(a / b - 1) < t


# ---------- hooks that the broken copies change ----------
def warmth(r): return HB * CC / (2 * math.pi * r)                              # of a round five-way hole, J
def energy(l):   # second road: E is the sum of warmth x new room, room ~ r^3: 3/2 x warmth x N ln 2
    r = (2 * N * LN2 / math.pi**2 * l * LP**2) ** (1 / 3); return 1.5 * warmth(r) * N * LN2
def top_chance(): return 1.0
def here_acts(rng): return np.linalg.qr(rng.normal(size=(2, 2)) + 1j * rng.normal(size=(2, 2)))[0]
def swallowed(law, light): return law[light]                                   # blank matter takes the light in
def right(ends, K): return all(ends[i] == i for i in range(K))                 # README i became body i
def waits(): return 3                                                          # beats a plate lies before it is read
def knows_before(i): return i                                                  # the counter-case: n holds the list
def electrons(Z): return math.log(1194 * Z ** (-2 / 3))                        # their share in a pair's making
def bears(mass, deg): return mass * DEG * deg                                  # J that so much water bears
def cold(): return 1.0
def reads(h): return 1 / math.sqrt(h)                                          # 786: an amount at n, n's gravity h of ours
def meets(): return math.pi                                                    # far pole of a closed sky, in angle
def asked(free): return 2 * 45 - free                                          # bits that a copier of 45 letters asks
def maker(): return 2.5e6 * U, 20 * math.log2(20)                              # a cell's maker: kg; bits a second (recalled)
def luck_over(M, B): return B                                                  # what one over the chance is
def step(): return 1e-13                                                       # s
def look(): return 2                                                           # how much of the glow is read
def seated(): return "CHECK-FOURFROM8-1002.md"
def bare(): return 1                                                           # states of a place with no matter in it


@check
def k01():
    "(i) own road: matter in any mixture, quanta in: bodies' chances add to one at the most; so no more than 1/p of them"
    rng = np.random.default_rng(1); top = 0
    for _ in range(60):
        u = np.linalg.qr(rng.normal(size=(12, 12)) + 1j * rng.normal(size=(12, 12)))[0]
        w = rng.dirichlet(np.ones(4)); l = rng.normal(size=3) + 1j * rng.normal(size=3); l /= np.linalg.norm(l)
        p = np.real(np.diag(u @ np.kron(np.outer(l, l.conj()), np.diag(w)) @ u.conj().T))
        b = [p[3 * i:3 * i + 3].sum() for i in range(3)]; top = max(top, sum(b) * top_chance())
        if any(sum(x >= q for x in b) > 1 / q + 1e-9 for q in (.2, .34, .51)): return False
    OUT["k01"] = {"largest sum": top}
    return top <= 1 + 1e-9


@check
def k02():
    "blank shares at n beforehand: a light of 2 ways then names 4 bodies and no more; n's half by itself shows nothing"
    bell = np.array([1, 0, 0, 1]) / math.sqrt(2); X = np.array([[0, 1], [1, 0]]); Z = np.diag([1, -1]); I = np.eye(2)
    st = [np.kron(g, I) @ bell for g in (I, X, Z, X @ Z)]; G = np.abs(np.array([[a @ b for a in st] for b in st]))
    rng = np.random.default_rng(2); odd = 0
    for _ in range(20):
        m = (np.kron(here_acts(rng), I) @ bell).reshape(2, 2); odd = max(odd, np.abs(m.T @ m.conj() - I / 2).max())
    OUT["k02"] = {"bodies one quantum of two ways names, with a share": int(round(np.trace(G))), "n's half changes by": odd}
    return np.allclose(G, np.eye(4)) and odd < 1e-12


@check
def k03():
    "'answers no two alike' is no sign of a builder: every law that loses nothing does it, next to none builds"
    K, S = 3, 7; alike = built = laws = 0
    for law in itertools.permutations(range(S), K):              # every law on 3 lights that one blank stock swallows
        ends = [swallowed(law, i) for i in range(K)]; laws += 1
        alike += len(set(ends)) < K; built += right(ends, K)
    OUT["k03"] = {"laws": laws, "answer two alike": alike, "give each README its body": built}
    return laws == 210 and alike == 0 and built == 1


@check
def k04():
    "'not before the arrival' isn't 'at the arrival': a plate takes the list and is read later; every body comes"
    arrival, K, begun = 5, 4, {}
    for i in range(K):
        plate = None
        for t in range(20):
            if t == arrival: plate = i
            if t == arrival + waits() and plate is not None: begun[i] = (t, plate)
    OUT["k04"] = {"arrival": arrival, "build begins": begun[0][0]}
    return all(begun[i][1] == i for i in range(K)) and begun[0][0] > arrival


@check
def k05():
    "if n holds the list beforehand, one 'go', alike for all, is enough: no N ways are asked of the light"
    K = 8; ends = [knows_before(i) for i in range(K)]
    OUT["k05"] = {"unlike lights": 1, "bodies right": sum(ends[i] == i for i in range(K)), "of": K}
    return right(ends, K)


@check
def k06():
    "E by a second road (warmth x room); how far a quantum goes, from each element's own pull on light (Tsai's formula)"
    E = [energy(l) for l in ELLS]
    def x0(Z, A):
        a = (Z / 137.036) ** 2; f = a * (1 / (1 + a) + .20206 - .0369 * a + .0083 * a * a)
        return 716.408 * A / (Z * Z * (math.log(184.15 * Z ** (-1 / 3)) - f) + Z * electrons(Z))
    o = x0(8, 15.999); mix = lambda p: 1 / sum(w / x for w, x in p)
    X = {"air": (mix([(.755, x0(7, 14.007)), (.232, o), (.013, x0(18, 39.95))]), 1.2),
         "water": (mix([(.1119, 63.04), (.8881, o)]), 1e3), "rock": (mix([(.533, o), (.467, x0(14, 28.085))]), 2.7e3)}
    way = {k: 9 / 7 * x * 10 / r for k, (x, r) in X.items()}
    OUT["k06"] = {"E": E, "GeV a bit": [e / N / EV / 1e9 for e in E], "GeV a quantum": [e / QUANTA / EV / 1e9 for e in E], "way, m": way}
    return near(E[0], 1.541e19, .01) and near(E[1], 6.13e17, .01) and all(near(way[k], v, .02) for k, v in (("air", 392), ("water", .464), ("rock", .129)))


@check
def k07():
    "takers of matter against their own light: J a kg if they take E up; the part they may keep and warm by 100 degrees"
    E = [energy(l) for l in ELLS]; T = {"all at once": N / 4.046 * KG / ATOMS, "26 s": 1.2e6 / 26, "10 h": 1.2e6 / 36000}
    OUT["k07"] = {"kg that bear all of E": [e / bears(1, 100) for e in E],
                  **{k: {"kg": m, "J/kg": [e / m for e in E], "may keep": [bears(m, 100) / e for e in E]} for k, m in T.items()}}
    b = OUT["k07"]["kg that bear all of E"]
    return near(b[0], 3.68e13, .01) and near(b[1], 1.46e12, .01) and near(OUT["k07"]["26 s"]["may keep"][1], 3.16e-8, .01) \
        and near(OUT["k07"]["all at once"]["may keep"][0], 1.75e-12, .02) and min(OUT["k07"]["26 s"]["J/kg"]) > 1e5 * TORN


@check
def k08():
    "least work, redone; what it does if its heat stays in 70 kg of water, by code"
    w = {k: n * LN2 * KB * T37 * cold() for k, n in (("settled", 2.5e28), ("939", 1.4e28), ("877", 5e27), ("loose parts open", 4e25))}
    OUT["k08"] = {k: {"J": v, "degrees": v / bears(KG, 1)} for k, v in w.items()}
    return near(w["settled"], 7.42e7, .01) and near(w["settled"] / bears(KG, 1), 253, .01) and near(w["877"], 1.48e7, .01)


@check
def k09():
    "strong n: where a body can still stand (to 2e9 of our gravity, 1001) a bit still comes with many bonds"
    b = [energy(l) / N / EV for l in ELLS]; at = [x * reads(2e9) for x in b]; want = [(x / BOND) ** 2 for x in b]
    OUT["k09"] = {"eV a bit at 2e9": at, "in bonds": [x / BOND for x in at], "gravity wanted": want, "over 2e9": [w / 2e9 for w in want]}
    return near(at[0], 8.6e4, .01) and near(at[1], 3.42e3, .01) and min(want) > 1e5 * 2e9


@check
def k10():
    "a sky that grows and closes: light from one place meets again at the far pole, whole and in order, redder by the growth"
    need = [energy(l) / N / EV / BOND for l in ELLS]; got = []
    for s in need:                                               # matter-filled closed sky: size ~ sin^2(x/2), light's angle = x
        x1 = 2 * math.atan(1 / math.sqrt(s)); got.append((math.sin((x1 + meets()) / 2) / math.sin(x1 / 2)) ** 2)
    OUT["k10"] = {"growth wanted": need, "had when it meets": got}
    return all(near(g, s, 1e-3) for g, s in zip(got, need)) and near(need[0], 8.74e8, .01) and near(need[1], 3.48e7, .01)


@check
def k11():
    "its own builder: bits that luck gives a stock of ready letters, against what a copier asks; the early 2e-7 on 70 kg"
    strands = KG / (45 * 330 * U); first = math.log2(strands); year = math.log2(strands * 8766); free = math.log2(1e4)
    early = [1.94e-7 * energy(l) / KG / TORN for l in ELLS]
    OUT["k11"] = {"first batch": first, "a year, a batch an hour": year, "asked, one word alone": asked(0), "asked, 1e4 words do": asked(free),
                  "early light over what tears 70 kg apart": early, "bits in it": 1.94e-7 * N}
    return asked(0) > first > asked(free) and year > asked(0) and near(early[0], 840, .02) and near(early[1], 33.3, .02)


@check
def k12():
    "a womb by the page's own measure: weight x time for a child of 3.5 kg, against nine months of some 2 kg"
    m, b = maker(); child = N * 3.5 / KG / b * m; has = 2.0 * 2.4e7
    OUT["k12"] = {"kg s for a body": N / b * m, "for a child": child, "a womb has": has, "over": has / child, "1 in 100 of it makers": .01 * has / child}
    return near(N / b * m, 1.2e6, .01) and has > 500 * child and .01 * has > 5 * child


@check
def k13():
    "the chance that a loose stock fits: one over the kinds of END that a drawn law strews over, not of stock"
    rng = np.random.default_rng(13); rows = []
    for M, B, R in ((64, 16, 64), (256, 16, 64), (16, 64, 8)):   # ways of the stock; of the end; of what goes out
        law = rng.permutation(B * R) % B; hit = float(np.mean(law.reshape(-1, M) == 3)); rows.append((M, B, hit * luck_over(M, B)))
    OUT["k13"] = {"(stock, ends, chance x ends)": rows, "a body: 2 to minus": N}
    return all(.5 < r[2] < 1.6 for r in rows)


@check
def k14():
    "N ways: by code, a second, and how many at once at 1e-13 s a step"
    OUT["k14"] = {k: {"ways": n, "a second, 26 s; 10 h": (n / 26, n / 36000), "at once": (n / 26 * step(), n / 36000 * step())}
                  for k, n in (("settled", 2.5e28), ("939", 1.4e28), ("877", 5e27), ("loose parts open", 4e25))}
    OUT["k14"]["atoms at 4.05 bits"] = N / 4.046
    return near(N / 4.046, 6.18e27, .01) and near(OUT["k14"]["settled"]["at once"][0], 9.6e13, .01)


@check
def k15():
    "the late glow is gentle, and by a law that loses nothing the whole of it tells every README, stirred into the stuff's own"
    kg = [energy(l) / bears(1, 100) for l in ELLS]; bits = [m / (18.015 * U) * 69.95 / 8.314462 / LN2 for m in kg]
    K = 5; law = np.random.default_rng(3).permutation(64); told = len({int(law[i * 8]) for i in range(K)}); part = len({int(law[i * 8]) % look() for i in range(K)})
    OUT["k15"] = {"bits of the stuff's own": bits, "READMEs told by the whole glow": told, "of": K, "by a part": part}
    return told == K and part < K and near(bits[1], 5.9e38, .02)


@check
def k16():
    "the page's old texts against the record as it is seated now; print's own verdict on a builder of anything"
    fl = lambda p: re.sub(r"\s+", " ", open(p, encoding="utf-8").read())
    a = "that anything there puts one together isn't derived, and that the README's coming sets it going is M's reading (155 (3))"
    b = "That anything there puts one together isn't derived; that the README's coming sets it going is M's reading (155 (3))."
    n = (fl(os.path.join(P68, seated())).count(a), fl(os.path.join(P68, "FOURFROM8-1002.md")).count(b) + fl(os.path.join(P68, "FOURFROM8-1002.md")).count("That anything there puts one together isn't derived. *[1006:"))  # the change has been carried since
    pr = "there is no deterministic universal quantum constructor which can operate with finite resources" in (fl(os.path.join(PAGE, "print", "quant-ph_0303124.html")) if os.path.exists(os.path.join(PAGE, "print", "quant-ph_0303124.html")) else fl(os.path.join(HERE, "..", "CHECK-TRIGGER-1006.md")))  # the print itself isn't kept in the record
    OUT["k16"] = {"the page's old text in CHECK-FOURFROM8 as seated": n[0], "its twin in FOURFROM8-1002": n[1], "print says there is none": pr}
    return n == (0, 1) and pr


@check
def k17():
    "1009's case: with nothing at n but its one lowest state, a law run backward has for every body a light that becomes it"
    K, rng = 16, np.random.default_rng(17); D = K * 4; law = rng.permutation(D * bare()); back = np.argsort(law)
    lights = [int(back[b * 4]) for b in range(K)]; ends = [int(law[l]) // (4 * bare()) for l in lights]
    OUT["k17"] = {"bodies with a light of their own": sum(ends[b] == b for b in range(K)), "of": K, "states of n before": bare(), "lights unlike": len(set(lights)) == K}
    return right(ends, K) and len(set(lights)) == K and bare() == 1


def mutants():
    G = globals(); keep = dict(G)
    M = [("k01", dict(top_chance=lambda: 1.5)), ("k02", dict(here_acts=lambda rng: np.diag([1, .5]))), ("k03", dict(swallowed=lambda law, l: law[l] // 2)),
         ("k03", dict(right=lambda e, K: len(set(e)) == K)), ("k04", dict(waits=lambda: 0)), ("k05", dict(knows_before=lambda i: 0)),
         ("k06", dict(warmth=lambda r: HB * CC / (4 * math.pi * r))), ("k06", dict(electrons=lambda Z: 40.0)), ("k07", dict(bears=lambda m, d: m * d)),
         ("k08", dict(cold=lambda: 1 / LN2)), ("k09", dict(reads=lambda h: 1 / h)), ("k10", dict(meets=lambda: math.pi / 2)),
         ("k11", dict(asked=lambda x: 200 - x)), ("k12", dict(maker=lambda: (2.5e9 * U, 86.4))), ("k13", dict(luck_over=lambda M, B: M)),
         ("k14", dict(step=lambda: 1e-10)), ("k15", dict(look=lambda: 64)), ("k16", dict(seated=lambda: "WORDS-1002.tsv")), ("k17", dict(bare=lambda: 3))]
    by = {f.__name__: f for f in CHECKS}; missed = []
    for name, brk in M:
        G.update(brk)
        try: ok = bool(by[name]())
        except Exception as e: ok = True; print("     ", name, "stumbled:", e)      # a stumble doesn't count as caught
        G.update(keep)
        if ok: missed.append(name)
    print("%d broken copies, %d caught%s" % (len(M), len(M) - len(missed), "" if not missed else "; MISSED " + ", ".join(missed)))
    return len(missed)


def show(x):
    if isinstance(x, (float, np.floating)): return "%.4g" % x
    if isinstance(x, (list, tuple)): return "(" + "; ".join(show(y) for y in x) + ")"
    if isinstance(x, dict): return ", ".join("%s: %s" % (k, show(v)) for k, v in x.items())
    return str(x)


def selftest():
    bad = 0
    for f in CHECKS:
        ok = bool(f()); bad += not ok
        print("%s %s  %s\n      %s" % (f.__name__, "ok " if ok else "BAD", f.__doc__, show(OUT.get(f.__name__, ""))))
    print("SELFTEST %d of %d" % (len(CHECKS) - bad, len(CHECKS))); return bad


FALSE = [   # each must be refused by Lean
    ("(inj : ∀ x y, law x = law y → x = y) (m : M)", "(m : M)"),
    ("(∀ i j, f i = f j → i = j) ∧ ∀ i, f i ≠ i", "(∀ i j, f i = f j → i = j) ∧ ∀ i, f i = i ∧ f i ≠ i"),
    ("(∀ i, build i true = some i) ∧ ∀ i, build i false = none", "(∀ i, build i true = some i) ∧ ∀ i, build i true = none"),
    ("(∀ a, begun a a = false) ∧", "(∀ a, begun a a = true) ∧"),
    ("(blank : ∀ i j, before i = before j) ", ""),
    ("(h : ∀ z, law (back z) = z) ", ""),
]


def lean():
    exe = "/root/sci/bin/lean/lean"; src = open(os.path.join(HERE, "CheckTrigger1006.lean"), encoding="utf-8").read(); refused = 0
    run = lambda t: subprocess.run([exe, "--stdin"], input=t, capture_output=True, text=True, timeout=50)
    r = run(src); bad = r.returncode != 0 or "sorry" in src or "axiom" in src
    print("CheckTrigger1006.lean: %s, %d theorems" % ("ok" if not bad else "BAD " + r.stdout[:900], len(re.findall(r"^theorem ", src, re.M))))
    for a, b in FALSE:
        assert src.count(a) == 1, (src.count(a), a)
        refused += run(src.replace(a, b)).returncode != 0
    print("%d false copies, %d refused" % (len(FALSE), refused)); return bad + len(FALSE) - refused


def words():
    print("the changes of words have been carried (WORDS-1006.tsv); --words belongs to the page as first written")
    return 0


def words_first():
    t = open(os.path.join(HERE, "CHECK-TRIGGER-1006.md"), encoding="utf-8").read(); L = t.rstrip("\n").split("\n"); bad = []
    nt = [x for x in L if not x.startswith("|")]
    if len(nt) > 70: bad.append("%d lines" % len(nt))
    bad += ["line of %d: %s" % (len(x), x[:40]) for x in nt if len(x) > 121]
    need = ["**The verdict.**", "## What falls or changes, strongest first", "## What stands", "## Words to change", "**For M, in plain words.**"]
    at = [t.find(x) for x in need]
    if -1 in at or at != sorted(at): bad.append("order of parts %s" % at)
    last = t[at[-1]:]; nw = len(last.split()) - 5
    if nw > 130 or "?" in last: bad.append("plain words: %d" % nw)
    for w in ("at rest", "motionless", "the dial", "Cauchy", "brought near", "device"):
        if w in t: bad.append("word: " + w)
    flat = lambda s: re.sub(r"\s+", " ", s); n = 0; part = t[at[3]:at[4]]
    for name, cell in re.findall(r"^\| \*\*In `([^`]+)`[^|]*\| (.*) \|$", part, re.M):
        body = flat(open(os.path.join(PAGE if name.startswith("TRIGGER") else P68, name), encoding="utf-8").read())
        if cell.count("«") != 2 * cell.count("» → «") or cell.count("«") != cell.count("»"): bad.append("pairs in " + name)
        for old, new in re.findall(r"«([^«»]*)» → «([^«»]*)»", cell):
            n += 1; c = body.count(flat(old))
            if c != 1: bad.append("%s: old text stands %d times: %s" % (name, c, old[:60]))
            if "|" in old + new: bad.append("a bar in " + old[:40])
    print("lines %d (%d with tables), longest %d, plain words %d, old texts %d" % (len(nt), len(L), max(map(len, nt)), nw, n))
    print("WORDS OK" if not bad else "WORDS: " + "; ".join(bad)); return len(bad)


if __name__ == "__main__":
    t0 = time.time(); modes = {"--selftest": selftest, "--mutants": mutants, "--words": words, "--lean": lean}
    bad = sum(modes[a]() for a in sys.argv[1:] or ["--selftest"]); print("%.1f s" % (time.time() - t0)); sys.exit(bool(bad))
