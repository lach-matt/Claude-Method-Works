#!/usr/bin/env python3
"""spec_needs.py -- item 717, a helper's own calculation: which step each part of a body is on, what "need" can mean,
what moves and is still remembered, how slow the read may be, and other things.  Made without seeing to_spec.py.

COMPUTED, EXACT (whole fractions or small matrices):
  N1 if the kept parts' next step does not depend on the dropped ones, any redraw of the dropped is exact for the kept.
  N2 if it depends by at most e a step, the kept parts' whole path is off by at most 1-(1-e)^n; that is reached.
  N3 if the dropped part forgets with odds f a step, the error stays under e/f however long one waits.
  N4 remembered and not needed; N5 needed and not remembered; N6 need of the read's value never exceeds memory.
  N7 one and two qubits: which half of a control qubit a target needs.
  N8 a reversible motion (integers): places alone forget all, places with speeds forget nothing.
  W1 like molecules that wander: what is left of their spin patterns, exactly, on small cases.
  R2 a record with parts read at different times: wrong as a snapshot, right as what it is.
COMPUTED on standard figures from memory (not looked up: no outside services) or on stays_put.py's guesses:
  V vibrations; S spins; M slow modes; R1 changes during a read; R3 messengers and dose; T other things.
READ: stays_put.py (table), open_readme.py (write times), both imported from the record.
ASSUMED: every relaxation time (marked in POOLS), wander speeds, counts of channels, signals and kinds.
Run: python3 -B spec_needs.py   |   --selftest   |   --mutants
"""
import math, os, sys
from fractions import Fraction as F
from itertools import permutations, product

import numpy as np

sys.dont_write_bytecode = True
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import stays_put as sp  # noqa: E402

LN2, KB, TB, NA, C, E, HP = math.log(2), 1.380649e-23, 310.0, 6.02214076e23, 299792458.0, 1.602176634e-19, 6.62607015e-34
WRITES = {"smallest l, light": (0.1134, 0.1474), "largest l, charges": (0.0249, 0.2060),
          "largest l, light": (3.195, 4.186)}
AT = 4.1e25                                              # the size WRITES are for; a write goes as size^(4/3)
VOL, TIMES = 0.070, (0.05, 0.5, 5.0)
MUT = {}


def h(ps):
    return -sum(p * math.log2(p) for p in map(float, ps) if p > 0)


def tv(p, q):
    return sum(abs(p.get(k, 0) - q.get(k, 0)) for k in set(p) | set(q)) / 2


# ------------------------------------------------------------------ Q2: small exact chains.  A state is (k, d)
def paths(step, start, n):
    """law of the kept part's whole path over n steps, and of (path, d) at the end.  step(k, d) -> {(k2, d2): odds}"""
    law = {((k,), d): p for (k, d), p in start.items()}
    for _ in range(n):
        new = {}
        for (path, d), p in law.items():
            for (k2, d2), q in step(path[-1], d).items():
                key = (path + (k2,), d2)
                new[key] = new.get(key, 0) + p * q
        law = new
    kept = {}
    for (path, _), p in law.items():
        kept[path] = kept.get(path, 0) + p
    return kept, law


def n1():
    """K walks on 3 places by its own law; D is pushed about by K.  Any start of D gives K the same path"""
    def step(k, d):
        up = F(1, 3) if not (MUT.get("leaks") and d) else F(1, 2)          # the mutant: K listens to D
        out = {}
        for k2, p in (((k + 1) % 3, up), (k, 1 - up)):
            for d2, q in ((1 - d, F(k + 1, 5)), (d, 1 - F(k + 1, 5))):
                out[k2, d2] = out.get((k2, d2), 0) + p * q
        return out
    a = paths(step, {(0, 0): F(1)}, 5)[0]
    b = paths(step, {(0, 1): F(1)}, 5)[0]
    c = paths(step, {(0, 0): F(2, 7), (0, 1): F(5, 7)}, 5)[0]
    joint = [paths(step, {(0, d): F(1)}, 1)[1] for d in (0, 1)]
    return tv(a, b), tv(a, c), tv(*joint)


