#!/usr/bin/env python3
"""ell_pull.py -- item 641 (M: "The shape you adopted is endless - its the multiverse ... the offset keeps each cell
contain, but their is another force that pulls the whole of the bulk together.  Read my works in the corpus involving
the multiverse as a closed index").  M's two forces and M's closed index, tested in the 8D bulk adopted at 638.
Worked in the conversation (computed, stdlib + sympy, and tools/cypher.py's operator; READ where marked; deduced where
marked; not verified by a separate session); 2026-12-23.  Sources, READ: [DL] Deser and Levin, gr-qc/9706018; [CS] Csaki
and Shirman, hep-th/9908186; M's works in the corpus, listed in PULL-641.md.

  T0 (read) M's words 641, verbatim.
  T1 (read) The corpus, verbatim: universes are closed indexes in "the only truly open index which is the multiverse
     dimension" (transitions, message 196); "nothing occupies the space because it is open" (258); the empty places
     "might be occupied by factor/force that all these mechanisms act upon" (389); "14D is the multiverse containing
     every possible tower in a closed dimension" (chat 52, 122); "The one constant amongst all universes" (124); and
     items 123 and 136, closed means totality, however infinite.  The seated volumes record the multiverse reading as
     "unclosable".
  T2 (computed, exact) The pull is in the shape already.  The 8D bulk bends inward everywhere, at one constant K8 =
     1/l^2 + 3/a^2, the same for every cell.  Each wall pushes against it.  The pull left inside one wall is K7 = K8 -
     1/a^2, two walls K6, three walls K5 = 1/l^2, and at our own place K4 = -1/L_H^2: the offset.  So the offset is the
     last link of a chain of five constants, the shared pull less four pushes: a constant in a hierarchy (639).
  T3 (READ; computed) As forces: H^2 = push^2 - pull^2, [DL]'s formula for an accelerated observer.  Along the depth
     the pull is c^2/l = 1.2e22 m/s^2 at l = 7.43 um; our plane's push is larger by 1.2e-41 m/s^2, and that is the dark
     energy.
  T4 (computed, exact) Endless, and finite in total.  The outside has no edge, but the pull makes its whole content
     finite: per unit of our spacetime, a volume of (2/105) a^3 l, and gravity's weight (2/15) a^3 l.  Without the pull
     the outside holds an endless volume.
  T5 (computed) The closed index.  List the cells of one bulk by their four pushes and the offset, and the index is open:
     E = 137 on 25 cells, 547 on 93, and no reversal of the coordinates closes it.  List the same cells by the nested
     constants K7 > K6 > K5 > K4 and it is closed, E = 0.  Why (exact): the law is then a chain of two-place steps, which
     meet and join keep.  M's 196 and 123 are both right, in different coordinates.
  T6 (computed; READ) Cells need nothing else to hold them.  Walls stand still when "the mechanical forces acting on the
     junction exactly cancel" [CS].  With no offset the same bulk holds a second cell at any distance from ours, every
     wall of positive tension and every region bending at K8.  Pull and push cancel at each distance, so the neighbour
     neither falls in nor runs away.  Item 640's missing holder is the pull.
  T7 (computed) What stays open.  No distance is preferred, so the pull does not set a cell's share.  Nor does it set the
     offset: the chain falls from K8 to 2e-40 of it at K5, and from K5 to 2e-63 of that at K4.  Two near-balances,
     neither explained.  640's extra field is not needed for the offset to exist.
  T8 (computed; deduced) What this is.  A geometry in which M's reading holds, not evidence that other universes exist.
     T5's E = 0 is about how the cells are written down: the same 25 cells give 137 and 0.  The balance of T6 is not
     shown to be stable, and it holds with the offset at zero.  No register row rests on this, and none changes.

python3 ell_pull.py [--selftest | --mutants]
"""
import importlib.util
import itertools
import json
import math
import os
import re
import sys
from fractions import Fraction as Fr

import sympy as sp

