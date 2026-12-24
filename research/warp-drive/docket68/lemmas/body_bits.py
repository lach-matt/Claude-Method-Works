#!/usr/bin/env python3
"""body_bits.py -- item 702, brief 1: how many bits is a 70 kg body, by M's rulings 131, 146, 147, 285 and 438?

Three counts, each the length of a code that is written and decoded here on small pieces, then scaled by what a body
is made of.  Then the new count goes through the record's own functions for the trip.

READ FROM THE RECORD (imported by path, never copied): the gamma code and the test molecules (lemmas/encode_labels.py,
row ENCODE); the body's elements (stock.HUMAN, the reference man); the hole, the write, the charges and the push
(lemmas/trip_timeline.py, alike_sides.py, charges_in.py).  M's words are checked verbatim in the rulings file.

ASSUMED (standard figures, not read at source here): the reference man's make-up, 42 kg water, 10.6 kg protein, 13.5 kg
fat, 3.7 kg minerals, 0.5 kg sugar stores, 0.1 kg nucleic acids; a mean protein unit C4.94 H7.76 N1.36 O1.48 S0.04;
fat as triolein C57H104O6; bone mineral as Ca10(PO4)6(OH)2 with about one foreign group in 0.65 of its cells; 3.5
hydrogen bonds for each water molecule.  The labels given to fat, protein and the rest under (b) are assumed too.

READ AT SOURCE (literature): the leftover disorder of ice, 189.13 J/(kg K) (Pauling, Nagle), measured 189.3 +- 10.6;
liquid water's entropy 69.95 J/(mol K) at 298.15 K (both in the 2006 equation of state of ice); the count of distinct
arrangements of model water at 300 K, 2.27 k for each molecule (read off a figure of the 2000 paper on supercooled
water through a parser, so good to a tenth or two); a protein gives up 1.4 kcal/mol for each unit on folding at 300 K.

  B1 (computed) What a body is made of adds up: 70 kg, 6.7e27 atoms, and the elements of the record's own table.
  B2 (computed) Code K1, each molecule once and how many: ENCODE's labels as a list (element, then bonds to earlier
     atoms).  ENCODE's own form writes a square table, which for a body is 2e55 bits; the list form is needed.
  B3 (computed on model networks) Code K2, which lies against which: a walk through the network of hydrogen bonds.
     It names no molecule, only kinds and bonds.  Tested on ice (512 molecules, the ice rules), on a network with its
     bonds switched about, and with one bond in eight broken.  NOT simulated water: the cost is the model's.
     [Item 706: K2 refuses a molecule with more than two bonds given or taken; water_code.py takes any, for 1 bit more.]
     "Squeezed" is what an ordinary entropy coder would spend on the same choices; that coder is not written here.
  B4 (estimate) Count (a): the list of kinds and counts, and the units that are each their own kind (bone mineral's
     foreign atoms, sugar stores' branches, collagen's cross links, marks on DNA).
  B5 (estimate) Count (b): (a), and the water network by K2, and the shapes and contacts of the rest.
  B6 (computed on READ figures) Count (c), the floor: the bits no code for (b) can go under.
  B7 (computed, the record's functions) The trip, old and new: hole, energy, write, charges, push.

python3 body_bits.py [--selftest | --mutants]
"""
import math
import os
import random
import re
import sys
from collections import deque

sys.dont_write_bytecode = True
D68 = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(D68, "lemmas"))
sys.path.insert(0, os.path.dirname(D68))
import encode_labels as enc  # noqa: E402
import stock  # noqa: E402
import trip_timeline as tt  # noqa: E402
import alike_sides as al  # noqa: E402
import charges_in as ci  # noqa: E402

MUT = set()
NA, KB = 6.02214076e23, 1.380649e-23
OLD = 1.088e29
WORDS = ((131, "in its most simplistically exact binary code form"), (146, "1 - no tolerance at all"),
         (147, "is the copy's motion part of the README? - No"),
         (136, "irrelevant to the warp process. All that matters is complete reconstruction at position 2"),
         (285, "It is an exact copy of the object of position 1, but it now obeys laws of position 2"),
         (438, "The README only contains the last state of the object at position 1"), (438, "3 - confirm"),
         (33, "Keep all four"), (108, "Whatever is needed"))
