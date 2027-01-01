#!/usr/bin/env python3
"""Does the README's arrival start the build at position n? (item 1006)  Own code; numpy for the small worlds.
--selftest  c01 to c18, each with its numbers     --mutants  a broken copy of each (all must be caught)
--words     the page's form, each old text once   --lean     Trigger1006.lean and its false copies
--tsv       writes TRIGGER-1006.tsv               (each mode under a minute, one process, one thread)
Pairs of numbers: l = 0.667 nm (an example); 10.607 micrometres.  Amounts marked 'recalled' are from memory."""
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
SCR = os.path.dirname(os.path.dirname(HERE))
P68 = "/home/user/Claude-Method-Works/research/warp-drive/docket68"
PI, LN2 = math.pi, math.log(2)
LP, CC, HB, EV, KB, U = 1.616255e-35, 2.99792458e8, 1.054571817e-34, 1.602176634e-19, 1.380649e-23, 1.66053906660e-27
N, ATOMS, KG, BONDS = 2.5e28, 6.7117e27, 70.0, 2.45e27          # record: bits, atoms, weight, water's bonds of a body
CODES = {"settled": 2.5e28, "shorter, 939": 1.4e28, "shortest told, 877": 5e27, "loose parts open": 4e25}
ELLS = (0.667e-9, 10.607e-6)
ROOM, T37 = 0.07, 310.0                                          # m3 of a body, K
TORN, BOIL, WARM = 5.1e7, 2.6e6, 4.19e3                          # water, J/kg: into atoms; boiled away; each degree (recalled)
CHEM = 1.2e10                                                    # J, all bonds of a body at the most (record)
OUT, CHECKS = {}, []


def check(f): CHECKS.append(f); return f
def near(a, b, tol): return abs(a / b - 1) < tol


# ---------- hooks that the broken copies change ----------
def hole(l):
    """radius and energy of a hole of N bits, smaller than l, with l's five-way gravity"""
    r = (4 * l * LP**2 * N * LN2 / (2 * PI**2)) ** (1 / 3)
    return r, 3 * PI * r * r * HB * CC / (8 * l * LP**2)


def chances(rule, starts, bodies):
    """one light, one set of starts: each body's chance"""
    return [sum(1 for s in starts if rule[s] == b) / len(starts) for b in bodies]


def best_total(D, m, K, rng, shared=1):
    """a law without loss on light (D ways) and matter (m ways, blank): sum over K bodies of the best chance any light
    gives each. shared=1: nothing of the light is at n beforehand"""
    d = D * m
    z = rng.normal(size=(d, d)) + 1j * rng.normal(size=(d, d)); q, _ = np.linalg.qr(z)
    lab = rng.permutation(d) % K; tot = 0.0
    for i in range(K):
        P = np.diag((lab == i).astype(float)); M = q.conj().T @ P @ q
        R = sum(M[np.ix_([a * m + s for a in range(D)], [a * m + s for a in range(D)])] for s in range(m)) / m
        tot += float(np.linalg.eigvalsh(R)[-1])
    return tot * shared


def after_kick(en, perm, T):
    p = np.exp(-en / T); p /= p.sum(); q = np.zeros_like(p); q[perm] = p; return p, q
def conv(x0): return 9 / 7 * x0                                  # g/cm2 a quick quantum goes before it turns to a pair
def least_quantum(d): return 2 * PI * HB * CC / (2 * d)          # light whose half wave is d
def bits_luck(tries): return math.log2(tries)
def own_heat(n): return n * LN2 * KB * T37                       # J, least work to set n bits at 37 C
def still(t, barrier): return barrier * EV / (KB * math.log(1e13 * t * BONDS))
def worker(): return 20 * math.log2(20), 2.5e6 * U               # a cell's protein maker: bits a second, kg (recalled)
def through(R): return 0.7 / (4 * PI * R * R)                    # part of an even glow that meets a body's 0.7 m2
def no_loss(rng, n): return rng.permutation(n)                   # a law that loses nothing: no two starts become one
def other(stock, ns): return [s for s in range(ns) if s != stock]
def at_n_before(i): return "blank"                               # what n has of README i before it arrives
def look(rho): return np.diag(np.diag(rho)).real                 # a witness looks: the chances stay, the mixture goes
def gain(): return 1.0                                           # bits that choosing can set at each doubling (estimate)
def flash(): return (0.2565 * 2 * math.log(124.8 * N / 2)) ** .25 * N ** -.25   # WAYOUT-1000, T3: part out while white


