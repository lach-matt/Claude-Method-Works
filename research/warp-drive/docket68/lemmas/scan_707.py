#!/usr/bin/env python3
"""scan_707.py -- item 707: can a field scan a body at one instant, or as a superposition?

M, 707: "this seems to be a question about the capabilities of the theoretical scanning functions of the warp device. ...
can the body be scanned by a field instantaneously or as a super position?"

A skeptic broke the first version in five places (SCAN-707.md says where); this is what stood, and what replaced the
rest.

  S0 (read) M's words 707, 87, 131, 147, 438 and 136 (4), and the rule that failed at 706 (reader.py B2).
  S1 (computed, exact) At one instant: yes, for one list, how many atoms of each kind sit in each cell of space. Take
     the list on one surface that no signal runs along. Then no part has heard of another's read, whatever the size of
     the body. A field already in place does it, switched on everywhere at a time agreed beforehand. A front of light
     is the edge of what is allowed: c^2 dt^2 - dr^2 = (d.k)^2 - d^2 <= 0. Any slower front fails.
  S2 (computed; estimate) It takes no longer for many atoms than for one: couplings at different atoms commute. But no
     record takes no time, and atoms move. In 2.5e-17 s a hydrogen goes 0.0004 A. One that crosses a cell's wall in
     that time can be met twice or not at all, some 1e25 of them. So the lemma is exact for a sharp surface and a
     limit for a real record. With 1.3e13 J at hand, 2e-5 of the trip, a record takes 3.3e-19 s, light's own time
     between neighbours, and a hundredth as many cross.
  S3 (computed, exact) As a superposition: yes, in two ways. Copied: the same to position n as a settled README, by
     every test position n can make alone. It needs no bigger hole. Moved over, leaving the body blank but for its
     heat: that differs, by what the heat fails to know. In the record's passage it needs 2N bits of hole and 1.6
     times the energy.
  S4 (computed on figures READ; estimate) What there is to scan. A water molecule as a whole is in two places half an
     Angstrom apart to 1 part in 1e6 only. Its hydrogens do smear, by some 0.17 A (READ). 706's bonds caught changing
     lie within 0.0004 A of the line, far inside that smear. So the read does settle them, by chance, and every other
     bond whose line crosses a smear: far more than 706 counted.
  S5 (computed; estimate) The length. Arrangements have READMEs of different length, by 2e14 bits either way. One bit
     is 1e8 eV of mouth or more. So a README still in superposition would have its length settled when it is gathered
     and handed on, some 50 bits' worth, and nothing else. A settled one has nothing left to settle.
  S6 (computed) The order: read, gather, open. N is a sum over the whole body, so it takes at least the light time
     from head and foot to the middle, 3e-9 s. So the opening can't be the read. Nor can it reach back to a finished
     one.
  S7 (computed; estimate) The push and the pull. A mouth 1 m away pulls the body with less than a millionth of a
     newton. A horizon does read what is near it, by the reach of its charges (READ, Danielson and others). This one
     learns the place of a bare charge in its life only from within some 3 A. So the mouth is no scanner.
  S8 (computed on tables READ; estimate) What could scan. Light. 2e28 quanta of 1e5 eV on each square metre meet each
     hydrogen once on average, and miss 37 in 100. To miss none takes 64 times that: 4e15 J left in the body, 0.6 % of
     the trip. Gravity's waves could come from outside our plane and touch all of the body at once, but would need at
     least 1e67 times as many.

READ (SCAN-707.md gives the sources): Tomonaga, Dirac, Heinzl, Sorkin, Lake for S1 and S2; Schran and Marx for S4;
Danielson and others for S7; NIST and Hubbell for S8.
ASSUMED: 1.7 m, 310 K; the model networks of water_code.py for the spread in length; free molecules in S4; cells of
0.5 A in S2; in S7 the published law with the hole's own radius put for GM/c^2 and its number set to 1; in S8 the
absorption table's 0.0255 cm^2/g (standard, not read here), and gravity's own strength in five dimensions at the
largest l.
python3 scan_707.py [--selftest | --mutants]
"""
import math
import os
import random
import re
import statistics
import sys