HERE = os.path.dirname(os.path.abspath(__file__))
D68 = os.path.dirname(HERE)
ROOT = os.path.dirname(os.path.dirname(os.path.dirname(D68)))
RULINGS = os.path.join(D68, "M-RULINGS-2026-10-03.md")
CHATS = os.path.join(ROOT, "drive", "chats", "2026-08")
REG = os.path.join(ROOT, "method", "members", "The_Method_1_6___The_Register-2.md")
MUT, _MOD = {}, {}
WORDS = ("The shape you adopted is endless - its the multiverse", "So the offset keeps each cell contain, but their is "
         "another force that pulls the whole of the bulk together.", "Read my works in the corpus involving the "
         "multiverse as a closed index")
TRANS, C52 = "764406b9-5552-45a2-9bf6-adb32378bf73.json", "182637ad-bb08-42e0-ae6e-58708afa667a.json"
QUOTES = ((TRANS, 196, "all universes are closed indecies which exist in the only truly open index which is the "
           "multiverse dimension"), (TRANS, 258, "nothing occupies the space because it is open"),
          (TRANS, 389, "the 36 might be occupied by factor/force that all these mechanisms act upon"),
          (C52, 122, "14D is the multiverse containing every possible tower in a closed dimension"),
          (C52, 124, "The one constant amongst all universes"))
L_P, L_H, C2, ELL = 1.616255e-35, 1.659e26, 8.987551787e16, 7.428e-6


def _item(n):
    m = re.search(r"^%d\. .*?(?=^\d{3}\. |\Z)" % n, open(RULINGS, encoding="utf-8").read(), re.M | re.S)
    return " ".join(m.group(0).split()) if m else ""


def quotes():
    """M's own messages in the chat export, by conversation and number; then the rulings and the Register."""
    ok = []
    for name, n, text in QUOTES:
        msg = json.load(open(os.path.join(CHATS, name), encoding="utf-8"))["chat_messages"][n]
        body = " ".join(c.get("text", "") for c in msg["content"] if c.get("type") == "text") or msg["text"]
        ok.append(msg["sender"] == "human" and text in " ".join(body.split()))
    ok.append("every position infinitely possible as a closed dimension" in _item(123))
    ok.append("an infinite amount of contents in a dimension is still a closed dimension" in _item(136))
    ok.append("SO NOT FALSE, NOT TRUE, unclosable" in open(REG, encoding="utf-8").read())
    return ok


def curvature(n, f, df, ddf, eta):
    """K with R_ij = -(n - 1) K g_ij for f^-2 flat in n dimensions, from Christoffel symbols; None if not constant."""
    r = range(n)

    def num(i, j, k):
        return (i == j) * df[k] + (i == k) * df[j] - eta[j] * (j == k) * eta[i] * df[i]
    gam = [[[-num(i, j, k) / f for k in r] for j in r] for i in r]

    def dgam(i, j, k, m):
        up = (i == j) * ddf[k][m] + (i == k) * ddf[j][m] - eta[j] * (j == k) * eta[i] * ddf[i][m]
        return -up / f + num(i, j, k) * df[m] / f ** 2
    ks = set()
    for j in r:
        for k in r:
            e = sum(dgam(i, j, k, i) - dgam(i, j, i, k) + sum(
                gam[i][i][m] * gam[m][j][k] - gam[i][k][m] * gam[m][j][i] for m in r) for i in r)
            if j == k:
                ks.add(-e * f ** 2 / ((n - 1) * eta[j]))
            elif e != 0:
                return None
    return ks.pop() if len(ks) == 1 else None