# ---------- the general statement, tried on small worlds ----------
@check
def c01():
    "one light on one matter: the bodies' chances add up to one at the most, whatever the law"
    worst = 0; bodies = range(3)
    for rule in itertools.product(range(4), repeat=4):           # every law on four starts; 3 is 'no body'
        p = chances(rule, range(4), bodies); worst = max(worst, sum(p))
        for q in (.25, .5, .75, 1.0):
            if sum(1 for x in p if x >= q) > 1 / q: return False
    OUT["c01"] = {"laws tried": 4**4, "largest sum of chances": worst}
    return worst == 1.0


@check
def c02():
    "a light of D ways: the chances over K bodies add up to D at the most, for laws without loss with quanta in"
    rng = np.random.default_rng(6); top = 0; rows = []
    for D, m, K in ((2, 2, 2), (2, 3, 6), (3, 4, 6), (2, 8, 16), (4, 4, 8), (1, 8, 8)):
        b = max(best_total(D, m, K, rng) for _ in range(12)); rows.append((D, m, K, round(b, 3))); top = max(top, b / D)
    OUT["c02"] = {"(ways of light, of matter, bodies, sum)": rows, "most, over D": top}
    return top <= 1 + 1e-9 and top > 0.5


@check
def c03():
    "every body has a light and a matter that become it with no builder; with any other matter that light does nothing"
    rng = np.random.default_rng(3); nl, ns = 64, 64              # ways of the light; starts of the stock
    law = rng.permutation(nl * ns); back = np.argsort(law); hit = got = tries = 0
    for body in range(ns):
        z = int(back[body]); light, stock = divmod(z, ns)        # run backward from (any light out 0, body)
        hit += int(law[light * ns + stock] % ns == body)
        for s in other(stock, ns): tries += 1; got += int(law[light * ns + s] % ns == body)
    OUT["c03"] = {"bodies reached": hit, "of": ns, "same light, other stock": got / tries, "chance alone": 1 / ns}
    return hit == ns and near(got / tries, 1 / ns, 0.5)


@check
def c04():
    "the old disorder has to leave: starts that one light turns into one body are no more than ways out times the body's"
    rng = np.random.default_rng(4); nl, ns = 8, 32; worst = 0
    for _ in range(200):
        law = no_loss(rng, nl * ns); light = int(rng.integers(nl)); body = int(rng.integers(ns))
        starts = [s for s in range(ns) if law[light * ns + s] % ns == body]; worst = max(worst, len(starts))
    forced = [z * ns + 5 for z in range(nl)]                     # the best law there is sends nl starts to body 5
    OUT["c04"] = {"most starts for one body": worst, "ways out": nl, "best law": len(set(forced))}
    return worst <= nl == len(set(forced))


@check
def c05():
    "heat's second law doesn't forbid it: chance after a push <= e^(work/kT) x chance in heat; E pays that bill"
    rng = np.random.default_rng(5); ok = True; T = 1.0
    for _ in range(300):
        en = rng.uniform(0, 5, 24); perm = rng.permutation(24); p, q = after_kick(en, perm, T)
        W = max(en[perm[i]] - en[i] for i in range(24)); A = rng.permutation(24)[:3]
        ok &= q[A].sum() <= math.exp(W / T) * p[A].sum() * (1 + 1e-12)
    over = [hole(l)[1] / own_heat(N) for l in ELLS]
    OUT["c05"] = {"least work at 37 C, J": own_heat(N), "E over it": over, "by code, J": {k: own_heat(v) for k, v in CODES.items()}}
    return bool(ok) and near(own_heat(N), 7.42e7, .01) and near(over[0], 2.08e11, .01) and near(over[1], 8.26e9, .01)