import numpy as np

sys.dont_write_bytecode = True
HERE = os.path.dirname(os.path.abspath(__file__))
D68 = os.path.dirname(HERE)
sys.path.insert(0, HERE)
import body_bits as bb  # noqa: E402
import body_now as bn  # noqa: E402
import water_code as wc  # noqa: E402

HBAR, C, KB, EV, U = 1.054571817e-34, 299792458.0, 1.380649e-23, 1.602176634e-19, 1.66053907e-27
G, MP = 6.6743e-11, 1.67262192e-27
N, WATERS, HYDROGENS, HEIGHT, TEMP, TAU_H = 2.5e28, 1.40e27, 4.2e27, 1.7, 310.0, 2.5e-17
MUT = {}
WORDS = ((707, "can the body be scanned by a field instantaneously or as a super position?"),
         (87, "\"A faithful copy\""), (131, "in its most simplistically exact binary code form"),
         (147, "is the copy's motion part of the README? - No"),
         (438, "potential to be other states is carried as part of the README"), (136, "irrelevant to the warp process"))


def words():
    t = open(os.path.join(D68, "M-RULINGS-2026-10-03.md"), encoding="utf-8").read()
    item = lambda n: " ".join(re.search(r"^%d\. .*?(?=^\d{2,3}\. |\Z)" % n, t, re.M | re.S).group(0).split())
    return all(w in item(n) for n, w in WORDS)


def front(speed=1.0, n=40000):
    """S1: the largest c^2 dt^2 - dr^2 between two meetings of a flat front with the atoms of a body, in units of dr^2"""
    if MUT.get("slow"):
        speed = 0.9
    rng = np.random.default_rng(707)
    a, b = rng.random((2, n, 3)) * np.array([0.25, 0.4, HEIGHT])
    k = rng.normal(size=(n, 3)); k /= np.linalg.norm(k, axis=1)[:, None]
    d = a - b
    dt = (d * k).sum(1) / speed
    return float(((dt ** 2 - (d ** 2).sum(1)) / (d ** 2).sum(1)).max())


def together(n):
    """S2: n labels, each with its own pointer, all coupled at once.  The overlap of the pointers' two readings at the
    time one label needs, and the largest commutator between two couplings"""
    z, y, one = np.diag([1.0, -1.0]), np.array([[0, -1j], [1j, 0]]), np.eye(2)

    def on(op1, op2, i):
        m = np.eye(1)
        for j in range(n):
            m = np.kron(m, np.kron(op1, op2) if j == i else np.kron(one, one))
        return m
    h = [on(z, y, i) for i in range(n)]
    c = max([float(np.abs(a @ b - b @ a).max()) for a in h for b in h])
    w, v = np.linalg.eigh(sum(h))
    u = v @ np.diag(np.exp(-1j * w * math.pi / 4)) @ v.conj().T
    worst = 0.0
    plus = np.array([1, 0])
    outs = []
    for lab in (0, 2 ** n - 1):
        psi = np.eye(1)[0]
        for j in range(n):
            psi = np.kron(psi, np.kron(np.eye(2)[(lab >> j) & 1], plus))
        outs.append((u @ psi).reshape([2] * (2 * n)))
    for j in range(n):                                                # each pointer's own state for the two labels
        r = []
        for o in outs:
            m = np.moveaxis(o, 2 * j + 1, 0).reshape(2, -1)
            r.append(m @ m.conj().T)
        worst = max(worst, float(np.trace(r[0] @ r[1]).real))
    return worst, c