def chain(big_r, s, a):
    """K8, K7, K6, K5 inside 0 to 3 walls of the crossing with an offset (639 N1), and K4 of our own place."""
    q = (s - 1) / (2 * big_r ** 2)
    pt = [Fr(1, 9), Fr(1, 5), Fr(1, 7), Fr(1, 2), Fr(3, 4), Fr(1, 3), Fr(1, 4), Fr(2, 5)]
    out = []
    for n in (8, 7, 6, 5):
        eta, x = [-1] + [1] * (n - 1), pt[:n]
        f = 1 + q * (big_r ** 2 - sum(e * y * y for e, y in zip(eta, x))) + sum(x[5:]) / a
        df = [-2 * q * e * y + (1 / a if i > 4 else 0) for i, (e, y) in enumerate(zip(eta, x))]
        ddf = [[-2 * q * eta[i] if i == j else Fr(0) for j in range(n)] for i in range(n)]
        out.append(curvature(n, f, df, ddf, eta))
    push0 = (1 + 2 * q * big_r ** 2) / big_r                  # our plane's bending
    return out, push0, -1 / big_r ** 2


def defect(cells, op):
    ix, mod = op.Index("cells", ["c%d" % i for i in range(len(next(iter(cells))))], sorted(cells)), op
    return len(mod.op_algebra(ix, {"algebra_budget": 20000})[0]) - len(ix.cells)


def index(pull, top, most, op, turns=False):
    """The cells of one bulk, whole-number pushes 1..top, offset 0..most: by pushes, and by nested constants."""
    push, nest = set(), set()
    for t in itertools.product(range(1, top + 1), repeat=4):
        k7 = pull - t[0]
        k6, k5 = k7 - t[1], k7 - t[1] - t[2]
        k4 = k5 - t[3]
        if k5 >= 1 and -most <= k4 <= 0:
            push.add(t + (-k4,))
            nest.add((k7, k6, k5, -k4 if MUT.get("unnested") else k4))
    best = min(defect({tuple(v * s for v, s in zip(c, (1,) + z)) for c in push}, op)
               for z in itertools.product((1, -1), repeat=4)) if turns else None
    return len(push), defect(push, op), best, defect(nest, op)


def neighbour(dist, a=0.3, ell=1.0):
    """Our cell and a second one a distance away on the same wall: worst departure from |slope|^2 = K8, and whether each
    wall between two regions has positive tension.  f is the largest of the regions' linear functions."""
    k8 = 1 / ell ** 2 + 3 / a ** 2
    regions = [((s[0] / ell, s[1] / a, s[2] / a, s[3] / a), 1.0) for s in itertools.product((1, -1), repeat=4)]
    root = math.sqrt(k8) * (0.9 if MUT.get("weak_region") else 1)
    regions.append(((0.0, root, 0.0, 0.0), 1.0 - dist * (root - 1 / a)))
    bent = max(abs(sum(x * x for x in b) / k8 - 1) for b, _ in regions)

    def f(y):
        return [sum(p * v for p, v in zip(b, y)) + c for b, c in regions]
    ours, theirs = f((0, 0, 0, 0)), f((0, dist, 0, 0))
    meet = [sum(abs(v - max(z)) < 1e-9 * max(1, max(z)) for v in z) for z in (ours, theirs)]
    return bent, meet, max(ours), max(theirs)


def compute():
    o = {"words": [w in _item(641) for w in WORDS], "quotes": quotes(), "chain": []}
    for big_r, s, a in ((Fr(3, 2), Fr(5, 3), Fr(1, 2)), (Fr(40), Fr(7), Fr(1, 9))):
        ks, push0, k4 = chain(big_r, s, a)
        ell2, w = big_r ** 2 / (s * s - 1), 1 / a ** 2
        o["chain"].append(ks == [1 / ell2 + 3 * w, 1 / ell2 + 2 * w, 1 / ell2 + w, 1 / ell2]
                          and k4 == ks[3] - push0 ** 2)
    o["pull"], o["extra"] = C2 / ELL, C2 * ELL / (2 * L_H ** 2)
    a, ell, x = sp.symbols("a ell x", positive=True)
    o["content"] = [sp.simplify(16 * ell * a ** 3 * sp.integrate(x ** 3 / 6 * (1 + x) ** -n, (x, 0, sp.oo))
                                ) for n in (8, 6)]
    o["flat"] = sp.integrate(x ** 3 / 6, (x, 0, sp.oo))
    if "op" not in _MOD:
        spec = importlib.util.spec_from_file_location("e641_op", os.path.join(ROOT, "tools", "cypher.py"))
        _MOD["op"] = importlib.util.module_from_spec(spec)
        sys.modules["e641_op"] = _MOD["op"]
        spec.loader.exec_module(_MOD["op"])
    o["index"] = [index(6, 3, 3, _MOD["op"], True), index(8, 4, 3, _MOD["op"])]
    o["near"] = [neighbour(d) for d in (0.01, 1.0, 1e3, 1e6)]
    reach = 1.5 * (L_P ** 2 * ELL) ** (1 / 3)
    o["links"] = (1 / ELL ** 2) / (1 / ELL ** 2 + 3 / reach ** 2), (ELL / L_H) ** 2
    return o


