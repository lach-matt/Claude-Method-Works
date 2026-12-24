#!/usr/bin/env python3
"""still_whole.py -- item 685: the bulk only appears still, and its stillness is the whole, a superposition.

M, 685, of 684's finding that two universes that each keep their own gravity cannot sit in one still bulk: "correct. It
only appears still because we already determined that in an 8D bulk matter is motion. So the stillness is the viewing of
the bulk as whole where it can only exist as a superposition".

The bulk is everything (212), so no clock stands outside it, and its state obeys H|W> = 0: seen whole, it is still.

  S1 (computed, exact) If that state were one plain product, clock times the rest, then H|W> = 0 would make each factor
     a state of one energy, and nothing would move.  So with any motion inside it, it has to be a superposition.  It has
     exactly as many terms as the motion has different energies (S2), and the entanglement is the entropy of those
     energies' weights.
  S3 (computed, exact) Leave the clock out, as a view of the whole must, and the rest is the average of its state over
     all times: every moment at once, as a statistical mixture.  212: "everything everywhere all at once"; 230: "the
     statistical possibility of all matter".
  S4 (computed, exact) Matter at rest is itself two opposite motions laid on one another.  For anything massless in 8D
     between walls the mean motion is nothing and the mean square of it is the rest mass (635).  For matter that the
     heavy field holds to our plane the first still holds and the second does not: the held state has motion and no rest
     mass.  [Item 686: 1 to 9 percent of it is the Higgs's; most is motion in our own directions.]  For a wave running
     round a closed direction neither does.
  S5 (computed, exact, for universes that are flat or expanding and alike everywhere; READ 0808.3233 for closed ones of
     any shape) 684's finding does not need the bulk to be still.  A universe holds its own gravity when the bulk beside
     it shrinks as one leaves it.  Light that leaves ours shrinks from the start, and null energy lets it only shrink
     more.  To reach a universe that holds its own it would have to arrive growing.  So it shrinks to nothing first: a
     horizon, or an end of the bulk, always lies between, in a bulk that moves as in one that is still.  (It
     asks that each universe grow more slowly than its bulk shrinks, its h below the bulk's own rate: true of ours by
     far, and not of one in its first instants if it began inside a hole of the bulk.)  Only a step
     where null energy fails gets round it, and our corridor has one, the quantum bounce.  Control: universes with a
     negative offset, which fall back, are not held to this (Karch and Randall's two planes; f_slab F2).  In a still
     bulk even those share one gravity: it has one wave of gravity with no mass, the even one, and no second (AGENT).
  S6 (computed, exact) The superposition can join them all the same.  Pairs of like states, one in each, give a whole
     that is still under H1 - H2; each side alone is a warm mixture; nothing done on one side shows on the other; and
     no horizon is in it.
  S7 (estimate) How much can be shared so with no hole: a ball of light one metre across can hold 1e51 bits or so before
     it is a hole, and a body's README is 1.1e29.
  S8 (computed, exact) The record's own bounce is of this kind.  At one exact value of the bulk's constant its state
     does not change with its clock at all.  The fall and the bounce are there only in a superposition of values.

AGENT: a check in this session that had not seen these results proved S1, S3, S5 and S6 for itself, with the conditions
given above, and added S4's second half.  "Moves" means: its state, read against the clock, changes by more than a phase.
Only the whole is a superposition.  A part of it, by itself, is a mixture.

WHAT THIS IS NOT.  H|W> = 0 is general relativity's constraint for a whole with nothing outside it.  A bulk with an edge
at infinity would have an energy there, and then the whole could move.  S6 shows that a state can join two universes.
It does not show that ours joins us to position n.

python3 still_whole.py [--selftest | --mutants]
"""
import math
import os
import sys

import numpy as np
from scipy.special import hyp1f1

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import ell_leak as el  # noqa: E402

MUT = {}
HB, C, G, KB = 1.054571817e-34, 2.99792458e8, 6.67430e-11, 1.380649e-23
WORDS = ("It only appears still because we already determined that in an 8D bulk matter is motion",
         "the stillness is the viewing of the bulk as whole where it can only exist as a superposition")
BODY = 1.088e29