MASS = {"H": 1.008, "C": 12.011, "N": 14.007, "O": 15.999, "P": 30.974, "S": 32.06, "Ca": 40.078}
# name: (kg, formula of one unit, atoms that turn about a single bond or other labels of shape, assumed)
PARTS = {"water": (42.0, {"H": 2, "O": 1}), "protein": (10.6, {"C": 4.9384, "H": 7.7583, "N": 1.3577, "O": 1.4773,
         "S": 0.0417}), "fat": (13.5, {"C": 57, "H": 104, "O": 6}), "bone mineral": (2.5, {"Ca": 10, "P": 6, "O": 26,
         "H": 2}), "sugar stores": (0.5, {"C": 6, "H": 10, "O": 5}), "nucleic acids": (0.1, {"C": 9.75, "H": 12.25,
         "N": 3.75, "O": 6.5, "P": 1}), "salts and small molecules": (0.8, None)}
SMALL = (1.5e25, 5.0)      # salts and small molecules: how many (11 mol of ions, 14 mol of the rest), atoms in each


def words():
    return all(w in enc._item(n) for n, w in WORDS)


# ------------------------------------------------------------------ B1 what a body is made of
def body():
    parts = dict(PARTS)
    if "all_water" in MUT:
        parts = {"water": (70.0, PARTS["water"][1])}
    out, elem = {}, {}
    for name, (kg, f) in parts.items():
        if f is None:
            out[name] = {"kg": kg, "units": SMALL[0], "atoms": SMALL[0] * SMALL[1]}
            continue
        m = sum(MASS[e] * k for e, k in f.items())
        units = kg * 1000 / m * NA
        out[name] = {"kg": kg, "units": units, "atoms": units * sum(f.values())}
        for e, k in f.items():
            elem[e] = elem.get(e, 0.0) + kg * MASS[e] * k / m
    return out, elem


def record_atoms():
    return sum(70000 * w / stock.ATOMIC_MASS[e] * NA for e, w in stock.HUMAN.items())


# ------------------------------------------------------------------ B2 code K1: each molecule once, and how many
def glen(n):
    """the length of the record's gamma code of n, for counts too large to write out"""
    return 2 * (int(n) + 1).bit_length() - 1


def mol_code(Z, bonds):
    adj = [[] for _ in Z]
    for a, b in bonds:
        adj[max(a, b)].append(min(a, b))
    bits = enc.gamma(len(Z))
    for v, z in enumerate(Z):
        bits += enc.gamma(z) + enc.gamma(len(adj[v])) + "".join(enc.gamma(v - u - 1) for u in sorted(adj[v]))
    return bits


def mol_read(bits, i=0):
    n, i = enc.ungamma(bits, i)
    Z, bonds = [], []
    for v in range(n):
        z, i = enc.ungamma(bits, i)
        k, i = enc.ungamma(bits, i)
        Z.append(z)
        for _ in range(k):
            d, i = enc.ungamma(bits, i)
            bonds.append((v - d - 1, v))
    return Z, sorted(bonds), i


def bag_code(bag):
    """a body as kinds and counts: [(Z, bonds, how many)]"""
    return enc.gamma(len(bag)) + "".join(mol_code(Z, b) + enc.gamma(c) for Z, b, c in bag)


def bag_read(bits):
    s, i = enc.ungamma(bits, 0)
    bag = []
    for _ in range(s):
        Z, b, i = mol_read(bits, i)
        c, i = enc.ungamma(bits, i)
        bag.append((Z, b, c))
    return bag, i == len(bits)


def per_atom():
    tot = sum(len(mol_code(Z, b)) for Z, b in enc.MOLECULES.values())
    return tot / sum(len(Z) for Z, _ in enc.MOLECULES.values())


# ------------------------------------------------------------------ B3 code K2: which lies against which
def _path(known, a, b):
    prev, q = {a: None}, deque([a])
    while q:
        v = q.popleft()
        if v == b:
            break
        for u in known[v]:
            if u not in prev:
                prev[u] = v
                q.append(u)
    p = [b]
    while p[-1] != a:
        p.append(prev[p[-1]])
    return p[::-1]


def _width(k):
    return (k - 1).bit_length()