def n2(n=6, e=F(1, 10)):
    """K breaks with odds e a step if d = 1, never if d = 0; d stays.  The worst case, and the bound"""
    step = lambda k, d: {(1, d): F(1)} if k else ({(1, d): e, (0, d): 1 - e} if d else {(0, d): F(1)})
    got = tv(paths(step, {(0, 1): F(1)}, n)[0], paths(step, {(0, 0): F(1)}, n)[0])
    rng, worst = np.random.default_rng(717), F(0)
    for _ in range(20):                                  # random chains that lean on d by at most e
        base = {k: F(int(rng.integers(1, 9)), 10) for k in (0, 1)}
        lean = {k: e * F(int(rng.integers(0, 11)), 10) for k in (0, 1)}
        turn = F(int(rng.integers(0, 11)), 10)
        def st(k, d):
            up = base[k] + lean[k] * d
            return {(k2, d2): p * q for k2, p in ((1, up), (0, 1 - up)) for d2, q in ((1 - d, turn), (d, 1 - turn))}
        worst = max(worst, tv(paths(st, {(0, 1): F(1)}, 5)[0], paths(st, {(0, 0): F(1)}, 5)[0]) / (1 - (1 - e) ** 5))
    return got, 1 - (1 - e) ** n, worst


def n3(n=12, e=F(1, 10), f=F(1, 2)):
    """D is drawn afresh with odds f a step (fair).  K leans on D by e.  How far off for ever: at most e/f"""
    def step(k, d):
        up = F(1, 2) + e * d
        return {(k2, d2): p * (f / 2 + (1 - f) * (d == d2)) for k2, p in ((1, up), (0, 1 - up)) for d2 in (0, 1)}
    out = []
    for m in (2, 6, n):
        out.append(tv(paths(step, {(0, 1): F(1)}, m)[0], paths(step, {(0, 0): F(1)}, m)[0]))
    return out, sum(e * (1 - f) ** j for j in range(n)), e / f


def info(joint):
    a, b = {}, {}
    for (x, y), p in joint.items():
        a[x] = a.get(x, 0) + p
        b[y] = b.get(y, 0) + p
    return h(a.values()) + h(b.values()) - h(joint.values())


def n456(n=3):
    """N4: d stays for ever and touches nothing.  N5: d is a fresh coin each step, and k turns over when it is 1"""
    idle = lambda k, d: {(1 - k, d): F(1, 3), (k, d): F(2, 3)}
    fresh = lambda k, d: {(k ^ d, d2): F(1, 2) for d2 in (0, 1)}
    stuck = lambda k, d: {(k, 0): F(1)}                                    # the loose part left out, not redrawn
    def mem(step):
        j = {}
        for d in (0, 1):
            for (path, d2), p in paths(step, {(0, d): F(1)}, n)[1].items():
                j[d, (path[-1], d2)] = j.get((d, (path[-1], d2)), 0) + p / 2
        return info(j)
    k_off = lambda st, a, b: tv(paths(st, a, n)[0], paths(st, b, n)[0])
    one, two = {(0, 0): F(1)}, {(0, 1): F(1)}
    fair = {(0, 0): F(1, 2), (0, 1): F(1, 2)}
    left_out = tv(paths(fresh, fair, n)[0], paths(stuck, one, n)[0])
    # N6: what the read's d can tell of k's path after n steps, against what the thing at n still holds of it
    slow = lambda k, d: {(k2, d2): (F(1, 2) + F(2 * d - 1, 4) * (1 if k2 else -1)) * (F(3, 4) if d2 == d else F(1, 4))
                         for k2 in (0, 1) for d2 in (0, 1)}
    at, after = {}, {}
    for d in (0, 1):
        for (path, d2), p in paths(slow, {(0, d): F(1)}, 2)[1].items():
            at[d, (path[-1], d2)] = at.get((d, (path[-1], d2)), 0) + p / 2
        for (path, d2), p in paths(slow, {(0, d): F(1)}, 5)[1].items():
            after[d, path[3:]] = after.get((d, path[3:]), 0) + p / 2
    return {"idle": (mem(idle), k_off(idle, one, two)), "fresh": (mem(fresh), left_out), "n6": (info(after), info(at))}