def whole(energies, weights, n=24):
    """S1, S2: a clock that reads 0..n-1 (energies minus the rest's, as H|W> = 0 asks) and a rest with these whole-number
    energies; the state whose rest, read at clock time t, is the moving one"""
    energies, weights = np.array(energies), np.array(weights, float)
    amp = np.sqrt(weights / weights.sum())
    t = 2 * np.pi * np.arange(n) / n
    if MUT.get("product"):                                         # one plain product in place of the matched terms
        w = np.outer(np.exp(-1j * energies[0] * t), amp) / math.sqrt(n)
    else:
        w = np.exp(-1j * np.outer(t, energies)) * amp / math.sqrt(n)
    f = np.exp(1j * np.outer(np.arange(n), t))                     # the clock's energy, as minus what turns with t
    freq = np.fft.fftfreq(n, 1 / n)
    hc = (np.conj(f.T) * freq) @ f / n
    hw = hc.T @ w + w * energies
    s = np.linalg.svd(w, compute_uv=False) ** 2
    s = s[s > 1e-12]
    rest = w.conj().T @ w                                          # the rest, with the clock left out
    mean = sum(np.outer(x.conj(), x) for x in np.exp(-1j * np.outer(t, energies)) * amp) / n
    p = amp ** 2
    moves = abs(np.vdot(amp, np.exp(-1j * energies * 1.0) * amp)) < 1 - 1e-9
    return {"still": float(np.abs(hw).max()), "terms": len(s), "energies": int((p > 1e-12).sum()), "moves": bool(moves),
            "tangle": float(-(s * np.log2(s)).sum()), "spread": float(-(p * np.log2(p)).sum()),
            "average": float(np.abs(rest - mean).max()), "mixed": float(np.trace(rest @ rest).real)}


def product(tries=2000):
    """S1: the other way about.  Random energies and random products: (H_c - a)x = 0 and (H_s + a)y = 0 have to hold, or
    H(x y) is not nothing.  Returns the least |H(xy)| met among products in which either part moves"""
    rng, least = np.random.default_rng(685), 9.0
    for _ in range(tries):
        a, b = rng.integers(-3, 4, 4).astype(float), rng.integers(-3, 4, 4).astype(float)
        x, y = (v / np.linalg.norm(v) for v in (rng.normal(size=4), rng.normal(size=4)))
        spread = max(np.ptp(a[abs(x) > 1e-3]), np.ptp(b[abs(y) > 1e-3]))
        if spread > 0:
            h = np.outer(a * x, y) + np.outer(x, b * y)
            # |H(xy)|^2 = var(a) + var(b) + (mean a + mean b)^2, which is nothing only when nothing moves
            va, vb = (np.sum(p * p * q * q) - np.sum(p * p * q) ** 2 for p, q in ((x, a), (y, b)))
            assert abs(np.sum(h * h) - va - vb - (np.sum(x * x * a) + np.sum(y * y * b)) ** 2) < 1e-9
            least = min(least, math.sqrt(np.sum(h * h)))
    return least


def rest(m=3.0, n=20001):
    """S4: between walls the standing wave cos(m y), its mean motion and the mean square of it; and a running wave"""
    y = np.linspace(0, math.pi, n)

    def mean(f):
        d = np.gradient(f, y, edge_order=2)
        dd = np.gradient(d, y, edge_order=2)
        norm = np.trapezoid(abs(f) ** 2, y)
        return (np.trapezoid(np.conj(f) * -1j * d, y) / norm).real, (np.trapezoid(np.conj(f) * -dd, y) / norm).real
    return mean(np.cos(m * y).astype(complex)), mean(np.exp(1j * m * y))


def held(power=1.0):
    """S4: the state that a wall of the heavy field's kind holds, sech^power(y): its mean motion, the mean square of it,
    and its rest mass squared, from (d + W)(-d + W) with W = power tanh y"""
    y = np.linspace(-20, 20, 40001)
    f = np.cosh(y) ** -power
    d = np.gradient(f, y, edge_order=2)
    dd = np.gradient(d, y, edge_order=2)
    w, norm = power * np.tanh(y), np.trapezoid(f * f, y)
    return (float(np.trapezoid(f * d, y) / norm), float(np.trapezoid(-f * dd, y) / norm),
            float(np.trapezoid(f * (-dd + (w * w - power / np.cosh(y) ** 2) * f), y) / norm))