def _forced(out, inn, i, x):
    """a water gives at most two bonds and takes at most two: the direction when that leaves no choice"""
    if inn[i] == 2 or out[x] == 2:
        return 1
    if out[i] == 2 or inn[x] == 2:
        return 0
    return None


def net_code(labels, edges, deg=4):
    """labels: a kind for each node (0 the commonest); edges: (giver, taker).  Returns the bits, the order the nodes
    were met in, and how the bits were spent"""
    n = len(labels)
    nb = [[] for _ in range(n)]
    for a, b in edges:
        nb[a].append((b, 1))
        nb[b].append((a, 0))
    spent = {"kind": 0, "more": 0, "new or old": 0, "way round": 0, "direction": 0}
    bits, num, order = [enc.gamma(n)], {}, []
    known = [[] for _ in range(n)]
    out, inn, done, tally = [0] * n, [0] * n, set(), {}

    def put(key, s):
        bits.append(s)
        spent[key] += len(s)
        if key != "way round":
            tally[(key, s)] = tally.get((key, s), 0) + 1

    def meet(v):
        num[v] = len(order)
        order.append(v)
        put("kind", "0" if labels[v] == 0 else "1" + enc.gamma(labels[v]))
    for root in range(n):
        if root in num:
            continue
        meet(root)
        head = num[root]
        while head < len(order):
            i = order[head]
            head += 1
            todo = sorted((x not in num, num.get(x, 0), x, gives) for x, gives in nb[i] if (min(i, x), max(i, x))
                          not in done)
            for new, _, x, gives in todo:
                if len(known[i]) < deg:
                    put("more", "1")
                if new:
                    put("new or old", "0")
                    meet(x)
                else:
                    p = _path(known, i, x)
                    s = "1" + enc.gamma(len(p) - 2)
                    for back, a, b in zip([None] + p, p, p[1:]):
                        ports = [u for u in known[a] if u != back]            # a way round never turns straight back
                        w = _width(len(ports))
                        s += format(ports.index(b), "b").zfill(w) if w else ""
                        key = ("port", len(ports), ports.index(b))
                        tally[key] = tally.get(key, 0) + 1
                    tally[("steps", len(p))] = tally.get(("steps", len(p)), 0) + 1
                    put("new or old", s[0])
                    put("way round", s[1:])
                f = _forced(out, inn, i, x)
                assert f is None or f == gives, "more than two given or taken"
                if f is None and "no_dir" not in MUT:
                    put("direction", str(gives))
                a, b = (i, x) if gives else (x, i)
                out[a] += 1
                inn[b] += 1
                known[i].append(x)
                known[x].append(i)
                done.add((min(i, x), max(i, x)))
            if len(known[i]) < deg:
                put("more", "0")
    spent["squeezed"] = _squeezed(tally)
    return "".join(bits), order, spent


def _squeezed(tally):
    """what an ordinary entropy coder would spend on the same choices, each kind of choice with its own fixed table
    (computed from how often each choice was made; that coder is not written here)"""
    groups = {}
    for key, k in tally.items():
        groups.setdefault(key[:2] if key[0] == "port" else key[0], []).append(k)
    return sum(-k * math.log2(k / sum(g)) for g in groups.values() for k in g)


def net_read(bits, deg=4):
    n, i = enc.ungamma(bits, 0)
    labels, edges, known = [], [], []
    out, inn = [], []

    def meet(i):
        if bits[i] == "0":
            lab, i = 0, i + 1
        else:
            lab, i = enc.ungamma(bits, i + 1)
        labels.append(lab)
        known.append([])
        out.append(0)
        inn.append(0)
        return i
    head = 0
    while len(labels) < n:
        i = meet(i)
        while head < len(labels):
            v = head
            head += 1
            while len(known[v]) < deg:
                more, i = bits[i], i + 1
                if more == "0":
                    break
                if bits[i] == "0":
                    i = meet(i + 1)
                    x = len(labels) - 1
                else:
                    steps, i = enc.ungamma(bits, i + 1)
                    x, back = v, None
                    for _ in range(steps + 1):
                        ports = [u for u in known[x] if u != back]
                        w = _width(len(ports))
                        back, x, i = x, ports[int(bits[i:i + w], 2) if w else 0], i + w
                f = _forced(out, inn, v, x)
                if f is None:
                    f, i = int(bits[i]), i + 1
                a, b = (v, x) if f else (x, v)
                edges.append((a, b))
                out[a] += 1
                inn[b] += 1
                known[v].append(x)
                known[x].append(v)
    return labels, edges, i == len(bits)


