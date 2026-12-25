#!/usr/bin/env python3
"""shared_sound.py -- item 731: can sound touch two positions at once, in a superposition, if light can't?

M, 731: "If light cannot touch two positions at the same time in a superposition, can sound?"
  S1 (exact) One quantum in two places at once is one shared bit, whether it is light or sound.  So being in a
     superposition isn't what stops light between us and position n.  A horizon is.
  S2 (exact) Sound as a messenger: in a medium with pull p and energy e it runs at sqrt(dp/de).  A hole's heat: 1/sqrt 3
     of light's speed.  A plane whose pull equals its energy: light's speed, for its ripples.  Nothing above it (328).
  S3 (exact; computed) Sound as a shared vibration, the ions' way: two qubits, each pushed by one vibration that both
     sit in, end fully shared, with the vibration back as it was, however warm it started (n quanta on average)
  S4 (computed) Stopped half way, a warm vibration has kept word of the two, and they share nothing or little
  S5 (exact; computed) Two vibrations of the same pitch, one for each, with no link: nothing is shared.  Alike isn't
     enough, it has to be ONE vibration (687's J9)
  S6 (exact; computed) A chain of springs with a qubit at each end: the push that makes them share is nought until the
     sound has crossed the chain.  So "at the same time" holds for the vibration as a whole, and the time to set it
     going is still the time sound takes
  S7 (exact, for each wave) The quiet bulk across a horizon.  Its own waves do lie on both sides at once: to add one
     quantum here gives the same state as to take one away there.  But whatever is done here alone (a knock), nothing
     changes there
  S8 (rerun) 687's J8: the bounce's standing state is half here and half there, at one value of the bulk's constant
Assumed: S3 to S6 the usual push of a qubit on a spring, strong and weak alike, with no loss.
Run: python3 shared_sound.py | --selftest | --mutants
"""
import math
import os
import sys

import numpy as np
import sympy as sp

sys.dont_write_bytecode = True
HERE = os.path.dirname(os.path.abspath(__file__))
X = np.array([[0, 1], [1, 0]], complex)
I2 = np.eye(2)


def conc(rho):
    y = np.array([[0, -1j], [1j, 0]]); yy = np.kron(y, y)
    w = np.sqrt(np.clip(np.sort(np.linalg.eigvals(rho @ yy @ rho.conj() @ yy).real)[::-1], 0, None))
    return max(0.0, w[0] - w[1] - w[2] - w[3])


def bits(p):
    p = np.asarray(p, float); p = p[p > 1e-15]
    return float(-(p * np.log2(p)).sum())


def one_quantum():
    """(|1,0> + |0,1>)/sqrt 2: the weights of its two parts"""
    m = np.array([[0, 1], [1, 0]]) / math.sqrt(2)
    return bits(np.linalg.svd(m, compute_uv=False) ** 2)


def speeds():
    e = sp.symbols("e", positive=True); T, s, w, k, u = sp.symbols("T s w k u", positive=True)
    heat = sp.sqrt(sp.diff(e / 3, e))                                      # p = e/3
    # ripples of a sheet of energy s and pull T: s w^2 = T k^2; T = s
    plane = sp.solve(sp.Eq(s * w ** 2, T * k ** 2), w)[0].subs(T, s) / k
    return heat, sp.simplify(plane)