def crossing(tries=4000):
    """S5: theta' = -theta^2/3 - R along light that leaves a universe that holds its own gravity (theta < 0), R what the
    bulk holds, any amount at each step and never below nothing while null energy is kept.  How many ever arrive
    growing (theta > 0), as the other universe asks; the mutant lets null energy fail"""
    rng, grown = np.random.default_rng(684), 0
    for _ in range(tries):
        th, step = -rng.uniform(0.01, 2), 0.01
        size = rng.uniform(0, 3)
        for r in rng.exponential(size, 400) * (-1 if MUT.get("null_fails") else 1):
            th += -step * (th * th / 3 + r)
            if th > 0 or th < -60:
                break
        grown += th > 0
    return grown


def leaving():
    """S5: how fast light that leaves a universe with its own gravity grows as it goes, h - sqrt(1 + h^2) in 1/l, and
    how fast light that reaches one is growing, h + sqrt(1 + h^2), for any expansion or contraction h"""
    h = np.concatenate([-np.geomspace(1e-9, 1e3, 200), [0], np.geomspace(1e-9, 1e3, 200)])
    return float((h - np.sqrt(1 + h * h)).max()), float((h + np.sqrt(1 + h * h)).min())


def fallback(far=2.0):
    """S5's control: the size cosh y of a bulk between two universes with a negative offset, which null energy allows
    (its second derivative may be up to 1/size): it shrinks as one leaves the first and grows as one nears the other"""
    y = np.linspace(-far, far, 2001)
    a = np.log(np.cosh(y))
    d, dd = np.tanh(y), 1 / np.cosh(y) ** 2
    return bool(d[0] < 0 < d[-1]), float((dd - np.exp(-2 * a)).max())   # A'' - 1/size^2, at most 0 with null energy


def pairs(warm=0.7, n=40):
    """S6: sum_k c_k |k>|k> with c_k^2 as e^(-warm k): what H1 - H2 does to it; each side's own state against a warm one;
    what a knock on side 1 does to side 2; the bits they share"""
    p = np.exp(-warm * np.arange(n))
    p /= p.sum()
    c, k = np.sqrt(p), np.arange(n)
    w = np.diag(c)
    still, moves = np.abs((k[:, None] - k[None]) * w).max(), np.abs((k[:, None] + k[None]) * w - 2 * (p @ k) * w).max()
    q, _ = np.linalg.qr(np.random.default_rng(1).normal(size=(n, n)) + 1j * np.random.default_rng(2).normal(size=(n, n)))
    after = q @ w
    other = after.T @ after.conj()
    return float(still), float(moves), float(np.abs(other - np.diag(p)).max()), float(-(p * np.log2(p)).sum())


def shared(r=0.5):
    """S7: bits in a ball of light of radius r with half the energy that would make it a hole, and the radius a body's
    README needs: S = (4/3)(a V)^(1/4) E^(3/4)/k"""
    a = math.pi ** 2 * KB ** 4 / (15 * HB ** 3 * C ** 3)

    def bits(x):
        e = 0.5 * x * C ** 4 / (2 * G)
        return 4 / 3 * (a * 4 / 3 * math.pi * x ** 3) ** 0.25 * e ** 0.75 / KB / math.log(2)
    return bits(r), r * (BODY / bits(r)) ** (2 / 3)


def bounce():
    """S8: bounce_qm's Q3 states.  At one constant L the state is e^(i L T) times (fall in + come out), so its square
    does not change with T.  And Q5's mean size, 1F1(-1/4, 1/2, -(s T)^2), against the spread s of L, at T = 5"""
    t, y = np.linspace(0, 9, 50), np.linspace(0.3, 6, 80)
    k, lam = 2.0, -1.3
    space = np.exp(3j / k * (lam * y * y / 2 - 3 * y)) + np.exp(-3j / k * (lam * y * y / 2 - 3 * y))
    one = abs(np.exp(1j * lam * t)[:, None] * space) ** 2
    return float(np.ptp(one, axis=0).max()), [float(hyp1f1(-0.25, 0.5, -(s * 5.0) ** 2)) for s in (0.0, 0.01, 0.1, 1.0)]


def compute():
    text = " ".join(el._item(685).split())
    return {"words": all(w in text for w in WORDS), "one": whole([3], [1]), "two": whole([0, 3], [1, 1]),
            "many": whole([-4, -1, 0, 2, 5], [5, 1, 3, 2, 4]), "product": product(), "rest": rest(), "held": held(),
            "crossing": crossing(),
            "leaving": leaving(), "fallback": fallback(), "pairs": pairs(), "shared": shared(), "bounce": bounce()}


