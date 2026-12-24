#!/usr/bin/env python3
"""b7_join.py -- item 701: B7's status looked at again.  M adopted new words for the row (WORDING-700.md): "formation:
before the opening the positions are joined with no horizons: through the bulk within one universe, by entanglement
between universes (686, 689)".

  Its first half is proved as before.  Two places in one universe are both on our plane, so b7_geometry's G1 to G5 hold
without 275: before the opening the bulk is still, it has no trapped surface, and a curve through it joins the two.

  Its second half is new, and by M's 441 a ruling is no proof.  What can be shown, and what can't:

  J0 (read) M's words: 212, the bulk is everything and our universe a cell of it; 282's join; 686's entanglement.
  J1 (computed, exact) Sharing needs no horizon and makes none.  Our side by itself is the same whether another place
     holds the other half or not, and whatever is done there.  So b7_geometry holds on each side by itself.
  J2 (computed, exact) Across a horizon the bulk's quiet states do share.  A wave that is smooth through a horizon is a
     pair of like waves, one on each side, weighed by e^(-pi w), w its frequency over the horizon's own rate.  Each such
     pair shares some bits, at every w.
  J2r (READ) In general: a state with the Reeh-Schlieder property is entangled between any two regions set apart
     (Hollands and Sanders 1702.04924, Cor. 1), a horizon between them or not (Verch and Werner quant-ph/0403089, Thm
     8.2).  The lowest state, heat states and all states that are analytic in energy have it, on a fixed smooth
     background; for empty anti-de Sitter space Bros, Epstein and Moschella (hep-th/0111255, Lemma 4.1).
  J3 (computed) It is a matter of many waves.  Two single points of a chain with one between them share nothing at all;
     two longer stretches as far apart do.  So how much is shared can be very little.
  J4 (computed; READ) It isn't forced.  A state in which the two regions share nothing at all is made from the lowest
     one by a little noise that cancels every correlation between them, and it costs a finite energy.  Sanders
     (2304.03120, Thm 3.4) proves such states exist for a free field, smooth and with finite energy density.

  So B7's second half stands for a bulk in a quiet state, and the row needs one premise about nature: that the bulk's
state is one that shares.  That is M's 686 (and 100, 140).  STILL-685 had said it: "A still whole can just as well
hold two universes that share nothing".  By M's own scale (534, 538) such a row is COMPUTED-THEORIZED, its theorized
step named.

AGENT: a helper in this session read the papers and found J4's general argument; J4 here is mine, on a chain.

NOT SHOWN.  Nobody was found to have proved J2r for a bulk with a plane in it (the plane is a kink in the metric), for
gravity's own waves there, or with gravity itself quantised, where even "two regions" is disputed.  Two bulks with no
connection are not covered.  By 212 there is one bulk.  The amount is row I1's.

python3 b7_join.py [--selftest | --mutants]
"""
import math
import os
import re
import sys

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
RULINGS = os.path.join(HERE, "..", "M-RULINGS-2026-10-03.md")
MUT = {}
WORDS = ("everything everywhere all at once. Our universe is a cell in the bulk index", "yes entanglement. Think of my "
         "method equation", "through the bulk with no horizons until the opening")


def words():
    with open(RULINGS, encoding="utf-8") as f:
        text = re.sub(r"\s+", " ", f.read())
    return [w for w in WORDS if w not in text]


def here_only(d=6, seed=701):
    """J1: how far our side's state moves when anything at all is done to its partner, and the bits the two share"""
    rng = np.random.default_rng(seed)
    a = rng.normal(size=(d, d)) + 1j * rng.normal(size=(d, d))
    psi = a / np.linalg.norm(a)                                   # one shared state: here the rows, there the columns
    rho = psi @ psi.conj().T
    kraus = [rng.normal(size=(d, d)) + 1j * rng.normal(size=(d, d)) for _ in range(3)]
    w, v = np.linalg.eigh(sum(k.conj().T @ k for k in kraus))
    root = v @ np.diag(w ** -0.5) @ v.conj().T                    # so that the operation keeps every probability
    if MUT.get("filter"):
        root = np.eye(d)                                          # an operation that throws some outcomes away
    done = [psi @ (k @ root).T for k in kraus]
    after = sum(q @ q.conj().T for q in done)
    bits = -sum(x * math.log2(x) for x in np.linalg.eigvalsh(rho) if x > 1e-15)
    return float(np.abs(after / np.trace(after) - rho).max()), bits


def across(w):
    """J2: the bits shared by the two halves of a wave of frequency w that is smooth through a horizon"""
    x = math.exp(-2 * math.pi * w)
    n = 0.0 if MUT.get("cold") else x / (1 - x)
    return 0.0 if n == 0 else (n + 1) * math.log2(n + 1) - n * math.log2(n)


def lowest(gap, block, size=120, mass=0.05):
    """the lowest state of a chain of springs: positions' and momenta's correlations, the springs, and two blocks"""
    k = np.arange(1, size + 1) * math.pi / (size + 1)
    om = np.sqrt(mass ** 2 + 4 * np.sin(k / 2) ** 2)
    s = math.sqrt(2 / (size + 1)) * np.sin(np.outer(np.arange(1, size + 1), k))
    left = size // 2 - gap // 2 - block
    a, b = np.arange(left, left + block), np.arange(left + block + gap, left + 2 * block + gap)
    return (s / (2 * om)) @ s.T, (s * om / 2) @ s.T, (s * om ** 2) @ s.T, a, b