# ---------- what the light does ----------
@check
def c06():
    "the README's energy, and what comes with each of its bits"
    r = [hole(l) for l in ELLS]; E = [x[1] for x in r]
    OUT["c06"] = {"radius m": [x[0] for x in r], "E J": E, "beat s": [x[0] / CC for x in r],
                  "GeV with each bit": [e / N / EV / 1e9 for e in E], "bonds of 4.4 eV with each bit": [e / N / EV / 4.4 for e in E],
                  "GeV for each atom": [e / ATOMS / EV / 1e9 for e in E], "seconds of our Earth's sunlight": [e / 1.74e17 for e in E],
                  "times over since the Earth began": [4.5e9 * 3.156e7 * 1.74e17 / e for e in E],
                  "all bonds over E": [CHEM / e for e in E], "every nucleus undone and made again, J": KG / U * 8.8e6 * EV,
                  "light across an atom, beats": [2.19e-10 / x[0] for x in r],
                  "n's gravity over ours from which a bit comes with under a bond": [(e / N / EV / 4.4) ** 2 for e in E]}
    return near(E[0], 1.54e19, .01) and near(E[1], 6.13e17, .01) and near(OUT["c06"]["GeV with each bit"][0], 3.85, .01)


@check
def c07():
    "where it is taken up: way through each sky, and how hot"
    way = {k: conv(x0) * 10 / rho for k, x0, rho in (("gas between stars, a grain in each cm3", 63.0, 1.67e-21),
           ("our sky's mean", 63.0, 4.2e-28), ("air", 36.6, 1.2), ("water", 36.1, 1e3), ("rock", 27.0, 2.7e3))}   # m
    R = (3 * KG / (4 * PI * 1.67e-21)) ** (1 / 3); part = R / way["gas between stars, a grain in each cm3"]
    hot = []
    for l, depth in zip(ELLS, (1.7, 1.4)):                       # m of rock that hold 95 in 100 of it (recalled rule)
        V = 4 / 3 * PI * depth**3; hot.append((hole(l)[1] / V / 7.566e-16) ** .25)
    OUT["c07"] = {"way, m": way, "70 kg of thin gas: ball m": R, "it takes up, part": part, "J/kg": [part * hole(l)[1] / KG for l in ELLS],
                  "rock, all at once, K": hot}
    return near(way["rock"], .129, .01) and 1e-17 < part < 1e-16 and 1e8 < hot[0] < 3e8


@check
def c08():
    "how much matter E can change at the most, and how far that reaches in water"
    f = lambda e, q: (3 * e / q / (4 * PI * 1e3)) ** (1 / 3); E = [hole(l)[1] for l in ELLS]
    OUT["c08"] = {"torn into atoms, m": [f(e, TORN) for e in E], "boiled away, m": [f(e, BOIL) for e in E],
                  "ten degrees, m": [f(e, 10 * WARM) for e in E], "kg that take it up for 100 degrees": [e / (100 * WARM) for e in E],
                  "years a hot ball of rock stays warm": [f(e, BOIL) ** 2 / (PI**2 * 1e-6) / 3.156e7 for e in E]}
    return near(OUT["c08"]["boiled away, m"][0], 1122, .01) and near(OUT["c08"]["kg that take it up for 100 degrees"][1], 1.46e12, .01)


@check
def c09():
    "the trade in empty space: where a heap stays whole next to nothing of the README goes through it"
    dep = 2 * 10 / conv(36.1) * 2.0                              # MeV cm2/g left per quantum in a body 20 cm deep
    far = lambda gy: math.sqrt(3.9e27 / (4 * PI * gy * 6.241509e9 / dep * 1e4))
    a, b = far(TORN), far(4.0)
    OUT["c09"] = {"torn into atoms within, m": a, "README through it there": through(a), "a body dies within, km": b / 1e3,
                  "README through it there ": through(b), "bits it can at most be set by": N * through(b),
                  "J left in it": 4 * KG}
    return 200 < a < 400 and 800 < b / 1e3 < 1300 and through(a) < 1e-6 and through(b) < 1e-13


@check
def c10():
    "light that tells atom from atom by place carries hundreds of bonds; gentle light tells spots of 3e8 atoms"
    d = (ROOM / ATOMS) ** (1 / 3); q = least_quantum(d) / EV; spot = 2 * PI * HB * CC / (4.4 * EV) / 2; n = (spot / d) ** 3
    OUT["c10"] = {"room of an atom, m": d, "least quantum, eV": q, "in bonds of 4.4 eV": q / 4.4, "gentle spot, m": spot, "atoms in it": n,
                  "spots in a body": ROOM / spot**3, "bits each spot has to be told": N * spot**3 / ROOM,
                  "best plate in print, 5 nm: atoms a spot": (5e-9 / d) ** 3, "its bits over N": ROOM / 5e-9**3 / N}
    return near(q, 2837, .01) and near(n, 2.68e8, .01)