def n7(turn=0.2):
    """a control qubit d and a target k: k turns by an angle if d = 1.  What k sees if d's phase, or all d, is dropped"""
    c, s = math.cos(turn / 2), math.sin(turn / 2)
    u = np.eye(4, dtype=complex)
    u[2:, 2:] = [[c, -1j * s], [-1j * s, c]]                               # d is the first qubit
    def target(rd, rk):
        r = (u @ np.kron(rd, rk) @ u.conj().T).reshape(2, 2, 2, 2)
        return np.einsum("abac->bc", r)
    dist = lambda a, b: float(np.abs(np.linalg.eigvalsh(a - b)).sum() / 2)
    psi = np.array([0.6, 0.8j])
    rd, k0 = np.outer(psi, psi.conj()), np.diag([1.0, 0.0])
    phase = dist(target(rd, k0), target(np.diag(np.diag(rd)), k0))
    whole = dist(target(np.diag([1.0, 0.0]), k0), target(np.eye(2) / 2, k0))
    return phase, whole, s / 2


def n8(n=31, steps=4, kick=1):
    """a cat map on whole numbers: x -> x+p, p -> x+2p (mod n), p unknown at the read, and shaken by one of `kick` ways a
    step.  Bits the later place holds of the earlier one; and the later place and speed together"""
    place, full = {}, {}
    for x0, p0 in product(range(n), repeat=2):
        for sh in product(range(kick), repeat=steps):
            x, p = x0, p0
            for z in sh:
                x, p = (x + p) % n, (x + 2 * p + z) % n
            place[x0, x] = place.get((x0, x), 0) + 1
            full[x0, (x, p)] = full.get((x0, (x, p)), 0) + 1
    tot = n * n * kick ** steps
    return tuple(info({k: v / tot for k, v in j.items()}) for j in (place, full)) + (math.log2(n),)


# ------------------------------------------------------------------ Q1: vibrations and spins
def vib(cm):
    x = 1.438777 * cm / TB
    return math.exp(-x), (x / math.expm1(x) - math.log1p(-math.exp(-x))) / LN2


def spin(t, t1, t2, quantum=True):
    """bits a spin one-half still holds after t.  Shared state counted: up to 2.  Its up or down alone: up to 1"""
    if t1 == 0:
        return 0.0
    z, x = math.exp(-t / t1), math.exp(-t / min(t2, 2 * t1))
    if not quantum:
        return z * z / (2 * LN2) if z < 1e-3 else 1 - h([(1 + z) / 2, (1 - z) / 2])
    if max(z, x) < 1e-3:
        return (2 * x * x + z * z) / (2 * LN2)
    return 2 - h([(1 + 2 * x + z) / 4, (1 - 2 * x + z) / 4, (1 - z) / 4, (1 - z) / 4])


H2O = 2 * NA / 0.0180153
FAT_MOL, FAT_H = 9.2e24, 104
# name, spins, spins a molecule, wander m^2/s, molecules a m^3, then (T1, T2) in s: the Earth's field (5e-5 T), low end
# and high end; a strong magnet (1.5 T), low end and high end
POOLS = [
 ("water in tissue, 36 kg", 36 * H2O, 2, 1.5e-9, 3.3e28, ((.05, .05), (.10, .10)), ((.7, .045), (1.1, .09))),
 ("water in blood, 4 kg", 4 * H2O, 2, 2.0e-9, 3.3e28, ((.19, .19), (.40, .36)), ((1.2, .15), (1.5, .25))),
 ("free fluids, 2 kg", 2 * H2O, 2, 3.0e-9, 3.3e28, ((1.5, 1.5), (2.0, 1.8)), ((2.5, 1.0), (4.3, 2.2))),
 ("fat, 13.5 kg", FAT_MOL * FAT_H, FAT_H, 1.5e-11, 6.2e26, ((.08, .06), (.20, .12)), ((.25, .06), (.35, .10))),
 ("protein, dissolved half", 2.3e26, 3000, 1e-11, 1e24, ((.002, .002), (.02, .02)), ((.03, .002), (.10, .02))),
]
P31_BONE = 0.660 / 0.030974 * NA                         # spin one-half on a held place; its label swaps with neighbours
FIXED_H = 2.3e26                                         # protein that does not tumble: labels swap within 1e-3 s


def wander_cost(t, d, per_m3):
    """bits a molecule that say who has changed places with whom after t: log2(m/e), m = its likes in the volume that a
    wander of that length fills, (4 pi e D t)^(3/2)"""
    m = (4 * math.pi * math.e * d * t) ** 1.5 * per_m3
    return max(0.0, math.log2(m / math.e)) if m > 0 else 0.0