def diamond(L):
    """the network of ice: L cells a side, 8 molecules in each, 4 neighbours for every one"""
    a_sites = [(4 * x + dx, 4 * y + dy, 4 * z + dz) for x in range(L) for y in range(L) for z in range(L)
               for dx, dy, dz in ((0, 0, 0), (0, 2, 2), (2, 0, 2), (2, 2, 0))]
    idx, pairs = {}, set()
    for s in a_sites:
        idx.setdefault(s, len(idx))
        for d in ((1, 1, 1), (1, -1, -1), (-1, 1, -1), (-1, -1, 1)):
            t = tuple((s[k] + d[k]) % (4 * L) for k in range(3))
            idx.setdefault(t, len(idx))
            pairs.add((idx[s], idx[t]))
    return len(idx), pairs


def switch(n, pairs, share, rng):
    """bonds switched about: a-b, c-d become a-c, b-d for a bonded b-c (the standard move for a random network)"""
    nb = [set() for _ in range(n)]
    for a, b in pairs:
        nb[a].add(b)
        nb[b].add(a)
    made = 0
    while made < share * n:
        b = rng.randrange(n)
        c = rng.choice(sorted(nb[b]))
        a = rng.choice(sorted(nb[b] - {c}))
        d = rng.choice(sorted(nb[c] - {b}))
        if a == d or c in nb[a] or d in nb[b]:
            continue
        nb[a].discard(b); nb[b].discard(a); nb[c].discard(d); nb[d].discard(c)
        nb[a].add(c); nb[c].add(a); nb[b].add(d); nb[d].add(b)
        made += 1
    return {(a, b) for a in range(n) for b in nb[a] if a < b}


def orient(n, pairs, rng):
    """two given, two taken at every molecule (the ice rules): walk closed trails and point each bond along its trail"""
    nb = [[] for _ in range(n)]
    for a, b in pairs:
        nb[a].append(b)
        nb[b].append(a)
    for v in range(n):
        rng.shuffle(nb[v])
    used, edges = set(), []
    for s in range(n):
        v = s
        while True:
            nxt = next((u for u in nb[v] if (min(u, v), max(u, v)) not in used), None)
            if nxt is None:
                break
            used.add((min(nxt, v), max(nxt, v)))
            edges.append((v, nxt))
            v = nxt
    return edges


def same_net(labels, edges, order, got):
    num = {v: k for k, v in enumerate(order)}
    return (got[0] == [labels[v] for v in order] and sorted(got[1]) == sorted((num[a], num[b]) for a, b in edges)
            and got[2])


def networks(L=4, seed=702):
    rng = random.Random(seed)
    n, pairs = diamond(L)
    out = {}
    for name, share, broken in (("ice", 0.0, 0.0), ("switched a little", 0.15, 0.0), ("switched, one bond in eight "
                                "broken", 0.15, 0.125), ("switched a lot, one in eight broken", 0.5, 0.125)):
        p = switch(n, pairs, share, rng) if share else set(pairs)
        edges = [e for e in orient(n, p, rng) if rng.random() >= broken]
        bits, order, spent = net_code([0] * n, edges)
        ok = same_net([0] * n, edges, order, net_read(bits))
        out[name] = {"n": n, "bonds": len(edges) / n, "bits": len(bits) / n, "ok": ok, "squeezed": spent.pop(
            "squeezed") / n, "spent": {k: v / n for k, v in spent.items()}, "edges": edges, "code": bits}
    return out