def checks(o):
    r = [("S0", "read", "M's words 685", o["words"])]
    a, b, m = o["one"], o["two"], o["many"]
    r.append(("S1", "computed, exact", "with H|W> = 0 (%.0e, %.0e): a rest that does not move is %d term, one "
              "that moves is %d or %d; no product in which anything moves has it (least %.2g in 2000)" % (
                  b["still"], m["still"], a["terms"], b["terms"], m["terms"], o["product"]),
              max(a["still"], b["still"], m["still"]) < 1e-9 and not a["moves"] and a["terms"] == 1 and b["moves"]
              and m["moves"] and b["terms"] > 1 and m["terms"] > 1 and o["product"] > 0.01))
    r.append(("S2", "computed, exact", "as many terms as energies, %d for %d and %d for %d, and the entanglement is the "
              "entropy of their weights, %.4f and %.4f bits" % (b["terms"], b["energies"], m["terms"], m["energies"],
                                                                m["tangle"], m["spread"]),
              all(x["terms"] == x["energies"] and abs(x["tangle"] - x["spread"]) < 1e-9 for x in (a, b, m))))
    r.append(("S3", "computed, exact", "with the clock left out the rest is the average over all times, to %.0e, a "
              "mixture" % m["average"], m["average"] < 1e-12 and m["mixed"] < 0.9))
    (p, q), (p2, q2) = o["rest"]
    r.append(("S4", "computed, exact", "at rest between walls: mean motion %.0e, mean square %.3f for m^2 = 9; running "
              "round: mean %.3f; held by a wall: mean %.0e, mean square %.3f, mass %.0e" % ((p, q, p2) + o["held"]),
              abs(p) < 1e-6 and abs(q - 9) < 1e-2 and abs(p2 - 3) < 1e-2 and abs(o["held"][0]) < 1e-6
              and o["held"][1] > 0.1 and abs(o["held"][2]) < 1e-4))
    out, there = o["leaving"]
    r.append(("S5", "computed, exact", "light that leaves a universe that holds its own gravity shrinks however fast "
              "it expands (at most %.0e), one that reaches it grows (at least %.0e); light that kept null energy got "
              "from the first to the second in %d of 4000 tries; control, a negative offset: %s, null energy kept" % (
                  out, there, o["crossing"], "it crosses" if o["fallback"][0] else "it does not"),
              out < 0 < there and o["crossing"] == 0 and o["fallback"][0] and o["fallback"][1] < 1e-12))
    still, moves, other, bits = o["pairs"]
    r.append(("S6", "computed, exact", "pairs: still under H1 - H2 (%.0e), not under H1 + H2 (%.2g); a knock on one "
              "side shows on the other by %.0e; %.2f bits shared" % (still, moves, other, bits),
              still < 1e-12 and moves > 0.1 and other < 1e-12 and bits > 1))
    r.append(("S7", "estimate", "a ball of light 1 m across holds %.0e bits with no hole; a body's README needs one of "
              "%.0e m" % o["shared"], o["shared"][0] > 1e50 and o["shared"][1] < 1e-14))
    one, size = o["bounce"]
    r.append(("S8", "computed, exact", "at one value of the bulk's constant the bounce's state changes by %.0e; its "
              "mean size at T = 5 over the least, for a spread of 0, 0.01, 0.1 and 1: %s" % (
                  one, ", ".join("%.4f" % x for x in size)),
              one < 1e-12 and size[0] == 1 and all(x < y for x, y in zip(size, size[1:]))))
    return r


def selftest():
    r = checks(compute())
    for tag, status, text, ok in r:
        print("  [%s] %s (%s) %s" % ("ok" if ok else "FAIL", tag, status, text))
    n = sum(1 for x in r if x[3])
    print("selftest: %d/%d" % (n, len(r)))
    return n == len(r)


def mutants():
    """a plain product in place of the superposition; and a bulk in which null energy fails"""
    caught = 0
    for m in ("product", "null_fails"):
        MUT[m] = True
        bad = [x[0] for x in checks(compute()) if not x[3]]
        MUT.clear()
        caught += bool(bad)
        print("  [%s] %s: %s" % ("caught" if bad else "MISSED", m, ", ".join(bad)))
    print("mutants: %d/2" % caught)
    return caught == 2


if __name__ == "__main__":
    sys.exit(0 if (mutants() if "--mutants" in sys.argv else selftest()) else 1)