def spins(t, field, end, wander=True, quantum=True):
    """bits of the hydrogens' spins still held after t; field 0 low, 1 high; end 0 or 1 of the range"""
    tot = {}
    for name, n, per, d, dens, low, high in POOLS:
        t1, t2 = (low, high)[field][end]
        if MUT.get("cold"):
            t1, t2, d = 1e4, 1e4, 0.0                     # the mutant: a cold crystal's spins, held in place
        each = spin(t, t1, t2, quantum) * per
        if wander and not MUT.get("cold"):
            each = max(0.0, each - wander_cost(t, d, dens))
        tot[name] = n / per * each
    return tot


def w1(m, s):
    """m like molecules with s two-way spins each, all patterns alike, change places at random: bits left, exactly"""
    pats, tot = 2 ** s, 0.0
    for x in product(range(pats), repeat=m):
        ways = math.factorial(m)
        for p in set(x):
            ways //= math.factorial(x.count(p))
        tot += math.log2(ways)
    return m * s - tot / pats ** m


def w1_check():
    """the same by listing every change of places, for 3 molecules of 1 spin"""
    j = {}
    for x in product(range(2), repeat=3):
        for p in permutations(range(3)):
            y = tuple(x[i] for i in p)
            j[x, y] = j.get((x, y), 0) + F(1, 48)
    return info(j), w1(3, 1)


def held715(t, small=True):
    """715's count: each part's bits, by what it still holds after t"""
    out = 0.0
    for p in sp.PARTS:
        for i in range(40):
            s = math.exp(-t / math.exp(math.log(p[3]) + (i + 0.5) / 40 * math.log(p[4] / p[3])))
            out += p[2] / 40 * (spin(1.0, -1 / math.log(s), 1e-9, False) if small and 1e-300 < s < 1 else s)
    return out


def meet(w, more):
    """size and time that go together: t = w (N(t)/4.1e25)^(4/3)"""
    lo, hi = -3.0, 7.0
    for _ in range(60):
        m = (lo + hi) / 2
        big = w * ((held715(10 ** m) + more(10 ** m)) / AT) ** (4 / 3) > 10 ** m
        lo, hi = (m, hi) if big else (lo, m)
    return 10 ** lo, held715(10 ** lo) + more(10 ** lo)


# ------------------------------------------------------------------ Q3: slow modes and direct counts
ZETA = 1.341487257                                       # zeta(5/2)


def modes(d, t, v=VOL, fields=1.0):
    """bits still held after t by a field that evens out: every mode's -log2(1-r^2)/2, r = exp(-D k^2 t), added up"""
    return fields * v / (2 * math.pi ** 2) * (2 * d * t) ** -1.5 * math.sqrt(math.pi) / (8 * LN2) * ZETA


def modes_sum(d, t, v=VOL):
    k = np.linspace(0, 12 / math.sqrt(2 * d * t), 400001)[1:]
    return v / (2 * math.pi ** 2) * float((k * k * -0.5 * np.log2(-np.expm1(-2 * d * k * k * t))).sum() * (k[1] - k[0]))


def cutoff(d, t, v=VOL):
    """the plain count: volume times cutoff cubed over 6 pi^2, the cutoff where a mode has fallen to 1/e"""
    return v * (1 / (d * t)) ** 1.5 / (6 * math.pi ** 2)


FIELDS = [("warmth", 1.4e-7, 1.4e-7, 1, 1), ("salts and small molecules", 1.0e-9, 3e-10, 1e2, 1e4),
          ("proteins that drift", 2e-11, 1e-13, 1e3, 1e4), ("magnetism of the water's hydrogens", 3e-9, 1e-9, 3, 3)]
DIRECT = [("beat of the heart, as one phase", 10, 60, 5, 40), ("heart cells' own state, 3e9", 3e10, 3e11, 0, 1e10),
          ("nerve signals on their way, 1e9 to 1e10", 2e10, 1e13, 0, 1e12),
          ("voltage along nerve cells", 1e12, 1e16, 0, 1e14),
          ("channels, 1e17 to 1e18, slow states only", 1e16, 1e18, 1e15, 1e18),
          ("where each red cell is, 2.5e13", 5e14, 5e15, 1e13, 1e15), ("sound and sway", 1, 1e4, 0, 100)]