def checks(o):
    r = [("T0", "read", "M's words 641 verbatim", all(o["words"]))]
    r.append(("T1", "read", "%d of %d quotes found where they stand" % (sum(o["quotes"]), len(o["quotes"])),
              all(o["quotes"])))
    r.append(("T2", "computed", "the chain K8 > K7 > K6 > K5 > K4, each step one push, exact at 2 crossings: %s"
              % o["chain"], all(o["chain"])))
    r.append(("T3", "computed", "pull %.2e m/s^2, our push larger by %.2e" % (o["pull"], o["extra"]),
              abs(o["pull"] / 1.21e22 - 1) < 1e-2 and abs(o["extra"] / 1.213e-41 - 1) < 1e-2))
    a, ell = sp.symbols("a ell", positive=True)
    r.append(("T4", "computed", "content %s and %s; with no pull %s" % (*o["content"], o["flat"]),
              o["content"] == [2 * a ** 3 * ell / 105, 2 * a ** 3 * ell / 15] and o["flat"] == sp.oo))
    i, j = o["index"]
    r.append(("T5", "computed", "by pushes E = %d on %d cells (%d at best) and %d on %d; nested, E = %d and %d"
              % (i[1], i[0], i[2], j[1], j[0], i[3], j[3]), i[1] > 0 and i[2] > 0 and j[1] > 0 and i[3] == j[3] == 0))
    n = o["near"]
    r.append(("T6", "computed", "a second cell at 4 distances: bending off by %.0e at most; regions meeting at ours %s, "
              "at theirs %s" % (max(x[0] for x in n), n[0][1][0], n[0][1][1]), max(x[0] for x in n) < 1e-12
              and all(x[1] == [16, 9] for x in n) and all(x[2] == 1 for x in n)))
    r.append(("T7", "computed", "K5 is %.1e of K8, the offset %.1e of K5" % o["links"],
              2.0e-40 < o["links"][0] < 2.2e-40 and 1.9e-63 < o["links"][1] < 2.1e-63))
    r.append(("T8", "computed", "one set of %d cells, E = %d or %d by how it is written" % (i[0], i[1], i[3]),
              i[1] != i[3]))
    return r


def selftest():
    r = checks(compute())
    for tag, status, text, ok in r:
        print("  [%s] %s (%s) %s" % ("ok" if ok else "FAIL", tag, status, text))
    n = sum(1 for x in r if x[3])
    print("selftest: %d/%d" % (n, len(r)))
    return n == len(r)


def mutants():
    names, caught = ("unnested", "weak_region"), 0
    for m in names:
        MUT.clear()
        MUT[m] = True
        try:
            bad = [x[0] for x in checks(compute()) if not x[3]]
        except Exception as exc:                              # noqa: BLE001
            bad = [type(exc).__name__]
        caught += bool(bad)
        print("  mutant %-12s %s" % (m, "caught by " + ", ".join(bad) if bad else "MISSED"))
    MUT.clear()
    print("%d/%d caught" % (caught, len(names)))
    return caught == len(names)


if __name__ == "__main__":
    if "--mutants" in sys.argv:
        sys.exit(0 if mutants() else 1)
    sys.exit(0 if selftest() else 1)
