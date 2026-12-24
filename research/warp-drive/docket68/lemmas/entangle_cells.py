#!/usr/bin/env python3
"""entangle_cells.py -- item 686: what joins us to position n is entanglement, by M's method equation on a closed index.

M, 686: "yes entanglement. Think of my method equation for entangling any two cells in a closed index. Remember that we
view the 8D as a closed index even though its contents are infinite."

The Method, on its title page: E(X) = |R(X)| - |X| = 0.  Section 7.3: "For any two cells x, y in L, both x v y and
x ^ y -- the coordinatewise maximum and minimum -- are again in L."  Section 8.2: rank(a v b) + rank(a ^ b) = rank(a) +
rank(b).  Section 7.4: "L is infinite".

  C1 (computed, exact) On the book's own index L, 976 cells: every one of its 475800 pairs has its meet and its join in
     L, and the two together carry just what the pair carried, in every coordinate and not in rank alone, since the
     lesser and the greater of two numbers add to their sum.
  C2 (computed, exact) So two cells can trade.  Give each other any of the coordinates in which they differ, and keep
     both results in the index: the ways to do it number 2^m, always a power of two.  m is the number of blocks that
     the index lets them trade one at a time (Birkhoff: the pieces of their difference among the join-irreducibles).
  C3 (computed, exact) Laid on one another, those 2^m ways are one state of two systems.  It holds m bits of
     entanglement exactly, and every coordinate's total is the same in all of it.  136 (10): "an exact value of
     entanglement between any two given point".
  C4 (computed) An index that is not closed can fail at it.  In the periodic table, E = 36, and in 641's universes
     written by their pushes, E = 137, some pairs have no meet or no join in the index.  By nested amounts, E = 0, none.
  C5 (computed, exact) How much two cells can share is how much they differ.  Where N coordinates are free of one
     another and the two cells differ in all of them, m = N.  A README of N bits, against a cell that holds none of it,
     has m = N: each of its bits is there, 0 or 1, or not there.  230: position 2 "does not contain that exact matter
     configuration".  Against a cell filled with chance bits about half differ.  Against one that holds the same, m = 0.
  C6 (computed) By their constants alone two universes of 641's index share at most a few bits.  The rest has to come
     from what they contain, and that is without end.

  C7 (computed, exact) The Method has the number already.  Section 9.2: "Between any two points there is an interval,
     and the method returns its measure", d(x,y), the product of |x_i - y_i| + 1.  Where the coordinates are free of one
     another, every cell of that interval can be one side's with what is left over the other's.  Those d splits have the
     same totals, and laid on one another they hold log2 d bits exactly.  It is the most the two can share while each
     stays between them: N bits for N yes-or-no coordinates, none for a cell with itself, d(x,x) = 1.  On L, whose
     coordinates lean on one another, never more than that and often less.
  C8 (computed) What becomes of it in the write.  A small hole holds at most N bits, and whatever it shares with one
     party it cannot share with another: a pure whole splits its N exactly between position n and our side.  A hole that
     starts with all N shared with position n, takes in N and shines out N, ends with half of it if what comes in is
     pure, and with none if what comes in is entangled with something left here.  (Random Clifford circuits, 32 qubits.)

WHAT THIS IS NOT.  What is kept is each coordinate's total.  An energy that mixes two coordinates is not kept by a
trade: x1 x2 is 0 on the pair (1,0), (0,1) and 1 on their meet with their join.  And closure lets any two cells be
entangled.  It does not make them so.  That they are is M's (100, 140, 686).

python3 entangle_cells.py [--selftest | --mutants]
"""
import importlib.util
import itertools
import os
import random
import sys

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.dirname(HERE))))
sys.path.insert(0, HERE)
import ell_leak as el  # noqa: E402

MUT = {}
WORDS = ("Think of my method equation for entangling any two cells in a closed index",
         "we view the 8D as a closed index even though its contents are infinite")
BOOK = ("For any two cells x, y ∈ Λ, both x ∨ y and x ∧ y", "rank(a ∨ b) + rank(a ∧ b) = rank(a) + rank(b)",
        "Λ is infinite; every count in this book is stated at explicit caps",
        "Between any two points there is an interval, and the method returns its measure")


def tool():
    spec = importlib.util.spec_from_file_location("cypher_ec", os.path.join(ROOT, "tools", "cypher.py"))
    mod = importlib.util.module_from_spec(spec)
    sys.modules["cypher_ec"] = mod
    spec.loader.exec_module(mod)
    return mod