def moved():
    out = {}
    for t, a, b in ((0.05, 1, 2), (5.0, 3, 4)):
        lo = sum(modes(d, t, fields=k) for _, d, _, k, _ in FIELDS) + sum(r[a] for r in DIRECT)
        hi = sum(modes(d, t, fields=k) for _, _, d, _, k in FIELDS) + sum(r[b] for r in DIRECT)
        out[t] = (lo, hi)
    return out


def sound(t=0.05, np_m_mhz=5.76, c=1540.0):
    """modes of sound that ring for t in soft tissue (0.5 dB/cm/MHz), if nothing got out at the skin"""
    f = 1e6 / (np_m_mhz * c * t)
    return f, 4 / 3 * math.pi * VOL * (f / c) ** 3


# ------------------------------------------------------------------ Q4: the read
def changes(t0):
    """labels that hold for t0 and longer: how many bits, and how many change each second"""
    n = r = 0.0
    for p in sp.PARTS:
        lo, hi = max(p[3], t0), p[4]
        if hi > lo:
            per = p[2] / math.log(p[4] / p[3])
            n += per * math.log(hi / lo)
            r += per * (1 / lo - 1 / hi)
    return n, r


def r2(f=F(1, 10)):
    """two labels that only ever change together.  One read at 0, the other a step later.  As a snapshot; and as it is"""
    step = lambda s: {s: 1 - f, 1 - s: f}
    odd = f                                              # the two reads disagree: a state that never was
    law = {}
    for s0 in (0, 1):
        for s1, p in step(s0).items():
            for s2, q in step(s1).items():
                key = ((s0, s1), s2)
                law[key] = law.get(key, 0) + F(1, 2) * p * q
    rec = {}
    for (r, _), p in law.items():
        rec[r] = rec.get(r, 0) + p
    timed = {(r, y): rec[r] * step(r[1])[y] for r in rec for y in (0, 1)}  # knows the second was read later
    naive = {(r, y): rec[r] * (step(r[0])[y]) for r in rec for y in (0, 1)}  # takes the first as good for both
    if MUT.get("snapshot"):
        timed = naive
    return odd, tv(law, timed), tv(law, naive)


def bits_out(ev, across=0.28, window=1e-9):
    k = ev * E / (HP * C)
    return math.log2(2 * math.pi * k * k * across * window * ev * E / HP)


def compute():
    o = {"n1": n1(), "n2": n2(), "n3": n3(), "n456": n456(), "n7": n7(), "n8": (n8(), n8(kick=3), n8(kick=5))}
    o["vib"] = {c: vib(c) for c in (3400, 1650, 1000, 215, 50)}
    o["w1"] = (w1_check(), w1(3, 3) / 9, 1 - (math.log2(6)) / 9)
    o["spins"] = {(t, f, e, w, q): spins(t, f, e, w, q) for t in TIMES for f in (0, 1) for e in (0, 1)
                  for w in (True, False) for q in (True, False)}
    o["held"] = [(t, held715(t), held715(t, False)) for t in TIMES]
    tot = lambda f, w, more=0.0: (lambda t: sum(spins(t, f, 1, w).values()) + more)
    cases = {"as 715 had it": lambda t: 0.0, "spins, low field, wander left out": tot(0, False),
             "spins, high field, wander left out": tot(1, False), "spins, low field, wander in": tot(0, True),
             "spins, high field, wander in": tot(1, True), "the same and bone's phosphorus": tot(1, True, 2 * P31_BONE)}
    o["meet"] = {c: {k: tuple(meet(w, g) for w in ws) for k, ws in WRITES.items()} for c, g in cases.items()}
    o["modes"] = (modes(1.4e-7, .05), modes_sum(1.4e-7, .05), cutoff(1.4e-7, .05))
    o["moved"], o["sound"] = moved(), sound()
    o["read"] = [(t0, *changes(t0)) for t0 in (0.05, 5.0)]
    o["r2"] = r2()
    o["bits"] = {k: bits_out(v) for k, v in (("light 1 MeV", 1e6), ("light 100 keV", 1e5), ("electron 1 GeV", 1e9))}
    o["bits"]["magnetic charge"] = 214.0
    kt = KB * TB * LN2
    o["warm"] = [n * kt / (70 * 3500) for n in (4.4e25, 7.6e25, 2.5e28)]
    h_scatter = 0.211e-28
    settled = math.log(4.2e27) / h_scatter
    spec = math.log(5e26) / (6 * h_scatter)
    j = lambda fl: fl * 1e6 * E * 3.103e-3 * 70
    o["dose"] = (j(settled), j(spec), 350.0, 350 / (0.54 * 1e6 * E) * bits_out(1e6))
    slow = math.log(5e26) / 5.55e-28                      # thermal neutrons a m^2 that meet each carbon, 5.55 b
    o["neutron"] = (4.2e27 * 0.333e-28 * slow * 2.224e6 * E / 2, HP / (0.0253 * E))    # half of each capture stays
    o["skin"] = (4 / 3) * 0.98 * 5.670374e-8 * 306 ** 3 * 1.8 / (KB * LN2)       # bits a second in the body's own glow
    o["air"] = 101325 / (KB * 300) * 469 / 4 * 1.8 * 23
    return o