# ---------- what a build asks ----------
@check
def c11():
    "by luck: the bits that tries can set"
    yr = 3.156e7; kg70 = bits_luck(1e13 * yr * ATOMS); sky = bits_luck(1e120)
    strands = KG / (45 * 330 * U); cop = bits_luck(strands * 8766)
    OUT["c11"] = {"70 kg, each atom 1e13 tries a second, a year": kg70, "our whole sky, all its time": sky, "a body": N,
                  "70 kg of ready letters in strands of 45, made anew each hour, a year": cop, "the smallest copier in print, bits": 2 * 45,
                  "the smallest cell known, bits": 2 * 531e3, "a human list of genes, bits": 2 * 3.1e9}
    return near(kg70, 161, .01) and near(sky, 399, .01) and sky < N


@check
def c12():
    "no join wrong: how much worse the wrong one has to be; what the best copier known would leave"
    need = math.log(ATOMS) * KB * T37 / EV
    OUT["c12"] = {"eV a wrong join has to cost": need, "in kT": math.log(ATOMS), "wrong at one in 1e10": ATOMS * 1e-10}
    return near(need, 1.71, .01)


@check
def c13():
    "waiting half built: how cold, or how strong the joins"
    a = [still(t, .40) for t in (26, 36000)]; b = [math.log(1e13 * t * BONDS) * KB * T37 / EV for t in (26, 36000)]
    OUT["c13"] = {"K for water's bonds, 26 s; 10 h": a, "eV a join needs at 37 C": b}
    return near(a[0], 48.2, .01) and near(b[0], 2.57, .01) and b[1] < 3.0


@check
def c14():
    "the least taker: at once, in turns, and by the floor of nature"
    bits, m = worker(); per = 69.95 / 8.314462 / LN2 / 3          # bits an atom of warm water has (recalled entropy)
    kgs = N / bits * m
    OUT["c14"] = {"bits an atom can hold": per, "atoms that hold N at once": N / per, "over the body's": N / per / ATOMS,
                  "weight x time at a cell's pace, kg s": kgs, "kg for 26 s; 10 h": (kgs / 26, kgs / 36000),
                  "floor: atoms for one second, a step each 1e-13 s": N / per * 1e-13, "kg of that": N / per * 1e-13 * 10 * U,
                  "a copier, kg": 45 * 330 * U, "a loose stock's own disorder, bits": per * ATOMS}
    return near(N / per / ATOMS, .92, .01) and near(kgs, 1.2e6, .01)


@check
def c15():
    "what has reached n before the arrival is the same for every README: chance of this body 2^-N"
    K = 4; seen = sorted({at_n_before(i) for i in range(K)}); best = 0
    for plan in itertools.product(range(K), repeat=len(seen)):   # anything n may build from what it has beforehand
        best = max(best, sum(plan[seen.index(at_n_before(i))] == i for i in range(K)))
    OUT["c15"] = {"right at the best for": "%d in %d" % (best, K)}
    return best == 1


@check
def c16():
    "how much of its bits the light can bring while the face is white (record), and the chance that leaves"
    beats = flash(); left = N * (1 - beats)
    OUT["c16"] = {"part out in the beats": beats, "bits still to come": left, "chance of the body till then, 2^-": left}
    return near(beats, 1.92e-7, .02) and left > 2.4e28


@check
def c17():
    "a superposition: what a witness finds was there before, with the chance that the law had given it"
    rng = np.random.default_rng(7); z = rng.normal(size=(8, 8)) + 1j * rng.normal(size=(8, 8)); q, _ = np.linalg.qr(z)
    psi = q[:, 0]; p = np.abs(psi) ** 2; rho = np.outer(psi, psi.conj()); seen = look(rho)
    OUT["c17"] = {"chances before": float(p.sum()), "after": float(np.trace(seen)), "largest change": float(np.abs(np.diag(seen) - p).max())}
    return near(p.sum(), 1, 1e-9) and np.abs(np.diag(seen) - p).max() < 1e-12


