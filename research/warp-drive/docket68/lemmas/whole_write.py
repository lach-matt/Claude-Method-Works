#!/usr/bin/env python3
"""whole_write.py -- item 702: does the README stay whole through a long write?

i3_free.py F6 found that a hole of N bits which is paired with its own glow can't hold a README of N bits by itself
once the write has lasted one life of the hole.  The write with light alone lasts 2.4 to 3.2 lives (write_massless).
Here the same count is made for M's own case (100, 140, 689): what falls in is shared with position n beforehand.

The parties: the hole (N quantum bits), the glow, and position n's share.  Each carrier that falls in is one half of a
shared pair, and the README's bit is written on it by turning it or not.  The hole stirs what it holds, and shines out
one for each that falls in.

  W1 (computed, exact) If the hole and every carrier are shared with position n, the hole and the glow together are in
     the state of no knowledge, whatever the README says and however the hole stirs.  So the glow tells nothing of the
     README, and the hole and the glow are not paired at all.  For any length of the write.  Proof: position n's share
     is the other half of everything, so tracing it out leaves 1/D; a README bit and a stirring are unitary and leave
     1/D as it is; and a part of 1/D is the same again.
  W2 (computed, random states) What the hole and position n's share hold together is the whole README but for a small
     part of a bit, and in either alone there is nothing.  What goes missing with each carrier that shines out falls
     three- to fivefold for each bit the hole is larger, and only adds up with the length.  For a body's hole that is
     nothing at any length (deduced: it goes as carriers x 2^(README - 2 x hole), and a README fills its hole).
  W3 (computed) A hole that began shared with nothing brings all but about one bit over, at every size and length tried.
  W4 (computed, the control) Carriers shared with nobody: the hole alone holds nothing after one life (i3_free F6).

ASSUMED.  That what falls in is shared with position n: M's ruling, and the named step of rows B7 and I1.  That the hole
stirs.  WHAT THIS IS NOT: a way to read anything out, or to find who holds a share.  It counts where the README is.
numpy.  python3 whole_write.py [--selftest | --mutants]
"""
import math
import os
import sys

os.environ.setdefault("OMP_NUM_THREADS", "2")
os.environ.setdefault("OPENBLAS_NUM_THREADS", "2")
import numpy as np  # noqa: E402

MUT = {}


def haar(d, rng):
    if MUT.get("nostir"):                                             # the mutant: a hole that does not stir
        return np.eye(d)
    q, r = np.linalg.qr((rng.normal(size=(d, d)) + 1j * rng.normal(size=(d, d))) / math.sqrt(2))
    return q * (np.diag(r) / np.abs(np.diag(r)))


def entropy(m):
    """bits, of the part whose index is the rows of the amplitude matrix m (by the smaller of its two squares)"""
    w = np.linalg.eigvalsh(m.conj().T @ m if m.shape[0] > m.shape[1] else m @ m.conj().T)
    w = w[w > 1e-14] / w.sum()
    return float(-(w * np.log2(w)).sum())