class Cells:
    """a set of whole-number cells with a fast 'is it in the index'"""
    def __init__(self, cells):
        self.x = np.array(sorted(set(map(tuple, cells))), dtype=np.int64)
        if MUT.get("hole"):                                        # one cell taken out of the middle
            self.x = np.delete(self.x, len(self.x) // 2, axis=0)
        self.lo, span = self.x.min(0), np.ptp(self.x, axis=0) + 1
        self.w = np.cumprod(np.concatenate([[1], span[:-1]]))
        self.inside = np.zeros(int(span.prod()), bool)
        self.inside[(self.x - self.lo) @ self.w] = True
        i, j = np.triu_indices(len(self.x), 1)
        self.a, self.b = self.x[i], self.x[j]

    def has(self, y):
        return self.inside[(y - self.lo) @ self.w]

    def open_pairs(self):
        """C1, C4: pairs without their meet or their join; and the most by which any coordinate's total is off"""
        lo, hi = np.minimum(self.a, self.b), np.maximum(self.a, self.b)
        off = int(np.abs(lo + hi - self.a - self.b).max())
        return int((~(self.has(lo) & self.has(hi))).sum()), len(self.a), off

    def trades(self):
        """C2: for each pair, the ways to trade coordinates that keep both results in the index"""
        d = self.x.shape[1]
        same = (self.a == self.b).sum(1)
        n = np.zeros(len(self.a), np.int64)
        for mask in itertools.product((False, True), repeat=d - 1):
            m = np.array(mask + (False,))
            n += self.has(np.where(m, self.b, self.a)) & self.has(np.where(m, self.a, self.b))
        return 2 * n // 2 ** same                                  # the other half: the same with the sides turned round


def tangle(cells, a, b):
    """C3: the trades of a and b laid on one another: how many, the state's bits, the number of sets of totals"""
    inside, ways = set(map(tuple, cells)), set()
    for mask in itertools.product((0, 1), repeat=len(a)):
        x = tuple(q if m else p for p, q, m in zip(a, b, mask))
        y = tuple(p if m else q for p, q, m in zip(a, b, mask))
        if x in inside and y in inside:
            ways.add((x, y))
    left, right = ({w[k]: i for i, w in enumerate(sorted(ways, key=lambda t: t[k]))} for k in (0, 1))
    c = np.zeros((len(left), len(right)))
    for x, y in ways:
        c[left[x], right[y]] = len(ways) ** -0.5
    p = np.linalg.svd(c, compute_uv=False) ** 2
    p = p[p > 1e-12]
    totals = {tuple(u + v for u, v in zip(*w)) for w in ways}
    return len(ways), float(-(p * np.log2(p)).sum()), len(totals)


def readme(n=10, tries=300):
    """C5: a README of n bits against a cell that lacks it, one filled by chance, and one that holds the same.  Each
    bit is a coordinate: 0 it is not there, 1 it is a nought, 2 it is a one.  The mean of m over random READMEs"""
    rng = random.Random(686)

    def bits(a, b):                                             # free coordinates: each trades alone
        return sum(p != q for p, q in zip(a, b))
    out = [0.0, 0.0, 0.0]
    for _ in range(tries):
        a = [rng.randint(1, 2) for _ in range(n)]
        for i, b in enumerate(([0] * n, [rng.randint(1, 2) for _ in range(n)], a)):
            out[i] += bits(a, b) / tries
    small = list(itertools.product(range(3), repeat=4))            # and by C3, on four bits
    return out, tangle(small, (1, 2, 2, 1), (0, 0, 0, 0))[:2]


def splits(inside, a, b):
    """the ways to split the pair's totals between two cells of the index, each lying between a and b"""
    return sum(u in inside and tuple(p + q - w for p, q, w in zip(a, b, u)) in inside
               for u in itertools.product(*[range(min(p, q), max(p, q) + 1) for p, q in zip(a, b)]))


def measure(cells, tries=4000):
    """C7: splits of a pair that keep each coordinate's total and stay between the two, against the Method's d(x,y)"""
    rng, cells = random.Random(9), [tuple(c) for c in cells]
    inside, over, under, bits = set(cells), 0, 0, 0.0
    for _ in range(tries):
        a, b = rng.sample(cells, 2)
        d, ways = 1, splits(inside, a, b)
        for p, q in zip(a, b):
            d *= abs(p - q) + (0 if MUT.get("short") else 1)
        over, under, bits = over + (ways > d), under + (ways < d), bits + np.log2(ways) / tries
    free = {}
    for name, a, b in (("yes or no", (1,) * 6, (0,) * 6), ("wider", (3, 0, 2), (0, 1, 2)), ("itself", (2, 1), (2, 1))):
        us = list(itertools.product(*[range(min(p, q), max(p, q) + 1) for p, q in zip(a, b)]))
        c = np.zeros((len(us), len(us)))
        for i, u in enumerate(us):
            c[i, us.index(tuple(p + q - w for p, q, w in zip(a, b, u)))] = len(us) ** -0.5
        p = np.linalg.svd(c, compute_uv=False) ** 2
        free[name] = (int(np.prod([abs(x - y) + 1 for x, y in zip(a, b)])), abs(float((p * np.log2(p)).sum())))
    return over, under, bits, tries, free


class Clifford:
    """a stabilizer state on n qubits, from all noughts: its entropies are whole numbers and exact"""
    def __init__(self, n):
        self.x, self.z = np.zeros((n, n), bool), np.eye(n, dtype=bool)

    def h(self, a):
        self.x[:, a], self.z[:, a] = self.z[:, a].copy(), self.x[:, a].copy()

    def cx(self, a, b):
        self.x[:, b] ^= self.x[:, a]
        self.z[:, a] ^= self.z[:, b]

    def bell(self, a, b):
        self.h(a)
        self.cx(a, b)

    def stir(self, qubits, rng):
        for _ in range(4 * len(qubits)):
            a, b = rng.sample(qubits, 2)
            for q in (a, b):
                if rng.random() < 0.5:
                    self.h(q)
                if rng.random() < 0.5:
                    self.z[:, q] ^= self.x[:, q]
            self.cx(a, b)

    def entropy(self, part):
        """bits: the rank of the generators seen on the part, less its size"""
        rows = [int("".join("01"[int(v)] for v in np.concatenate([self.x[i, part], self.z[i, part]])), 2)
                for i in range(len(self.x))]
        rank = 0
        while rows:
            top = max(rows)
            if not top:
                break
            rank, bit = rank + 1, top.bit_length() - 1
            rows.remove(top)
            rows = [v ^ top if v >> bit & 1 else v for v in rows]
        return rank - len(part)


def write(n=8, tries=12):
    """C8: what the hole still shares with position n when it is written, by what comes in; and the split's exactness"""
    out, exact = {}, True
    for kind in ("pure", "entangled here"):
        left = 0.0
        for t in range(tries):
            rng, s = random.Random(100 * t + len(kind)), Clifford(4 * n)
            far, hole = list(range(n)), list(range(n, 2 * n))
            into, here = list(range(2 * n, 3 * n)), list(range(3 * n, 4 * n))
            for a, b in zip(far, hole):
                s.bell(a, b)
            if kind != "pure":
                for a, b in zip(here, into):
                    s.bell(a, b)
            for q in list(into) * (not MUT.get("still")):
                hole.append(into.pop(0))
                s.stir(hole, rng)
                here.append(hole.pop(rng.randrange(len(hole))))
            ours = here + into
            sh = s.entropy(hole)
            with_far = (s.entropy(far) + sh - s.entropy(far + hole)) / 2
            with_us = (s.entropy(ours) + sh - s.entropy(ours + hole)) / 2
            exact &= with_far + with_us == sh and sh <= n
            left += with_far / tries
        out[kind] = left / n
    return out, exact


def compute():
    c = tool()
    book = Cells(c._lambda().cells)
    n = book.trades()
    most = int(n.argmax())
    push, nest = universes()
    text = " ".join(el._item(686).split())
    volume = open(os.path.join(ROOT, "method", "members", "The_Method_1_6-2.md"), encoding="utf-8").read()
    volume = " ".join(volume.split())
    return {"words": all(w in text for w in WORDS) and all(w in volume for w in BOOK), "size": len(book.x),
            "book": book.open_pairs(), "powers": sorted(set(n.tolist())),
            "often": float(np.log2(np.maximum(n, 1)).mean()),
            "state": tangle(book.x.tolist(), tuple(book.a[most].tolist()), tuple(book.b[most].tolist())),
            "table": Cells(c._periodic().cells).open_pairs(), "push": Cells(push).open_pairs(),
            "nest": Cells(nest).open_pairs(), "constants": (int(Cells(nest).trades().max()), max(
                splits(nest, a, b) for a, b in itertools.combinations(sorted(nest), 2))),
            "readme": readme(),
            "measure": measure(book.x.tolist()), "write": write()}


def universes(pull=6, top=3, most=3):
    """641's 25 cells: by their four pushes and offset, and by the nested amounts K7 > K6 > K5 > K4"""
    push, nest = set(), set()
    for t in itertools.product(range(1, top + 1), repeat=4):
        k = [pull - sum(t[:i + 1]) for i in range(4)]
        if k[2] >= 1 and -most <= k[3] <= 0:
            push.add(t + (-k[3],))
            nest.add(tuple(k))
    return push, nest


def checks(o):
    r = [("C0", "read", "M's words 686, and the book's own (sections 7.3, 7.4 and 8.2)", o["words"])]
    gone, pairs, off = o["book"]
    r.append(("C1", "computed, exact", "on the book's index, %d cells: %d of %d pairs lack their meet or join, and "
              "no coordinate's total is off (%d)" % (o["size"], gone, pairs, off),
              (gone, off) == (0, 0) and pairs == 475800))
    r.append(("C2", "computed, exact", "ways to trade, over all those pairs: %s; %.2f blocks on average" % (
        o["powers"], o["often"]), all(v & (v - 1) == 0 and v >= 2 for v in o["powers"])))
    ways, bits, totals = o["state"]
    r.append(("C3", "computed, exact", "the pair that can trade most: %d ways, %.6f bits, %d set of totals"
              % (ways, bits, totals), abs(2 ** bits - ways) < 1e-6 and totals == 1 and ways == max(o["powers"])))
    r.append(("C4", "computed", "pairs without their meet or join: %d of %d in the periodic table, %d of %d among "
              "641's universes by their pushes, %d of %d by nested amounts" % (
                  o["table"][:2] + o["push"][:2] + o["nest"][:2]),
              o["table"][0] > 0 and o["push"][0] > 0 and o["nest"][0] == 0))
    (lacks, chance, same), four = o["readme"]
    r.append(("C5", "computed, exact", "a README of 10 bits shares %.1f with a cell that lacks it, %.1f with a cell "
              "of chance bits, %.1f with one that holds it; by C3 on four bits, %d ways and %.4f bits" % (
                  lacks, chance, same, *four),
              abs(lacks - 10) < 1e-9 and 4.5 < chance < 5.5 and same < 1e-9 and abs(four[1] - 4) < 1e-9))
    r.append(("C6", "computed", "by their constants alone two of 641's universes trade in at most %d ways, "
              "and split their totals in at most %d, under %d bits" % (
                  *o["constants"], int(np.ceil(np.log2(o["constants"][1])))),
              2 <= o["constants"][0] <= o["constants"][1] <= 16))
    over, under, bits, tries, free = o["measure"]
    r.append(("C7", "computed, exact", "free coordinates: d = %d and %.4f bits (six yes-or-no), d = %d and %.4f bits, "
              "d = %d and %.4f bits (a cell with itself); on the book's index, %d pairs: %d share more than log2 d, %d "
              "less, %.2f bits on average" % (*free["yes or no"], *free["wider"], *free["itself"], tries, over, under,
                                              bits),
              all(abs(b - np.log2(d)) < 1e-9 for d, b in free.values()) and over == 0 and free["itself"][0] == 1))
    left, exact = o["write"]
    r.append(("C8", "computed", "left of the N shared with position n once the hole is written: %.2f if what comes in "
              "is pure, %.2f if it is entangled with something here; the hole's own bits always split exactly" % (
                  left["pure"], left["entangled here"]),
              exact and 0.4 < left["pure"] < 0.6 and left["entangled here"] < 0.12))
    return r


def selftest():
    r = checks(compute())
    for tag, status, text, ok in r:
        print("  [%s] %s (%s) %s" % ("ok" if ok else "FAIL", tag, status, text))
    n = sum(1 for x in r if x[3])
    print("selftest: %d/%d" % (n, len(r)))
    return n == len(r)


def mutants():
    """hole: one cell taken out of each index, so that it is no longer closed and some pairs cannot trade.  short: the
    measure without its + 1, so that a cell does not count itself.  still: a hole that is never written"""
    caught = 0
    for name, tag in (("hole", "C1"), ("short", "C7"), ("still", "C8")):
        MUT[name] = True
        bad = [x[0] for x in checks(compute()) if not x[3]]
        MUT.clear()
        caught += tag in bad
        print("  [%s] %s: %s" % ("caught" if tag in bad else "MISSED", name, ", ".join(bad)))
    print("mutants: %d/3" % caught)
    return caught == 3


if __name__ == "__main__":
    sys.exit(0 if (mutants() if "--mutants" in sys.argv else selftest()) else 1)