def moving(eps):
    """S2: one atom, two cells, a pointer in each; the atom moves by eps while they record.  The share of times that both
    pointers fire, or neither"""
    x, y, one = np.array([[0, 1.0], [1, 0]]), np.array([[0, -1j], [1j, 0]]), np.eye(2)
    k3 = lambda a, b, c: np.kron(a, np.kron(b, c))
    h = math.pi / 2 * (k3(np.diag([1.0, 0]), y, one) + k3(np.diag([0, 1.0]), one, y)) + eps * k3(x, one, one)
    w, v = np.linalg.eigh(h)
    psi = np.zeros(8, complex); psi[0] = 1
    p = (np.abs((v @ (np.exp(-1j * w) * (v.conj().T @ psi))).reshape(2, 2, 2)) ** 2).sum(0)
    return float(p[1, 1] + p[0, 0])


def room(n):
    """S3: bits of hole for a README of n bits, when all of the hole is shared with position n beforehand (whole_write).
    The least room for whatever holds the rest is the entropy of what is outside it"""
    d = 2 ** n
    ent = lambda m: float(-sum(w * math.log2(w) for w in np.linalg.eigvalsh(m @ m.conj().T) if w > 1e-12))
    psi = np.zeros((d, d, d, d))                                      # README's own share, original, hole, position n
    for r in range(d):
        for a in range(d):
            psi[r, r, a ^ r, a] = 1 / d
    copied = ent(np.transpose(psi, (2, 0, 1, 3)).reshape(d, -1))
    moved = ent(np.einsum("ij,kl->ikjl", np.eye(d), np.eye(d)).reshape(d * d, -1) / d)
    return copied, moved


def ways(know, seed=707, a=4, d=8):
    """S3: a body in a superposition of a arrangements; the rest of it holds d states that know which, wholly (1) or not
    at all (0).  README as position n gets it: settled at the read, copied in superposition, moved over"""
    rng = np.random.default_rng(seed)
    c = rng.normal(size=a) + 1j * rng.normal(size=a); c /= np.linalg.norm(c)
    q = np.linalg.qr(rng.normal(size=(d, d)) + 1j * rng.normal(size=(d, d)))[0]
    rest = [math.sqrt(know) * q[i + 1] + math.sqrt(1 - know) * q[0] for i in range(a)]
    settled = np.diag(np.abs(c) ** 2).astype(complex)
    psi = np.zeros((a, d, a), complex)                                # body's label, the rest, the README
    for i in range(a):
        psi[i, :, i] = c[i] * rest[i]
    m = psi.reshape(-1, a)
    copied = m.T @ m.conj()
    phi = np.array([c[i] * rest[i] for i in range(a)])                # the README, the rest; the label left blank
    moved = phi @ phi.conj().T
    gap = lambda x, y: 0.5 * float(np.abs(np.linalg.eigvalsh(x - y)).sum())
    return gap(settled, copied), gap(settled, moved)


def heat(mass, shift):
    """S4: how much one thermal state of a free particle joins two places a shift apart: exp(-pi (shift/lambda)^2)"""
    lam = 2 * math.pi * HBAR / math.sqrt(2 * math.pi * mass * U * KB * TEMP)
    return lam, math.exp(-math.pi * (shift / lam) ** 2)


def lengths(size=3, tries=24):
    """S5: how much the README's length differs between arrangements of as many molecules: bits per root molecule"""
    v = []
    for s in range(tries):
        rng = random.Random(1000 + s)
        n, e, _ = wc.crowded(rng, 0.155, 0.062, size)
        rng.shuffle(e)
        v.append(len(wc.write([0] * n, e)[0]))
    return statistics.stdev(v) / math.sqrt(n)


def bn_trip():
    return bn.hole(N, bn.tr.TOP)["kg"] * C ** 2