@check
def c18():
    "a taker that comes by itself is too late: the README has gone by"
    warm = [(3 * hole(l)[1] / BOIL / (4 * PI * 1e3)) ** (2 / 3) / (PI**2 * 1e-6) for l in ELLS]; day = 36000.0
    print21 = 21 * 2; cell = 2 * 531e3
    gens = cell / gain() * 1200 / 3.156e7                            # one bit for each doubling of 20 min, at the most so
    OUT["c18"] = {"README gone after, s": day, "years to a cell's bits at one bit each 20 minutes": gens, "warm for, s": warm,
                  "bits luck sets on one star's planets (print)": print21}
    return gens * 3.156e7 > 1e4 * day and print21 < 90


# ---------- the broken copies ----------
def mutants():
    G = globals(); keep = dict(G)
    M = [
        ("c01", dict(chances=lambda r, s, b: [min(1, 2 * x) for x in keep["chances"](r, s, b)])),
        ("c02", dict(best_total=lambda D, m, K, rng: keep["best_total"](D, m, K, rng, shared=D))),
        ("c03", dict(other=lambda stock, ns: [stock])),
        ("c04", dict(no_loss=lambda rng, n: np.zeros(n, int) + 5 + 0 * rng.permutation(n) if rng.random() < .5 else rng.integers(0, 2, n))),
        ("c05", dict(own_heat=lambda n: n * KB * T37)),
        ("c05", dict(after_kick=lambda en, perm, T: (np.exp(-en / T) / np.exp(-en / T).sum(), np.eye(24)[int(np.argmax(en))] * 1e3))),
        ("c06", dict(hole=lambda l: (keep["hole"](l)[0], keep["hole"](l)[1] * 2))),
        ("c07", dict(conv=lambda x: x)),
        ("c08", dict(BOIL=4.19e5)),
        ("c09", dict(through=lambda R: 0.7 / (4 * PI * R))),
        ("c10", dict(least_quantum=lambda d: HB * CC / (2 * d))),
        ("c11", dict(bits_luck=lambda t: math.log(t))),
        ("c12", dict(ATOMS=6.7e23)),
        ("c13", dict(still=lambda t, b: b * EV / (KB * math.log(1e13 * t)))),
        ("c14", dict(worker=lambda: (20 * 20, 2.5e6 * U))),
        ("c15", dict(at_n_before=lambda i: str(i))),
        ("c16", dict(flash=lambda: 1.0)),
        ("c17", dict(look=lambda rho: np.eye(8)[0] * np.eye(8))),
        ("c18", dict(gain=lambda: 1e6)),
    ]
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
    if isinstance(x, float): return "%.4g" % x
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
    ("ps.length * q ≤ W\n  | [], W", "ps.length * q + 1 ≤ W\n  | [], W"),
    ("∀ i j, light i = light j → i = j :=\n  fun i j h => own i j (by rw [h])", "∀ i j, build (light i) = build (light j) → light i ≠ light j :=\n  fun i j h => own i j (by rw [h])"),
    ("(own : ∀ i j, join (answer (light i)) = join (answer (light j)) → i = j) :", "(own : ∀ i j, join (answer (light i)) = join (answer (light j)) → light i = light j) :"),
    ("(same : ∀ i j, at_n i = at_n j) ", ""),
    ("(h : ∀ z, law (back z) = z) ", ""),
    ("(law (l, m)).1 ≠ (law (l, m')).1 := by", "(law (l, m)).1 = (law (l, m')).1 := by"),
    ("(∀ i j, i < a → j < a → f i = f j → i = j) → a ≤ b", "(∀ i j, i < a → j < a → f i = f j → i = j) → a < b"),
    ("∃ answer : I → Unit → I, ∀ i j, answer i () = answer j () → i = j", "∃ answer : Unit → I, ∀ i j : I, i = j"),
    ("stands true false = false ∧ stands true true = true", "stands true false = true ∧ stands true true = true"),
]