# ------------------------------------------------------------------ B4 to B6 the three counts
def counts(nets=None):
    nets = nets or networks()
    made, _ = body()
    w = made["water"]["units"]
    res = made["protein"]["units"]
    b_atom = per_atom()
    listed = {"kinds of protein, 3e5 of 7,000 atoms": 3e5 * 7000 * b_atom,
              "the genome, both copies, atom by atom": 6.4e9 * 2 * 33 * b_atom,
              "10^5 small kinds of 100 atoms": 1e7 * b_atom, "how many of each (1e6 counts)": 1e6 * glen(w)}
    if "matrix" in MUT:
        atoms = sum(p["atoms"] for p in made.values())
        listed["the record's square table"] = atoms * (atoms - 1) / 2
    cells = made["bone mineral"]["units"]
    own = {"bone mineral: 0.65 foreign groups a cell, 40 bits each": (0.2 * cells * 40, 0.65 * cells * 40,
                                                                    1.0 * cells * 40),
           "sugar stores: a branch or not at each unit": (0.47 * made["sugar stores"]["units"],
                                                          made["sugar stores"]["units"], made["sugar stores"]["units"]),
           "collagen's cross links": (1e22, 5e23, 1e24), "marks on DNA, 3e12 cells": (1e20, 1.7e20, 3e20)}
    a = [sum(listed.values()) + sum(v[k] for v in own.values()) for k in range(3)]
    k2 = nets["switched, one bond in eight broken"]["bits"]
    k2_lo, k2_hi = min(v["bits"] for v in nets.values()), max(v["bits"] for v in nets.values())
    sq = nets["switched, one bond in eight broken"]["squeezed"]
    fat = made["fat"]["units"]
    rest = (made["salts and small molecules"]["units"] + made["sugar stores"]["units"]
            + made["nucleic acids"]["units"])
    shape = {"water's network (K2)": (w * k2_lo, w * k2, w * k2_hi),
             "fat: 53 turning bonds of 3 settings, and its contacts": tuple(fat * (53 * math.log2(3) + c)
                                                                           for c in (20, 40, 60)),
             "protein: fold and side chains 4.6 bits a unit, 2 bonds to the network": tuple(
                 res * (4.6 + 2 * c) for c in (5, 8, 11)),
             "salts, sugars, nucleic acids: contacts": tuple(rest * c for c in (20, 30, 40))}
    b = [a[k] + sum(v[k] for v in shape.values()) for k in range(3)]
    kbit = KB * math.log(2) * NA
    ice = 189.13 * 0.018015 / kbit
    liquid = 69.95 / kbit
    conf = 2.27 / math.log(2)
    fold = 1.4 * 4184 / 300 / kbit
    floor = {"ice's leftover disorder alone": w * ice, "distinct arrangements of water (model, 300 K)": w * conf,
             "all of water's heat disorder, motion too": w * liquid, "a protein unit gives up on folding": res * fold}
    return {"made": made, "b_atom": b_atom, "listed": listed, "own": own, "a": a, "shape": shape, "b": b,
            "floor": floor, "c": w * conf, "squeezed": b[1] - w * (k2 - sq), "old_thermo": 70000 / 18.015 * NA * liquid,
            "per": {"ice": ice, "liquid": liquid, "conf": conf, "fold": fold, "k2": k2}}


# ------------------------------------------------------------------ B7 the trip, by the record's functions
def trip(n):
    es = tt._load("ell_si.py", "tt_es")
    ells = es.readings()[0]
    bud = tt.budget()
    low, top = tt.trip(n, ells["H"], bud), tt.trip(n, ells["F"], bud)
    if "linear_write" in MUT:
        top = dict(top, write_s=tt.trip(OLD, ells["F"], bud)["write_s"] * n / OLD)
    need = {k: al.least(n, al.OWN[k])[0] for k in ("none", "strength one", "the most of its range")}
    p = need["strength one"]
    last, above, rest, lines, shell = ci.bill(p, al.hole(n)["rh"])
    return {"n": n, "ell": (ells["H"], ells["F"]), "rh": (low["rh"], top["rh"]), "E": (low["E"], top["E"]),
            "write": (low["write_s"], top["write_s"]), "need": need, "push": ci.push(p, al.hole(n)["rh"]),
            "last_GeV": last / al.EV / 1e9, "above_J": above, "rest_J": rest}