def compute():
    o = {"words": words(), "front": front(), "slow": front(0.9), "fast": front(1.1)}
    o["one"] = [together(k) for k in (1, 2, 3)]
    still = MUT.get("still")                                          # the mutant: atoms that never move
    o["move"] = [moving(0.0 if still else e) for e in (0.0, 0.1, math.pi / 4)]
    v = math.sqrt(8 * KB * TEMP / (math.pi * 1.008 * U))
    short = 1e-10 / C
    o["cross"] = [0.25 * v * 6 / 0.5e-10 * t * HYDROGENS for t in (TAU_H, short)]
    o["sharp"] = (short, math.pi * HBAR * N / (2 * short), math.pi * HBAR * N / (2 * short) / bn_trip())
    o["step"] = math.sqrt(KB * TEMP / (1.008 * U)) * TAU_H
    o["room"] = room(2)
    o["ways"] = {k: ways(k) for k in (0.0, 0.5, 1.0)}
    o["heat"] = {"a water": heat(18.015, 0.5e-10), "a free hydrogen": heat(1.008, 0.5e-10)}
    s = lengths()
    if MUT.get("padded"):                                             # the mutant: every README filled to one length
        s = 0.0
    o["per"], o["spread"] = s, s * math.sqrt(WATERS)
    h = bn.hole(N, bn.tr.TOP), bn.hole(N, bn.tr.LOW)
    o["bit"] = [(2 / 3) * x["kg"] * C ** 2 / N for x in h]            # E goes as N^(2/3): one bit's worth of mouth
    o["clocks"] = [math.pi * HBAR / b * C / x["rh"] for b, x in zip(o["bit"], h)]    # two sizes a bit apart (READ law)
    o["learns"] = math.log2(o["spread"] * math.sqrt(2 * math.pi * math.e)) if s else 0.0
    o["gather"] = (HEIGHT / 2 / C, HEIGHT / 2 / h[0]["rh"])
    o["pull"] = [G * x["kg"] * 70.0 for x in h]                       # N at 1 m
    q, e0 = 1.602176634e-19, 8.8541878128e-12
    near = lambda rh, life: (life * rh ** 3 * (q * 1e-10) ** 2 / (e0 * HBAR)) ** (1 / 6)
    o["horizon"] = [near(x["rh"], t) for x, t in zip(h, (210.0, 840.0))]
    quanta, energy = 1 / (0.493e-28), 1e5 * EV                         # one meeting for each hydrogen, 0.493 barn (READ)
    if MUT.get("dim"):                                                # the mutant: a flash that meets one in a million
        quanta *= 1e-6
    dose = quanta * 1e-4 * energy * 0.0255 * 1e3                       # J/kg
    all_met = math.log(HYDROGENS)                                     # times the light, so that none is missed
    o["flash"] = (quanta, dose * 70.0, math.exp(-1), all_met, all_met * dose * 70.0, all_met * dose * 70.0 / bn_trip())
    lam = 1.24e-11
    size = 2 * G * MP / C ** 2 * bn.tr.TOP / lam                       # m, an atom's reach by five-dimensional gravity
    o["gravity"] = 0.493e-28 / size ** 2
    return o


