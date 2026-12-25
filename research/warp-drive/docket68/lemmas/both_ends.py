#!/usr/bin/env python3
"""both_ends.py -- item 732: what ties our position and position n together in the quantum bounce (QB).

M, 732: "I think we need to look at the QB again, and the dynamics of a "bounce".  There is still something there that we
aren't yet seeing that sits at/ties both positions together in a superposition".  The page is BOTH-ENDS-732.md.

Words.  The line is z, the direction that runs along inside the hole.  Our end is the black hole's, position n's end
is the white hole's.  The middle is r = 0, where falling turns to rising.  Units: our horizon at r = 1 where a hole is
drawn; M = 3 pi mu/(8 G5) is the energy of a hole of mass length mu.
  S1 (exact) One moment of space runs from our outside down to the middle and up to position n's outside, of finite
     length inside.  On it the middle is a place.  (same_schedule.py F5 has the same with clocks.)
  S2 (exact) Light that goes straight on: in the five-dimensional shapes with light going in and light coming out, the
     light adds to our hole what it takes from theirs.  So the sum of the two masses is the same all along the line.
     Had the mass been the same on both sides of the middle, the light coming out would carry less than nothing.  The
     input: position n's clock runs along the line as ours does (same_schedule.py F1, F9).  By the white hole's other
     face it would run the other way, and the difference would be kept.  The glow is left out.
  S3 (exact) The action's pair on such a moment.  Joined at any place z1 of the line, equal masses leave 2 dM^dz1
     over: where the middle is would matter.  A fixed sum leaves nothing over, and the pair that is left is (our mass,
     the difference of the two clocks).
  S4 (exact) QB's joint of the one kind chi = -9 C/k: the mass that comes out is C less the mass that went in, on
     every state.  (QB allows any chi; then the sum is
     k^2 chi'(k)/9, one number for every k only for this kind.)  With C = 0 theirs would be less than nothing.
  S5 (computed) Waves of mass 70, 100 and 130 through the joint of C = 200.
  S6 (exact) The bulk's own gravity as the clock, with one push on the falling side and another on the rising: the
     push is only a phase, so what keeps the wave whole doesn't see it.  (The whole theorem is clock_field.py K8 and
     K9.)
  S7 (computed) At one exact value of the clock's number the wave is half here and half there at every reading; with a
     spread it goes over.
What this does not claim: that nature has such a clock; what sets the sum; anything on a README's own bits.
Run: python3 both_ends.py   |   --selftest   |   --mutants      (about 10 s; sympy, numpy)
"""
import sys

import numpy as np
import sympy as sp

R = sp.Rational


def s1(mut=False):
    r = sp.symbols("r", positive=True)
    f = 1 - 1 / r ** 2
    a = r ** 2 / (1 + r ** 2) if not mut else -r ** 2 / (1 + r ** 2)                # dv/dr along the moment, both halves
    n = sp.factor(sp.simplify(a * (2 - f * a)))                                     # ds^2/dr^2 = -f a^2 + 2 a
    num, den = sp.fraction(n)
    ok = all(c > 0 for c in sp.Poly(sp.expand(num / r ** 2), r).coeffs() if c != 0) and sp.limit(n / r ** 2, r, 0) == 3
    ok = ok and all(c > 0 for c in sp.Poly(sp.expand(den), r).coeffs() if c != 0)
    inside = sp.N(sp.Integral(sp.sqrt(n), (r, 0, 1))) if ok else None
    return ok, "ds^2/dr^2 = %s > 0 at every r; %.3f horizon lengths from our horizon to the middle" % (n, inside or 0)


def einstein(g, x):
    n = len(x); gi = g.inv()
    G = [[[sum(gi[a, d] * (sp.diff(g[d, b], x[c]) + sp.diff(g[d, c], x[b]) - sp.diff(g[b, c], x[d]))
               for d in range(n)) / 2 for c in range(n)] for b in range(n)] for a in range(n)]
    ric = sp.zeros(n)
    for b in range(n):
        for c in range(b, n):
            v = sum(sp.diff(G[a][b][c], x[a]) - sp.diff(G[a][b][a], x[c])
                    + sum(G[a][a][d] * G[d][b][c] - G[a][c][d] * G[d][b][a] for d in range(n)) for a in range(n))
            ric[b, c] = ric[c, b] = sp.simplify(v)
    s = sp.simplify(sum(gi[a, b] * ric[a, b] for a in range(n) for b in range(n)))
    return sp.simplify(ric - g * s / 2)