def report():
    c = counts()
    nets = networks()
    print("B1 what a 70 kg body is made of:")
    for k, v in c["made"].items():
        print("   %-26s %5.1f kg  %.3g units  %.3g atoms" % (k, v["kg"], v["units"], v["atoms"]))
    print("   in all %.1f kg, %.4g atoms; the record's table gives %.4g" % (
        sum(v["kg"] for v in c["made"].values()), sum(v["atoms"] for v in c["made"].values()), record_atoms()))
    print("B2 code K1 on the record's molecules: %.1f bits an atom; the record's square table for a body: %.2g bits"
          % (c["b_atom"], 6.7e27 ** 2 / 2))
    print("B3 code K2, bits for each molecule, written and read back:")
    for k, v in nets.items():
        print("   %-38s %.2f bonds  %5.2f bits  read back %s  (%s); squeezed %.2f" % (
            k, v["bonds"], v["bits"], v["ok"], ", ".join("%s %.2f" % x for x in v["spent"].items()), v["squeezed"]))
    print("B4 count (a): %.2g bits (%.1g to %.1g).  Kinds and counts %.2g; the units that are their own kind:"
          % (c["a"][1], c["a"][0], c["a"][2], sum(c["listed"].values())))
    for k, v in c["own"].items():
        print("   %-58s %.2g" % (k, v[1]))
    print("B5 count (b): %.3g bits (%.2g to %.2g), %.2f of the old %.4g" % (c["b"][1], c["b"][0], c["b"][2],
                                                                           c["b"][1] / OLD, OLD))
    for k, v in c["shape"].items():
        print("   %-72s %.2g" % (k, v[1]))
    print("B6 count (c), floors: per molecule ice %.3f, arrangements %.2f, all heat %.2f bits; a protein unit %.2f"
          % (c["per"]["ice"], c["per"]["conf"], c["per"]["liquid"], c["per"]["fold"]))
    for k, v in c["floor"].items():
        print("   %-50s %.3g" % (k, v))
    print("   the record's fourth count, 70 kg as water: %.4g" % c["old_thermo"])
    print("B7 the trip (l = %.3g m and %.5g m):" % trip(OLD)["ell"])
    for name, n in (("old, item 108", OLD), ("(b) by K2", c["b"][1]), ("(b) low", c["b"][0]), ("(b) high", c["b"][2]),
                    ("(b) squeezed", c["squeezed"]),
                    ("(b), no water net", c["b"][1] - c["shape"]["water's network (K2)"][1]),
                    ("(c) the floor", c["c"]), ("(a)", c["a"][1])):
        t = trip(n)
        print("   %-18s N %.3g  hole %.3g, %.3g m  energy %.3g, %.3g J  write %.4g, %.4g s  charges %.0f (%.0f to "
              "%.0f)  push %.3f, last one %.0f TeV, all %.2f J above %.2f J of rest" % (
                  name, n, *t["rh"], *t["E"], *t["write"], t["need"]["strength one"], t["need"]["none"],
                  t["need"]["the most of its range"], t["push"], t["last_GeV"] / 1000, t["above_J"], t["rest_J"]))