def ions(nbar, turns=1.0, shared=True, cut=70):
    """H = d a'a + g (a + a')(X1 + X2) with g = d/4, in units of d; run for `turns` periods of 2 pi/d.  With shared
    False each qubit has a vibration of its own, alike in every way (done one qubit at a time)"""
    n = np.arange(cut); a = np.diag(np.sqrt(n[1:]), 1).astype(complex); x = a + a.T
    p = (nbar / (1 + nbar)) ** n / (1 + nbar) if nbar else (n == 0).astype(float); p = p / p.sum()
    t = 2 * math.pi * turns; vals = {}
    push = (2, 0, 0, -2) if shared else (1, -1)
    for s in set(push):                                                   # X1 + X2 is kept, so work at each value
        v, w = np.linalg.eigh(np.diag(n) + .25 * s * x.real); vals[s] = (w * np.exp(-1j * v * t)) @ w.T
    d = len(push); m = np.zeros((d, d), complex)
    for i in range(d):
        for j in range(d):
            m[i, j] = np.trace(vals[push[i]] @ np.diag(p) @ vals[push[j]].conj().T)
    H = np.array([[1, 1], [1, -1]]) / math.sqrt(2)
    if shared:
        amp = np.ones(4) / 2                                              # |00> along X's own directions
        rho = m * np.outer(amp, amp); h = np.kron(H, H)
        rho = h @ rho @ h.T
    else:
        one = H @ (m * np.full((2, 2), .5)) @ H.T; rho = np.kron(one, one)
    left = sum(p[k] * abs(vals[push[0]][k, k]) ** 2 for k in range(cut // 3))
    return conc(rho), left / p[:cut // 3].sum()


def chain(n=60, cutlink=False):
    """n unit masses, unit springs, a weak hold.  How far a push at one end has got to the other: the largest of the
    far end's answer up to time t, over the largest it ever has in the first crossing and a half"""
    k = np.diag(np.full(n, 2.0 + 1e-4)) - np.eye(n, k=1) - np.eye(n, k=-1); k[0, 0] = k[-1, -1] = 1 + 1e-4
    if cutlink:
        i = n // 2; k[i, i - 1] = k[i - 1, i] = 0; k[i, i] -= 1; k[i - 1, i - 1] -= 1
    v, w = np.linalg.eigh(k); om = np.sqrt(v); t = np.linspace(0, 1.5 * n, 1200)
    g = (w[0] * w[-1] / om * np.sin(np.outer(t, om))).sum(1)               # the push's answer at the far end
    phase = np.cumsum(np.cumsum(g)) * (t[1] - t[0]) ** 2           # what makes the two ends share: its double sum
    at = lambda f: float(abs(phase[: int(f / 1.5 * len(t))]).max())
    return at(.8), float(abs(phase).max())


def horizon(r=0.8, cut=40):
    """one pair of waves, here and there, in the quiet state sum tanh^n |n, n>/cosh"""
    n = np.arange(cut); q = np.diag(np.tanh(r) ** n / math.cosh(r)).astype(complex)       # q[here, there]
    a = np.diag(np.sqrt(n[1:]), 1)
    whole = math.cosh(r) * (a @ q) - math.sinh(r) * (q @ a)                                 # cosh b - sinh b'^+
    add, take = a.T @ q / math.cosh(r), q @ a.T / math.sinh(r)                             # b^+ here; b' there
    lim = slice(0, cut - 5)
    h = a + a.T; v, w = np.linalg.eigh(h); knock = (w * np.exp(1j * .9 * v)) @ w.T
    there0, there1 = q.T @ q.conj(), (knock @ q).T @ (knock @ q).conj()
    return (float(abs(whole[lim, lim]).max()), float(abs((add - take)[lim, lim]).max()),
            float(abs(there0 - there1).max()),
            float(abs(np.trace(knock @ q @ q.conj().T @ knock.conj().T @ np.diag(n)) - np.sinh(r) ** 2)))


def bounce():
    sys.path.insert(0, HERE)
    import mimic_join
    far, still = mimic_join.views()
    return far[0], far[-1], min(still), max(still)


def checks(mut=None):
    r = []; b = one_quantum(); r.append(("S1 one quantum in two places: %.6f bit" % b, abs(b - 1) < 1e-12))
    h, p = speeds(); r.append(("S2 a hole's heat %s of light's speed; a plane's ripples %s" % (h, p),
                               h == sp.sqrt(3) / 3 and p == 1))
    o = [ions(n, shared=mut != "apart") for n in (0, 1, 4)]
    r.append(("S3 at the end of one turn, for 0, 1 and 4 quanta: shared %s; the vibration as it was %s" % (
        " ".join("%.4f" % x for x, _ in o), " ".join("%.4f" % y for _, y in o)),
        all(x > .999 and y > .999 for x, y in o)))
    q = [ions(n, .5 if mut != "whole" else 1.0)[0] for n in (0, 1, 4)]
    r.append(("S4 stopped half way: shared %s" % " ".join("%.4f" % x for x in q),
              q[0] < .9 and q[1] < .2 and q[2] < .05))
    c = ions(0, shared=False)[0]; r.append(("S5 two vibrations alike, no link: shared %.0e" % c, c < 1e-9))
    a, z = chain(); a1, z1 = chain(cutlink=mut != "linked")
    r.append(("S6 the push at the far end by 0.8 of the crossing over by 1.5: %.0e; with the chain cut: %.0e" % (
        a / z, z1 / z), a / z < 1e-4 and z1 / z < 1e-12))
    w, e, k, moved = horizon()
    r.append(("S7 the whole's own wave is at rest to %.0e; one added here = one taken there to %.0e; a knock here moves "
              "what is there by %.0e (and what is here by %.2f quanta)" % (w, e, k, moved),
              w < 1e-6 and e < 1e-6 and k < 1e-12 and moved > .1))
    f0, f1, s0, s1 = bounce()
    r.append(("S8 J8: over a spread, from %.4f to %.4f there; at one constant %.4f to %.4f" % (f0, f1, s0, s1),
              f0 < .01 and f1 > .99 and abs(s0 - .5) < 1e-3 and abs(s1 - .5) < 1e-3))
    return r


def selftest():
    r = checks()
    for t, ok in r: print("  [%s] %s" % ("ok" if ok else "FAIL", t))
    print("selftest: %d/%d" % (sum(ok for _, ok in r), len(r)))
    return all(ok for _, ok in r)


def main():
    if "--mutants" in sys.argv:
        ms = [("apart", "each qubit on a vibration of its own"), ("whole", "not stopped half way after all"),
              ("linked", "the cut chain left whole")]
        n = 0
        for m, why in ms:
            bad = [t.split()[0] for t, ok in checks(m) if not ok]; n += bool(bad)
            print("mutant %s (%s) %s %s" % (m, why, "caught by" if bad else "NOT CAUGHT", ", ".join(bad)))
        print("%d/%d caught" % (n, len(ms))); sys.exit(n != len(ms))
    sys.exit(not selftest())


if __name__ == "__main__":
    main()