def negativity(x, p, a, b):
    """bits that two blocks share, by the logarithmic negativity (time turned round on the second)"""
    keep = np.concatenate([a, b])
    t = np.diag([1.0] * len(a) + [-1.0] * len(b))
    m = x[np.ix_(keep, keep)] @ t @ p[np.ix_(keep, keep)] @ t
    nu = np.sqrt(np.maximum(np.linalg.eigvals(m).real, 0))
    return float(sum(max(0.0, -math.log2(2 * v)) for v in nu if v > 0))


def quieted(gap=4, block=8):
    """J4: noise added so that no correlation is left between the blocks: is it still a state, what they share, and the
    energy it costs"""
    x, p, spring, a, b = lowest(gap, block)
    n = len(x)
    out = []
    for m in (x, p):
        u, lam, vt = np.linalg.svd(m[np.ix_(a, b)])
        add = np.zeros((n, n))
        for i, val in enumerate(lam):
            f = np.zeros(n)
            f[a], f[b] = u[:, i], -vt[i]
            add += val * np.outer(f, f)
        if MUT.get("cut"):                                        # the correlations struck out and nothing added
            add = np.zeros((n, n))
            add[np.ix_(a, b)], add[np.ix_(b, a)] = -m[np.ix_(a, b)], -m[np.ix_(a, b)].T
        out.append(add)
    x2, p2 = x + out[0], p + out[1]
    full = np.block([[x2, 0.5j * np.eye(n)], [-0.5j * np.eye(n), p2]])
    left = max(np.abs(x2[np.ix_(a, b)]).max(), np.abs(p2[np.ix_(a, b)]).max())
    cost = 0.5 * (np.trace(out[1]) + np.trace(spring @ out[0]))
    return {"state": float(np.linalg.eigvalsh(full).min()), "left": float(left), "cost": float(cost),
            "before": negativity(x, p, a, b), "after": negativity(x2, p2, a, b)}


def compute():
    far = [(1, 1), (1, 8), (4, 1), (4, 8), (4, 16)]
    pairs = {}
    for gap, block in far:
        x, p, _, a, b = lowest(gap, block)
        pairs[gap, block] = negativity(x, p, a, b)
    return {"words": words(), "here": here_only(), "across": {w: across(w) for w in (0.05, 0.5, 1.0, 2.0, 5.0)},
            "pairs": pairs, "quieted": quieted()}


def checks(o):
    r = [("J0", "read", "M's words 212, 282 and 686: %d missing" % len(o["words"]), not o["words"])]
    r.append(("J1", "computed, exact", "with %.2f bits shared, our side moves by %.0e when the partner is worked on" % (
        o["here"][1], o["here"][0]), o["here"][0] < 1e-12 and o["here"][1] > 1))
    r.append(("J2", "computed, exact", "bits shared by a wave's two halves across a horizon: %s" % ", ".join(
        "%.2g at w = %g" % (v, w) for w, v in o["across"].items()), all(v > 0 for v in o["across"].values())))
    q = o["pairs"]
    r.append(("J3", "computed", "one apart, single points share %.3g and stretches of 8 share %.3g; four apart, 1, 8 "
              "and 16 points share %.3g, %.3g and %.3g" % (q[1, 1], q[1, 8], q[4, 1], q[4, 8], q[4, 16]),
              q[1, 1] < 1e-12 and q[4, 1] < 1e-12 and 0 < q[4, 8] < q[4, 16] < q[1, 8] + 1))
    z = o["quieted"]
    r.append(("J4", "computed", "noise that cancels every correlation: still a state (least %.0e), shared %.3g bits "
              "before and %.0e after, at %.3g of energy" % (z["state"], z["before"], z["after"], z["cost"]),
              z["state"] > -1e-10 and z["left"] < 1e-12 and z["before"] > 0.01 and z["after"] < 1e-9 and z["cost"] > 0))
    return r


def selftest():
    r = checks(compute())
    for tag, status, text, ok in r:
        print("  [%s] %s (%s) %s" % ("ok" if ok else "FAIL", tag, status, text))
    n = sum(1 for x in r if x[3])
    print("selftest: %d/%d" % (n, len(r)))
    return n == len(r)


def mutants():
    """filter: an operation that throws outcomes away; cold: nothing across the horizon; cut: the correlations struck
    out with no noise added"""
    caught = 0
    for m, tag in (("filter", "J1"), ("cold", "J2"), ("cut", "J4")):
        MUT[m] = True
        bad = [x[0] for x in checks(compute()) if not x[3]]
        MUT.clear()
        caught += tag in bad
        print("  [%s] %s: %s" % ("caught" if tag in bad else "MISSED", m, ", ".join(bad)))
    print("mutants: %d/3" % caught)
    return caught == 3


if __name__ == "__main__":
    sys.exit(0 if (mutants() if "--mutants" in sys.argv else selftest()) else 1)