def s2(mut=False):
    v, r, p, q, w = x = sp.symbols("v r p q w", positive=True)
    m = sp.Function("m")(v)
    out = []
    for e in (1, -1):                                                               # +1 light going in, -1 coming out
        g = sp.zeros(5)
        g[0, 0] = -(1 - m / r ** 2); g[0, 1] = g[1, 0] = e
        g[2, 2] = r ** 2; g[3, 3] = r ** 2 * sp.sin(p) ** 2; g[4, 4] = g[3, 3] * sp.sin(q) ** 2
        E = einstein(g, x)
        ok = all(sp.simplify(E[i, j]) == 0 for i in range(5) for j in range(5) if (i, j) != (0, 0))
        out.append((ok, sp.simplify(E[0, 0] * 2 * r ** 3 / 3 / sp.diff(m, v))))
    # light of energy density rho at mark v, the same going in and coming out: m_us' = rho, m_n' = -rho
    rho = sp.symbols("rho", positive=True)
    us, them = rho / out[0][1], rho / out[1][1]
    if mut:
        them = us                                                                   # "each place keeps its mass"
    carried = them * out[1][1]                                                    # what the light out there then carries
    return out[0][0] and out[1][0] and us + them == 0 and carried == rho, \
        "light in: m' = +rho; light out: m' = -rho; so m_us + m_n doesn't change along the line"


NAMES = ["M1", "M2", "Tu", "Tn", "z1", "s"]


def wedge(a, b):
    o = {}
    for i, x in a.items():
        for j, y in b.items():
            if i != j:
                k, c = ((i, j), x * y) if NAMES.index(i) < NAMES.index(j) else ((j, i), -x * y)
                o[k] = o.get(k, 0) + c
    return {k: c for k, c in o.items() if c}


def plus(*fs):
    o = {}
    for f in fs:
        for k, c in f.items():
            o[k] = o.get(k, 0) + c
    return {k: c for k, c in o.items() if c}


def s3(mut=False):
    # Along a slice the action's pair is (M, -T'), T the outside time along it (TIE-732, T6).  Summed over a half it is
    # -dM ^ d(the time from the middle to that half's own outside, by its own clock): Tu - z1 for ours and Tn - z1 for
    # theirs.  (Kuchar's T falls along the white hole's half, and it runs backwards at a left end: the two signs cancel.)
    def form(M2):
        return plus(wedge({"M1": -1}, {"Tu": 1, "z1": -1}), wedge({k: -c for k, c in M2.items()}, {"z1": -1, "Tn": 1}))
    equal, fixed = form({"M1": 1}), form({"M1": -1})
    if mut:
        fixed = equal
    # with the sum a thing of its own, C = M1 + M2, whose clock is s: + dC ^ ds
    own = plus(wedge({"M1": -1}, {"Tu": 1, "z1": -1}), wedge({"M2": -1}, {"z1": -1, "Tn": 1}),
               wedge({"M1": 1, "M2": 1}, {"s": 1, "z1": -1}))
    ok = equal.get(("M1", "z1")) == 2 and ("M1", "z1") not in fixed and fixed == {("M1", "Tu"): -1, ("M1", "Tn"): 1}
    ok = ok and not any("z1" in k for k in own) and len(own) == 4
    return ok, "equal masses leave 2 dM^dz1; a fixed sum leaves -dM^d(Tu - Tn) and no z1"


def s4(mut=False):
    t, C = sp.symbols("tau C", positive=True); f = sp.Function("f")(t)
    J = sp.exp(-sp.I * C * t) if not mut else 1                                     # chi = -9 C/k = -C tau
    rise = lambda g: sp.I * sp.diff(g, t)                                           # mass on the rising side
    fall = lambda g: -sp.I * sp.diff(g, t)                                          # mass on the falling side
    ok = sp.simplify((rise(J * f) - J * (C * f - fall(f))).doit()) == 0
    k, xi = sp.symbols("k xi0", positive=True); chi = -9 * C / k
    ok = ok and sp.simplify((sp.diff(chi, k) - xi) * k ** 2 / 9 - (C - xi * k ** 2 / 9)) == 0
    # any other rule: the sum is k^2 chi'/9, one number for every k only if chi = -9 C/k and a constant
    X = sp.Function("X"); got = sp.dsolve(sp.Eq(k ** 2 * sp.diff(X(k), k) / 9, C), X(k)).rhs
    ok = ok and sp.simplify(sp.diff(got - chi, k)) == 0 and sp.diff(k ** 2 * sp.diff(k ** 3, k) / 9, k) != 0
    return ok, "mass out = C - mass in, on every state, for this kind of rule and no other"