def lean():
    exe = "/root/sci/bin/lean/lean"; src = open(os.path.join(HERE, "Trigger1006.lean"), encoding="utf-8").read(); bad = 0
    run = lambda t: subprocess.run([exe, "--stdin"], input=t, capture_output=True, text=True, timeout=50)
    r = run(src); bad += r.returncode != 0 or "sorry" in src or "axiom" in src
    print("Trigger1006.lean: %s, %d theorems" % ("ok" if r.returncode == 0 else "BAD " + r.stdout[:300], len(re.findall(r"^theorem ", src, re.M))))
    refused = 0
    for a, b in FALSE:
        assert src.count(a) == 1, (src.count(a), a)
        refused += run(src.replace(a, b)).returncode != 0
    print("%d false copies, %d refused" % (len(FALSE), refused)); return bad + len(FALSE) - refused


WHERE = {"CHECK-FOURFROM8-1002.md": "r1000/check/B/", "CHECK-ANYN-1001.md": "r1000/check/N/"}


def words():
    print("the changes of words have been carried (WORDS-1006.tsv); --words belongs to the page as first written")
    return 0


def words_first():
    t = open(os.path.join(HERE, "TRIGGER-1006.md"), encoding="utf-8").read(); L = t.rstrip("\n").split("\n"); bad = []
    nt = [x for x in L if not x.startswith("|")]
    if len(nt) > 90: bad.append("%d lines" % len(nt))
    bad += ["line of %d: %s" % (len(x), x[:40]) for x in nt if len(x) > 121]
    need = ["No second reader yet.", "**The answer.**", "## What goes against it, strongest first", "## What it does for the rows", "## Words to change", "**For M, in plain words.**"]
    at = [t.find(x) for x in need]
    if -1 in at or at != sorted(at): bad.append("order of parts %s" % at)
    last = t[at[-1]:]; nw = len(last.split()) - 5
    if nw > 130 or "?" in last: bad.append("plain words: %d" % nw)
    for w in ("at rest", "motionless", "the dial", "Cauchy", "brought near", "device"):
        if w in t: bad.append("word: " + w)
    flat = lambda s: re.sub(r"\s+", " ", s); n = 0; part = t[at[4]:at[5]]
    for name, cell in re.findall(r"^\| \*\*In `([^`]+)`[^|]*\| (.*) \|$", part, re.M):
        p = os.path.join(SCR, WHERE[name], name) if name in WHERE else os.path.join(P68, name)
        body = flat(open(p, encoding="utf-8").read())
        for old in re.findall(r"«([^«»]*)» →", cell):
            n += 1; c = body.count(flat(old.replace("¦", "|")))
            if c != 1: bad.append("%s: old text stands %d times: %s" % (name, c, old[:50]))
    if part.count("«") != part.count("»"): bad.append("marks")
    print("lines %d (%d with tables), longest %d, plain words %d, old texts %d" % (len(nt), len(L), max(map(len, nt)), nw, n))
    print("WORDS OK" if not bad else "WORDS: " + "; ".join(bad)); return len(bad)