def checks(o):
    r = []
    add = lambda k, l, t, ok: r.append((k, l, t, bool(ok)))
    a = o["n1"]
    add("N1", "exact", "kept path off by %s and %s; the two together off by %s" % a, a[0] == a[1] == 0 and a[2] > 0)
    a = o["n2"]
    add("N2", "exact", "worst case %s, bound %s; 20 random chains reach %.2f of theirs" % (a[0], a[1], a[2]),
        a[0] == a[1] and a[2] <= 1)
    a = o["n3"]
    add("N3", "exact", "off by %.4f, %.4f, %.4f after 2, 6, 12 steps; bounds %.4f and %.2f" % (*a[0], a[1], a[2]),
        a[0][2] <= a[1] < a[2] and a[0][0] <= a[0][1] <= a[0][2])
    a = o["n456"]
    add("N4", "exact", "an idle part: %.0f bit remembered, kept parts off by %s without it" % a["idle"],
        a["idle"][0] == 1 and a["idle"][1] == 0)
    add("N5", "exact", "a fresh coin: %.0f bits remembered; left out, the kept part is off by %s" % a["fresh"],
        abs(a["fresh"][0]) < 1e-12 and a["fresh"][1] > F(1, 2))
    add("N6", "exact", "bits of the read that bear on what comes after %.3f, bits remembered %.3f" % a["n6"],
        0 < a["n6"][0] < a["n6"][1])
    a = o["n7"]
    add("N7", "exact", "dropping the control's phase: target off by %.0e; dropping it all: %.4f (sin/2 = %.4f)" % a,
        a[0] < 1e-15 and abs(a[1] - a[2]) < 1e-12)
    a = o["n8"]
    add("N8", "exact", "places alone hold %.3f of %.3f bits, places and speeds %.3f; shaken 3 and 5 ways a step: %.3f, "
        "%.3f" % (a[0][0], a[0][2], a[0][1], a[1][1], a[2][1]),
        abs(a[0][0]) < 1e-9 and abs(a[0][1] - a[0][2]) < 1e-9 and a[2][1] < a[1][1] < a[0][1] - 1)
    v = o["vib"]
    add("V", "computed", "odds of being awake: 3400 %.1e, 1650 %.1e; bits 3400 %.1e, 1650 %.1e, 50 %.1f" % (
        v[3400][0], v[1650][0], v[3400][1], v[1650][1], v[50][1]), v[3400][1] < 1e-5 and v[50][1] > 3)
    a = o["w1"]
    add("W1", "exact", "3 like molecules, 1 spin each: %.4f bits left of 3 (listed %.4f); 3 spins each: %.2f of all, "
        "%.2f if no two alike" % (a[0][1], a[0][0], a[1], a[2]), abs(a[0][0] - a[0][1]) < 1e-9 and a[1] >= a[2] - 1e-9)
    s = o["spins"]
    tot = lambda *k: sum(s[k].values())
    lo, hi = tot(.05, 0, 0, False, True), tot(.05, 1, 1, False, True)
    add("S1", "standard + computed", "spins at 0.05 s, wander left out: %.1e to %.1e bits; at 5 s %.1e to %.1e" % (
        lo, hi, tot(5., 0, 0, False, True), tot(5., 1, 1, False, True)),
        lo > 7.6e25 and tot(5., 1, 1, False, True) < 4.4e25)
    lo, hi = tot(.05, 0, 0, True, True), tot(.05, 1, 1, True, True)
    add("S2", "estimate", "wander in: 0.05 s %.1e to %.1e, 0.5 s up to %.1e, 5 s up to %.1e" % (
        lo, hi, tot(.5, 1, 1, True, True), tot(5., 1, 1, True, True)),
        s[.05, 1, 1, True, True]["water in tissue, 36 kg"] == 0 and hi > 7.6e25 and tot(.5, 1, 1, True, True) < 1e24)
    m = o["meet"]
    span = lambda c: [x for w in m[c].values() for x in w]
    lo, hi = tot(.05, 0, 0, True, False), tot(.05, 0, 1, True, False)
    add("S2b", "estimate", "the same, up or down only, as a read finds them, in the Earth's field: 0.05 s %.1e to "
        "%.1e" % (lo, hi), lo < hi < 6e26)
    add("S3", "estimate", "; ".join("%s %.1e to %.1e bits, %.2g to %.2g s" % (
        c, *(g(x[i] for x in span(c)) for i in (1, 0) for g in (min, max)))
        for c in m), abs(min(x[1] for x in span("as 715 had it")) / 4.39e25 - 1) < 0.01
        and max(x[1] for x in span("the same and bone's phosphorus")) < 5e26)
    a = o["modes"]
    add("M1", "computed", "warmth at 0.05 s: %.2e bits (added up %.2e; plain count %.2e)" % a,
        abs(a[0] / a[1] - 1) < 1e-3 and 0.05 < a[0] / a[2] < 2)
    a = o["moved"]
    add("M2", "estimate", "moved and remembered: 0.05 s %.0e to %.0e bits, 5 s %.0e to %.0e; sound: up to %.0f Hz, %.1f "
        "modes" % (*a[.05], *a[5.0], *o["sound"]), a[.05][1] < 1e-3 * 4.4e25 and a[5.0][1] < a[.05][1])
    a = o["read"][0]
    add("R1", "on the record's guesses", "held for 0.05 s and more: %.1e bits, %.1e change a second: %.0e in 320 zs, "
        "%.0e in 2.5e-17 s, %.0e in 1e-14 s" % (a[1], a[2], a[2] * 3.2e-19, a[2] * 2.5e-17, a[2] * 1e-14),
        a[2] * 3.2e-19 > 1)
    a = o["r2"]
    add("R2", "exact", "never-was records %s; made as a timed record off by %s, as a snapshot %s" % a,
        a[0] > 0 and a[1] == 0 and a[2] > 0)
    b, d = o["bits"], o["dose"]
    add("R3", "computed", "fewest messengers for 4.4 to 7.6e25 bits: " + "; ".join(
        "%s %.1e to %.1e (settled %.1e)" % (k, 4.4e25 / v, 7.6e25 / v, 2.5e28 / v) for k, v in b.items()),
        abs(b["light 1 MeV"] - 118) < 1)
    add("R4", "estimate", "left in the body: settled %.1e J, to spec %.1e, deadly %.0f; what a harmless dose brings out "
        "at most %.0e bits" % d, d[1] > 1e12 * d[2] and d[3] < 1e-6 * 4.4e25)
    add("R5", "computed", "kT ln2 a bit: %.2f to %.2f degrees to spec, %.0f settled" % tuple(o["warm"]),
        o["warm"][1] < 1 and o["warm"][2] > 100)
    add("R6", "estimate", "slow neutrons, 0.025 eV and 1.8 A: %.0e J left, still deadly %.0e times; one beat %.1e s" % (
        o["neutron"][0], o["neutron"][0] / 350, o["neutron"][1]), o["neutron"][0] > 1e10 * 350)
    a = [HP / x * 6.7e27 for x in (3.2e-19, 1e-14)]
    add("R7", "computed", "h/t for each atom: %.1e J at 320 zs, %.1e at 1e-14 s" % tuple(a), a[0] > 3e4 * a[1])
    add("N8b", "computed", "a body's glow carries off %.1e bits a second, the air up to %.0e" % (o["skin"], o["air"]),
        o["skin"] * 5 * 2 < 4.6e27)
    return r