def s5(mut=False):
    C, kc, sk = 200.0, 3.0, 0.02
    k = np.linspace(kc - 8 * sk, kc + 8 * sk, 20001); g = np.exp(-(k - kc) ** 2 / (4 * sk ** 2)); h = k[1] - k[0]

    def mass(ph, sign):
        a = g * np.exp(1j * ph); d = np.gradient(a, h) * sign
        return float((np.conj(a) * 1j * d * k ** 3 / 9).real.sum() / (abs(a) ** 2 * k).sum())
    res = [(mass(9 * m / k, 1), mass(9 * m / k - 9 * C / k, -1)) for m in (70.0, 100.0, 130.0)]
    want = [(70, 130), (100, 100), (130, 70)] if not mut else [(70, 70), (100, 100), (130, 130)]
    ok = all(abs(a - x) < 0.05 and abs(b - y) < 0.05 for (a, b), (x, y) in zip(res, want))
    return ok, "; ".join("%.1f in, %.1f out" % p for p in res)


def s6(mut=False):
    xi, Y, k, w, sg, s2_, s, l5 = sp.symbols("xi Y k w sigma sigma2 s G", positive=True)
    # the constraint, clear of the lapse: -(2/3) p p' - 6 w - (sigma^2/12) Y, with w = (1/16 pi G5)^2
    lam = -(8 * sp.pi * l5 * sg) ** 2 / 6                                         # the bulk's constant in the push (659)
    slots = sp.simplify((-6 + 2 * lam * Y) / (16 * sp.pi * l5) ** 2 + 6 / (16 * sp.pi * l5) ** 2 + sg ** 2 * Y / 12) == 0
    ok, size = slots, []
    for e, push in ((1, sg), (-1, s2_)):                                          # falling with ours, rising with theirs
        kk = e * k
        bad = push ** 2 * Y / 72 if not mut else sp.I * push ** 2 * Y / 72
        psi = sp.exp(sp.I * (kk * xi - 9 * w * Y / kk - w * s)
                     - sp.I * sp.integrate(9 * bad / kk, (Y, 0, Y)))
        # i d_s psi = (w-generator) psi, the generator being -(1/9) p p' - sigma^2 Y/72 with p = -i d
        gen = (1 / R(9)) * sp.diff(psi, xi, Y) - push ** 2 * Y / 72 * psi
        ok = ok and sp.simplify((sp.I * sp.diff(psi, s) - gen) / psi) == 0
        size.append(sp.simplify(psi * psi.subs(sp.I, -sp.I)))                       # is the push in the wave's size?
    ok = ok and size == [1, 1]
    return ok, "two slots; with a push of its own on each side, no push is in the wave's size"


def s7(mut=False):
    # the wave along the clock's line: a(y) for y > 0 falls here, y < 0 rises there; a = the Fourier transform of the
    # state
    t = np.linspace(-60, 60, 1201); y = np.linspace(-400, 400, 160001); h = y[1] - y[0]
    here = []
    for width in (1.0, 1e-3 if not mut else 1.0):                                   # the spread in the clock's number
        w = np.exp(-(width * y) ** 2)
        here.append([float(w[y > T].sum() / w.sum()) for T in (t[0], 0.0, t[-1])])
    ok = here[0][0] > 1 - 1e-9 and here[0][2] < 1e-9 and all(abs(x - 0.5) < 0.1 for x in here[1])
    return ok and h > 0, "with a spread the share here goes %.3f, %.3f, %.3f; with next to none %.3f, %.3f, %.3f" % (
        *here[0], *here[1])


CHECKS = [("S1", s1), ("S2", s2), ("S3", s3), ("S4", s4), ("S5", s5), ("S6", s6), ("S7", s7)]


def selftest():
    return all(fn()[0] for _, fn in CHECKS)


def main():
    if "--mutants" in sys.argv:
        got = [(n, not fn(True)[0]) for n, fn in CHECKS]
        for n, c in got:
            print(n, "caught" if c else "NOT CAUGHT")
        print("mutants: %d of %d caught" % (sum(c for _, c in got), len(got)))
        return 0 if all(c for _, c in got) else 1
    bad = 0
    for n, fn in CHECKS:
        ok, note = fn()
        bad += not ok
        print("%-3s %s  %s" % (n, "ok " if ok else "BAD", note))
    print("%s: %d of %d" % ("selftest" if "--selftest" in sys.argv else "checks", len(CHECKS) - bad, len(CHECKS)))
    return 1 if bad else 0


if __name__ == "__main__":
    sys.exit(main())