def write(n, lives, seed, hole="shared", carriers="shared", kmax=3):
    """States of (hole, glow, position n) for every README of k bits, spread over the write.
    Kept as arrays psi[h, g, p].  The same stirring for each README."""
    k = min(n, kmax)
    steps = max(1, int(round(lives * n)))
    marks = [int(i * steps / k) for i in range(k)] if steps >= k else list(range(steps))
    out = []
    for r in range(2 ** k):
        rng = np.random.default_rng(seed)
        d = 2 ** n
        if hole == "shared":
            psi = np.eye(d, dtype=complex).reshape(d, 1, d) / math.sqrt(d)
        else:
            psi = np.zeros((d, 1, 1), dtype=complex); psi[0, 0, 0] = 1
        for t in range(steps):
            bit = (r >> marks.index(t)) & 1 if t in marks else 0
            h, g, p = psi.shape
            if carriers == "shared":                                  # (|00> + |11>)/sqrt2, our half turned by the bit
                new = np.zeros((h, 2, g, p, 2), dtype=complex)
                for a in (0, 1):
                    new[:, a ^ bit, :, :, a] = psi / math.sqrt(2)
                psi = new.reshape(2 * h, g, 2 * p)
            else:                                                     # a plain carrier in the state |bit>
                new = np.zeros((h, 2, g, p), dtype=complex)
                new[:, bit] = psi
                psi = new.reshape(2 * h, g, p)
            u = haar(2 * h, rng)
            psi = np.tensordot(u, psi, axes=(1, 0))
            hh, gg, pp = psi.shape                                    # one goes out
            psi = psi.reshape(hh // 2, 2, gg, pp).reshape(hh // 2, 2 * gg, pp)
        out.append(psi)
    return k, out


def held(states, part):
    """Holevo's figure: what the part (string of h, g, p) can tell of the README, in bits, all READMEs alike likely"""
    axes = {"h": 0, "g": 1, "p": 2}
    keep = [axes[c] for c in part]; rest = [a for a in range(3) if a not in keep]
    ms = [np.transpose(psi, keep + rest).reshape(int(np.prod([psi.shape[a] for a in keep])), -1) for psi in states]
    return entropy(np.concatenate(ms, axis=1) / math.sqrt(len(ms))) - sum(entropy(m) for m in ms) / len(ms)


def pairing(psi):
    """how much the hole and the glow are paired: S(h) + S(g) - S(hg)"""
    h, g, p = psi.shape
    sh = entropy(psi.reshape(h, -1)); sg = entropy(np.transpose(psi, (1, 0, 2)).reshape(g, -1))
    return sh + sg - entropy(psi.reshape(h * g, p))


def compute():
    o = {"full": [], "empty": [], "plain": []}
    kind = "plain" if MUT.get("unshared") else "shared"               # the mutant: carriers shared with nobody
    for n, lives in ((2, 1), (2, 2), (2, 4), (3, 1), (3, 2), (4, 1)):
        k, st = write(n, lives, 702 + n, "shared", kind)
        o["full"].append((n, lives, k, held(st, "hp"), held(st, "h"), held(st, "p"), held(st, "g"),
                          max(pairing(p) for p in st[:2])))
    for n, lives in ((2, 4), (3, 1), (3, 2), (4, 1)):
        k, st = write(n, lives, 722 + n, "none", kind)
        o["empty"].append((n, lives, k, held(st, "hp"), held(st, "g")))
    for n, lives in ((2, 4), (3, 1), (3, 2), (4, 1)):
        k, st = write(n, lives, 742 + n, "none", "plain")
        o["plain"].append((n, lives, k, held(st, "h"), held(st, "g")))
    o["fall"] = []
    for n, lives in ((2, 1), (2, 3), (3, 1), (3, 2), (4, 1)):     # missing, README of two bits, 4 stirrings
        miss = [2 - held(write(n, lives, 760 + 10 * n + j, "shared", kind, 2)[1], "hp") for j in range(4)]
        o["fall"].append((n, lives, sum(miss) / len(miss)))
    return o


def checks(o):
    f, e, p = o["full"], o["empty"], o["plain"]
    line = lambda rows, i: ", ".join("%d bits %d lives %.2f of %d" % (r[0], r[1], r[i], r[2]) for r in rows)
    fall = {(n, L): v for n, L, v in o["fall"]}
    return [
        ("W1", "computed, exact", "all shared: the glow tells %.0e bits at most, and is paired with the hole by %.0e"
         % (max(abs(r[6]) for r in f), max(abs(r[7]) for r in f)),
         max(abs(r[6]) for r in f) < 1e-9 and max(abs(r[7]) for r in f) < 1e-9),
        ("W2a", "computed", "the hole with position n's share holds " + line(f, 3),
         all(r[3] > 0.7 * r[2] for r in f) and all(abs(r[4]) < 1e-9 and abs(r[5]) < 1e-9 for r in f)),
        ("W2b", "computed", "missing of a README of two bits: " + ", ".join(
            "%d bits %d lives %.3f" % (n, L, v) for (n, L), v in fall.items()),
         all(2.5 < (fall[n, 1] / n) / (fall[n + 1, 1] / (n + 1)) < 7 for n in (2, 3)) and fall[3, 2] < 2.6 * fall[3, 1]
         and fall[2, 3] < 3.6 * fall[2, 1]),
        ("W3", "computed", "a hole that began with nothing: " + line(e, 3), all(r[2] - r[3] < 1.3 for r in e)),
        ("W4", "computed", "carriers shared with nobody, the hole alone: " + line(p, 3),
         all(r[3] < 0.06 * r[2] for r in p if r[1] >= 2) and all(r[3] < 0.3 * r[2] for r in p)),
    ]


def main(quiet=False):
    r = checks(compute())
    if not quiet:
        for k, l, t, ok in r:
            print("  [%s] %s (%s) %s" % ("ok" if ok else "FAIL", k, l, t))
        print("selftest: %d/%d" % (sum(x[3] for x in r), len(r)))
    return all(x[3] for x in r)


def selftest():
    return main(True)


if __name__ == "__main__":
    if "--mutants" in sys.argv:
        got = 0
        for m in ("unshared", "nostir"):
            MUT.clear(); MUT[m] = True
            bad = not main(True)
            got += bad
            print("mutant %-9s %s" % (m, "caught" if bad else "MISSED"))
        MUT.clear()
        print("%d/2 caught" % got); sys.exit(0 if got == 2 else 1)
    sys.exit(0 if main() else 1)