def tsv():
    for f in CHECKS: f()
    o = OUT; g = lambda x: "%.3g" % x; two = lambda z: "%.3g; %.3g" % tuple(z)
    rows = [("id", "claim", "value", "how sure", "stands on", "check")]; add = lambda *z: rows.append(z)
    c5, c6, c7, c8, c9, c10, c11, c13, c14 = (o["c%02d" % k] for k in (5, 6, 7, 8, 9, 10, 11, 13, 14))
    add("G1", "one and the same light on one and the same matter: bodies that come with chance p each, at the most", "1/p", "exact", "chances add up to one", "c01, Lean chances_add_up")
    add("G2", "a light of D ways on matter that has none of the README: the chances over K bodies add up to, at the most", "D, so D/K on the mean", "exact (proof in the page, 3)", "quantum law", "c02; second road: programs are told apart, READ quant-ph/9703032, p. 2")
    add("G3", "if every README gives its own body, no two come as the same light, and n's matter answers no two alike", "2^N answers", "exact", "logic", "Lean light_must_tell, matter_must_answer")
    add("G4", "what is the same for every README can't tell which body: n before the arrival, and after all of it has gone by", "chance 2^-N", "exact", "nothing of the README is at n beforehand", "c15, Lean nothing_tells")
    add("G5", "for every body there is a light and a stock that become it, with no builder", "one start at the least", "exact", "a law that can be run backward", "c03, Lean a_start_for_every_body")
    add("G6", "the same light on any other stock", "chance alone", "computed on drawn laws", "the same", "c03")
    add("G7", "stocks that one light turns into one body are no more than the ways of what goes out", "count", "exact", "nothing lost", "c04, Lean old_disorder_goes_out, no_more_heaps_than_ways_out")
    add("G8", "a taker may be blank", "one state only", "exact", "logic", "Lean blank_will_do")
    add("G9", "the arrival is needed and not enough: nothing in the three sentences contradicts", "one world", "exact", "logic", "Lean needed_not_enough")
    add("G10", "chance of a state after a push of work W", "no more than e^(W/kT) times its chance in heat", "exact", "a law that keeps the count of states", "c05")
    add("L1", "the README's energy E, J", two(c6["E J"]), "computed", "Einstein's law in five directions, a hole of its own size", "c06")
    add("L2", "energy that comes with each bit, GeV", two(c6["GeV with each bit"]), "exact ratio E/N", "L1", "c06")
    add("L3", "the same in bonds of 4.4 eV", two(c6["bonds of 4.4 eV with each bit"]), "exact ratio", "L2", "c06")
    add("L4", "seconds of the sunlight that our Earth gets", two(c6["seconds of our Earth's sunlight"]), "computed; sunlight recalled", "L1", "c06")
    add("L5", "times over since the Earth began", two(c6["times over since the Earth began"]), "estimate", "L4", "c06")
    for k, v in c7["way, m"].items(): add("W " + k, "way a quick quantum goes before it turns to a pair, m", g(v), "computed; densities and print's lengths recalled", "light's known law", "c07")
    add("L6", "thin gas with 70 kg in it: part of E it takes up; J for each kg", "%s; %s" % (g(c7["it takes up, part"]), two(c7["J/kg"])), "computed", "the same", "c07")
    add("L7", "rock that takes all of it at once, K", two(c7["rock, all at once, K"]), "estimate", "recalled depth", "c07")
    add("L8", "water torn into atoms; boiled away; warmed ten degrees, radius m, at the most", " / ".join(two(c8[k]) for k in ("torn into atoms, m", "boiled away, m", "ten degrees, m")), "computed bound", "energy is kept; water's heats recalled", "c08")
    add("L9", "what takes all of E up and warms no more than 100 degrees, kg of water", two(c8["kg that take it up for 100 degrees"]), "computed bound", "the same", "c08")
    add("L10", "a ball of rock as hot as E can make it stays warm, years", two(c8["years a hot ball of rock stays warm"]), "estimate", "heat's way through rock recalled", "c08")
    add("L11", "a heap in empty space is torn into atoms within, m; part of the README that goes through 0.7 m2 there", "%s; %s" % (g(c9["torn into atoms within, m"]), g(c9["README through it there"])), "estimate", "an even glow; 2 MeV for each g/cm2", "c09")
    add("L12", "a living body dies within, km; part of the README that goes through it there", "%s; %s" % (g(c9["a body dies within, km"]), g(c9["README through it there "])), "estimate", "the same; 4 J a kg", "c09")
    add("L13", "part of the bits out while the face is white, own size", g(o["c16"]["part out in the beats"]), "record, done again", "WAYOUT-1000, T3", "c16")
    add("P1", "light that tells one atom's place from the next: least quantum, eV; in bonds", two((c10["least quantum, eV"], c10["in bonds of 4.4 eV"])), "computed; half a wave to a place", "light's wave", "c10")
    add("P2", "gentle light (under a bond a quantum): atoms in the least spot it tells; bits each spot would have to be told", two((c10["atoms in it"], c10["bits each spot has to be told"])), "computed", "the same", "c10")
    add("P3", "best plate in print, 5 nm lines: atoms a spot; its bits over N", two((c10["best plate in print, 5 nm: atoms a spot"], c10["its bits over N"])), "computed on READ 2402.18234", "one bit a spot", "c10")
    add("A1", "least work to set N bits at 37 C, J; by code: " + ", ".join(c5["by code, J"]), g(c5["least work at 37 C, J"]) + "; " + ", ".join(g(v) for v in c5["by code, J"].values()), "exact bound", "heat's second law", "c05")
    add("A2", "E over that", two(c5["E over it"]), "computed", "A1, L1", "c05")
    add("A3", "bits that luck sets: 70 kg in a year; our whole sky in all its time", two((c11["70 kg, each atom 1e13 tries a second, a year"], c11["our whole sky, all its time"])), "computed bound; 1e120 READ quant-ph/0110141, p. 1", "a try each step", "c11")
    add("A4", "a wrong join has to cost, eV, for none wrong among all atoms at 37 C", g(o["c12"]["eV a wrong join has to cost"]), "computed", "heat", "c12")
    add("A5", "half built it may wait with water's bonds only under, K (26 s; 10 h)", two(c13["K for water's bonds, 26 s; 10 h"]), "estimate", "0.40 eV, 1e13 tries a second (record)", "c13")
    add("A6", "or at 37 C with joins over, eV", two(c13["eV a join needs at 37 C"]), "estimate", "the same", "c13")
    add("T1", "a taker that answers at once: atoms; over the body's", two((c14["atoms that hold N at once"], c14["over the body's"])), "estimate", "4.05 bits an atom, warm water (recalled)", "c14")
    add("T2", "a taker in turns at a cell's pace: weight x time, kg s; kg for 26 s; for 10 h", "%s; %s" % (g(c14["weight x time at a cell's pace, kg s"]), two(c14["kg for 26 s; 10 h"])), "estimate", "86 bits a second and 2.5 million units of weight (recalled)", "c14")
    add("T3", "floor: kg for one second, each atom a step in 1e-13 s", g(c14["kg of that"]), "estimate", "the same", "c14")
    add("T4", "smallest copier in print, bits; smallest cell known; a human's list", "%s; %s; %s" % (c11["the smallest copier in print, bits"], g(c11["the smallest cell known, bits"]), g(c11["a human list of genes, bits"])), "READ 2602.23268, p. 5; recalled; recalled", "two bits a letter", "c11")
    add("T5", "letters that luck joins rightly: one star's planets; a galaxy; our whole visible sky. Wanted: 40 to 100", "21; 27; 32", "READ 1911.08092, p. 4", "its own rates", "-")
    add("T6", "years from there to a cell's bits, at one bit for each 20 minutes", g(o["c18"]["years to a cell's bits at one bit each 20 minutes"]), "estimate, a least", "choosing one of two", "c18")
    add("S1", "a witness picks among what is there, with the chances the law has given, and adds nothing", "0", "exact", "quantum law", "c17")
    add("L14", "n's gravity over ours from which a bit comes with under one bond, by n's own measure", two(c6["n's gravity over ours from which a bit comes with under a bond"]), "computed", "E reads 1/sqrt(h) as much there (786)", "c06")
    add("T7", "a loose stock's own disorder, bits: the chance that it just fits a given light is 2 to minus that", g(c14["a loose stock's own disorder, bits"]), "estimate", "4.05 bits an atom (recalled)", "c14")
    for r, st in (("R5", "general part stands by itself (mathematics); the README's case on one named premise, TAKER"), ("E2xs", "no trigger, no builder in its newest words"), ("E3", "no trigger; 'would take up' says no builder"),
                  ("RECON", "register's words lean on a builder ('is reconstructed'); the proposed ones don't"), ("R4", "no trigger: bits between two stories"), ("ARRIVALs", "hands the rebuild to R5, so to TAKER"), ("R1, R2", "names; as claims they'd ask for TAKER")):
        add("ROW " + r, "see TRIGGER-1006.md, What it does for the rows", "155 (3) no longer used", st, "named there", "-")
    with open(os.devnull if os.path.exists(os.path.join(HERE, "..", "TRIGGER-1006.tsv")) else os.path.join(HERE, "TRIGGER-1006.tsv"), "w", encoding="utf-8") as h:  # the seated table stands
        for z in rows:
            assert len(z) == 6 and not any("\t" in str(c) for c in z), z; h.write("\t".join(map(str, z)) + "\n")
    print("%d rows" % (len(rows) - 1)); return 0


if __name__ == "__main__":
    t0 = time.time(); rc = 0
    todo = {"--selftest": selftest, "--mutants": mutants, "--lean": lean, "--words": words, "--tsv": tsv}
    for a in sys.argv[1:] or ["--selftest"]:
        if a not in todo: sys.exit(__doc__)
        rc += todo[a]()
    print("%.1f s" % (time.time() - t0)); sys.exit(bool(rc))