def selftest(quiet=False):
    r = checks(compute())
    if not quiet:
        for k, l, t, ok in r:
            print("  [%s] %s (%s) %s" % ("ok" if ok else "FAIL", k, l, t))
        print("selftest: %d/%d" % (sum(x[3] for x in r), len(r)))
    return all(x[3] for x in r)


def mutants():
    what = {"leaks": "the kept part listens to the dropped one", "cold": "a cold crystal's spins in a warm body",
            "snapshot": "a record made over time taken for one instant"}
    n = 0
    for k, v in what.items():
        MUT[k] = True
        bad = [x[0] for x in checks(compute()) if not x[3]]
        MUT.clear()
        n += bool(bad)
        print("mutant %s (%s) %s" % (k, v, "caught by " + ", ".join(bad) if bad else "MISSED"))
    print("%d/%d caught" % (n, len(what)))
    return n == len(what)


def show():
    o = compute()
    print("vibrations: cm-1, odds awake, bits at one instant:",
          {k: tuple("%.2g" % x for x in v) for k, v in o["vib"].items()})
    print("715's held bits (one-bit parts; many-bit parts):", ["%g s: %.2e, %.2e" % x for x in o["held"]])
    for (t, f, e, w, q), v in o["spins"].items():
        print("spins %4g s %s field, %s end, wander %s, %s: %.2e  |" % (t, ("low", "high")[f], ("lo", "hi")[e],
              ("out", "in ")[w], ("1-bit", "2-bit")[q], sum(v.values())), " ".join("%.0e" % x for x in v.values()))
    for c, d in o["meet"].items():
        print(c, {k: tuple("%.2g s, %.2e" % x for x in v) for k, v in d.items()})
    print("wander cost, bits a molecule at 0.05, 0.5, 5 s:", {p[0]: ["%.0f" % wander_cost(t, p[3], p[4]) for t in TIMES]
                                                            for p in POOLS})
    for t in TIMES:
        print("modes at %g s:" % t, {n: "%.1e to %.1e" % (modes(a, t, fields=k), modes(b, t, fields=m))
                                       for n, a, b, k, m in FIELDS})
    print("phosphorus in bone: %.2e spins, up to %.1e bits" % (P31_BONE, 2 * P31_BONE))
    print("held:", o["read"])
    cu = 1000 / 63.546 * NA
    print("copper, 1 kg: %.1e atoms, which isotope %.1e bits; spin after 0.05 s at T1 = 4.3 ms: %.0e bits each" % (
        cu, cu * h([.6915, .3085]), spin(.05, .0043, .0043)))
    print("cup, 0.25 kg: warmth %.0e to %.0e bits at 0.05 and 5 s; where the heavy oxygen is %.0e to %.0e; spins, "
          "wander left out %.1e, in %.0e" % (modes(1.4e-7, .05, 2.5e-4), modes(1.4e-7, 5, 2.5e-4),
          modes(2.3e-9, .05, 2.5e-4), modes(2.3e-9, 5, 2.5e-4), .25 * H2O * spin(.05, 3, 2),
          modes(2.3e-9, .05, 2.5e-4, 3)))
    print("a frozen body: glass 2.5e28 / living 4.4 to 7.6e25 = %.0f to %.0f times; ice: %.1e bits in the hydrogens; "
          "spins up to %.1e more" % (2.5e28 / 7.6e25, 2.5e28 / 4.4e25, 0.591 * 1.4e27, 2 * 4.2e27))
    print("cold crystal, coherence 6 h: %.4f bits a spin after 5 s, up or down alone %.4f" % (
        spin(5, 4e6, 21600), spin(5, 4e6, 21600, False)))
    carbon = lambda kg: kg / .012011 * NA * h([.0107, .9893])
    print("isotopes on held places (protein's carbon 5.6 kg): %.1e bits; all carbon %.1e" % (carbon(5.6), carbon(16.0)))


if __name__ == "__main__":
    if "--selftest" in sys.argv:
        ok = selftest()
        sys.exit(0 if mutants() and ok else 1)
    if "--mutants" in sys.argv:
        sys.exit(0 if mutants() else 1)
    show()