def selftest(quiet=False):
    ok = []

    def say(tag, good, s):
        ok.append(bool(good))
        if not quiet:
            print("%s %s: %s" % (tag, "ok" if good else "FAILED", s), flush=True)
    say("B0", words(), "M's words verbatim inside their items (33, 108, 131, 136, 146, 147, 285, 438)")
    made, elem = body()
    kg, atoms = sum(v["kg"] for v in made.values()), sum(v["atoms"] for v in made.values())
    el_ok = all(abs(elem[e] / (70 * stock.HUMAN[e]) - 1) < 0.07 for e in ("O", "C", "H", "N"))
    say("B1", abs(kg - 70) < 0.5 and abs(atoms / record_atoms() - 1) < 0.03 and el_ok,
        "%.1f kg, %.4g atoms against the record's %.4g; O, C, H and N within 7 in 100 of the record's table" % (
            kg, atoms, record_atoms()))
    trips = all(mol_read(mol_code(Z, b))[:2] == (list(Z), sorted((min(x), max(x)) for x in b))
                for Z, b in enc.MOLECULES.values())
    bag = [(*enc.MOLECULES["water"], 1000), (*enc.MOLECULES["ethanol"], 3)]
    back = bag_read(bag_code(bag))
    say("B2", trips and back[1] and [x[2] for x in back[0]] == [1000, 3] and glen(1000) == len(enc.gamma(1000))
        and len({mol_code(*m) for m in enc.MOLECULES.values()}) == 6,
        "K1 read back exactly on the record's six molecules and on a bag of two kinds; %.1f bits an atom" % per_atom())
    nets = networks()
    ice = nets["ice"]
    n = ice["n"]
    other = orient(n, {(min(a, b), max(a, b)) for a, b in ice["edges"]}, random.Random(1))
    differs = net_code([0] * n, other)[0] != ice["code"]
    lab = [0] * 30 + [3, 0, 7]
    mix = [(k, k + 1) for k in range(0, 31, 2)] + [(30, 32)]
    mixed = net_code(lab, mix)
    floor_ice = 189.13 * 0.018015 / (KB * math.log(2) * NA)
    say("B3", all(v["ok"] for v in nets.values()) and differs and same_net(lab, mix, mixed[1], net_read(mixed[0]))
        and ice["spent"]["direction"] > floor_ice and 10 < nets["switched, one bond in eight broken"]["bits"] < 30,
        "K2 read back exactly on 4 networks of %d and on a mix of kinds in pieces; another pointing of ice's bonds "
        "reads differently; its direction bits, %.2f a molecule, are above ice's floor %.3f; liquid model %.1f bits"
        % (n, ice["spent"]["direction"], floor_ice, nets["switched, one bond in eight broken"]["bits"]))
    c = counts(nets)
    say("B4", c["a"][2] < 1e-2 * OLD and c["a"][0] > 1e24, "(a) = %.2g bits (%.1g to %.1g), under 1 in 100 of the old"
        % (c["a"][1], c["a"][0], c["a"][2]))
    say("B5", c["b"][2] < 0.5 * OLD and c["c"] < c["b"][0] and c["shape"]["water's network (K2)"][1] > 0.85 * c["b"][1],
        "(b) = %.3g bits (%.2g to %.2g), under half the old count at its highest; water's network is %.2f of it"
        % (c["b"][1], c["b"][0], c["b"][2], c["shape"]["water's network (K2)"][1] / c["b"][1]))
    say("B6", abs(c["old_thermo"] / 2.840e28 - 1) < 2e-3 and abs(c["per"]["ice"] - math.log2(1.5)) < 0.01
        and c["floor"]["ice's leftover disorder alone"] < c["c"] < c["floor"]["all of water's heat disorder, "
                                                                              "motion too"],
        "(c) = %.2g bits; the READ entropy of water gives back the record's fourth count, %.4g; ice's READ figure "
        "is %.3f bits a molecule against log2(3/2)" % (c["c"], c["old_thermo"], c["per"]["ice"]))
    t0, t1 = trip(OLD), trip(c["b"][1])
    x = c["b"][1] / OLD
    say("B7", abs(t0["write"][1] / 39786 - 1) < 1e-3 and abs(t0["write"][0] / 1582 - 1) < 1e-3
        and abs(t0["E"][1] / 1.633e18 - 1) < 1e-3 and abs(t0["need"]["strength one"] / 24678 - 1) < 1e-3
        and abs(t1["write"][1] / t0["write"][1] / x ** (4 / 3) - 1) < 1e-6
        and abs(t1["E"][0] / t0["E"][0] / x ** (2 / 3) - 1) < 1e-6 and t1["need"]["strength one"] < 20000,
        "at the old count the record's 39,786 s, 1,582 s, 1.633e18 J and 24,678 charges come back; at the new, energy "
        "x %.3f, write x %.3f, %.0f charges" % (x ** (2 / 3), x ** (4 / 3), t1["need"]["strength one"]))
    return all(ok)


def mutants():
    names = {"no_dir": "K2 without the bond's direction", "matrix": "(a) with the record's square table",
             "all_water": "a body of water only", "linear_write": "the write taken to grow as N"}
    caught = 0
    for m, what in names.items():
        MUT.clear()
        MUT.add(m)
        try:
            r = selftest(quiet=True)
        except Exception:
            r = False
        caught += not r
        print("mutant %-13s (%s): %s" % (m, what, "caught" if not r else "SURVIVED"), flush=True)
    MUT.clear()
    print("%d/%d caught" % (caught, len(names)))
    return caught == len(names)


if __name__ == "__main__":
    arg = sys.argv[1:]
    if arg and arg[0] == "--selftest":
        sys.exit(0 if selftest() and mutants() else 1)
    if arg and arg[0] == "--mutants":
        sys.exit(0 if mutants() else 1)
    report()