def checks(o):
    r = [("S0", "read", "M's words", o["words"])]
    r.append(("S1", "computed, exact", "read on one front: c^2 dt^2 - dr^2 never above %.0e of dr^2 in 40,000 pairs; at "
              "0.9 c it reaches %.2f; at 1.1 c, %.2f" % (o["front"], o["slow"], o["fast"]),
              o["front"] < 1e-9 and o["slow"] > 0.1 and o["fast"] < -0.1))
    r.append(("S2", "computed", "1, 2 and 3 atoms at once, in the time for one: pointers overlap by %s; an atom that "
              "moves during its record is met twice or not at all %.0e, %.0e, %.0e of the time as it moves more" % (
                  ", ".join("%.0e" % x[0] for x in o["one"]), *o["move"]),
              all(x[0] < 1e-12 and x[1] < 1e-12 for x in o["one"]) and o["move"][0] < 1e-12 and o["move"][2] > 0.05))
    r.append(("S2", "estimate", "a hydrogen goes %.4f A in one record; %.0e cross a wall in 2.5e-17 s, %.0e in %.1e s, "
              "which asks %.1e J to be there, %.0e of the trip" % (o["step"] * 1e10, *o["cross"], *o["sharp"]),
              1e24 < o["cross"][0] < 3e25 and o["cross"][1] < 0.02 * o["cross"][0] and o["sharp"][2] < 1e-4))
    w = o["ways"]
    r.append(("S3", "computed, exact", "copied or settled: apart by %.0e; moved over: %.2f if the heat knows nothing, "
              "%.2f if half, %.0e if all; a README of 2 bits needs %.0f of hole copied, %.0f moved over" % (
                  max(x[0] for x in w.values()), w[0.0][1], w[0.5][1], w[1.0][1], *o["room"]),
              max(x[0] for x in w.values()) < 1e-12 and w[0.0][1] > 0.3 and w[1.0][1] < 1e-12
              and abs(o["room"][0] - 2) < 1e-9 and abs(o["room"][1] - 4) < 1e-9))
    r.append(("S4", "estimate", "joined over half an Angstrom: %s; 706's caught bonds lie %.0f times nearer the line "
              "than a hydrogen's smear is wide" % ("; ".join("%s %.0e" % (k, v[1]) for k, v in o["heat"].items()),
                                            0.17e-10 / o["step"]),
              o["heat"]["a water"][1] < 1e-5 and o["heat"]["a free hydrogen"][1] > 0.3 and 0.17e-10 / o["step"] > 100))
    r.append(("S5", "estimate", "READMEs differ by %.1f bits a root molecule, %.0e for a body; one bit is %.0e to %.0e "
              "eV of mouth, and can't show in under %.0f clocks; the length is %.0f bits' worth" % (
                  o["per"], o["spread"], *[b / EV for b in o["bit"]], o["clocks"][0], o["learns"]),
              1e14 < o["spread"] < 1e15 and 28 < min(o["clocks"]) < 29 and 40 < o["learns"] < 60))
    r.append(("S6", "computed", "gathering N takes %.1e s at the least, %.0e of the mouth's clocks" % o["gather"],
              2e-9 < o["gather"][0] < 4e-9))
    r.append(("S7", "estimate", "at 1 m the mouth pulls the body with %.0e to %.0e N; it learns the place of a bare "
              "charge, to 1 A, from within %.1f to %.1f A" % (*o["pull"], *[x * 1e10 for x in o["horizon"]]),
              max(o["pull"]) < 1e-6 and max(o["horizon"]) < 5e-10))
    f = o["flash"]
    r.append(("S8", "estimate", "%.0e quanta of 1e5 eV a square metre: %.0e J left in the body, %.0f hydrogens in 100 "
              "missed; to miss none, %.0f times that, %.0e J, %.0e of the trip; gravity would need %.0e times "
              "as many" % (
                  f[0], f[1], 100 * f[2], *f[3:], o["gravity"]),
              1e13 < f[1] < 2e14 and f[5] < 0.02 and o["gravity"] > 1e60))
    return r


def selftest(quiet=False):
    r = checks(compute())
    if not quiet:
        for k, l, t, ok in r:
            print("  [%s] %s (%s) %s" % ("ok" if ok else "FAIL", k, l, t))
        print("selftest: %d/%d" % (sum(x[3] for x in r), len(r)))
    return all(x[3] for x in r)


def mutants():
    all_ = (("slow", "a front slower than light"), ("still", "atoms that never move while they are read"),
            ("dim", "a flash that misses all but one in a million"),
            ("padded", "every README of one length: the mouth learns nothing"))
    got = 0
    for m, what in all_:
        MUT.clear(); MUT[m] = True
        bad = not selftest(True)
        got += bad
        print("mutant %-6s %s (%s)" % (m, "caught" if bad else "MISSED", what))
    MUT.clear()
    print("%d/%d caught" % (got, len(all_)))
    return got == len(all_)


if __name__ == "__main__":
    sys.exit(0 if (mutants() if "--mutants" in sys.argv else selftest()) else 1)
