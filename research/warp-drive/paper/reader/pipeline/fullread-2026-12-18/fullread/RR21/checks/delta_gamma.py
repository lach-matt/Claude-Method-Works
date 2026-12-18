"""RR21 check: the list of nonzero components of delta Gamma in the proof of lem s15-low (lines 994-998).

h = e^{-i sigma t}((2a dt dr + b dr^2) S + 2 r c S_i dr dz^i), S = cos chi in S_1 (k = sqrt 3),
S_i = -D_i S / k, on five-dimensional Tangherlini in the static chart (t, r, chi, theta, phi).
Every component of delta Gamma^a_bc is computed and compared with the printed list (zero where none is printed).
Also the identity delta Gamma^a_{a mu} = 1/2 d_mu tr h.  Run: python3 delta_gamma.py
"""
import os
import sys
import sympy as sp
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from tangherlini import t, r, chi, th, ph, m0, sigma, x, f, g, gi, dGamma, sym2  # noqa: E402

I = sp.I
a, b, c = [sp.Function(n)(r) for n in 'abc']
E = sp.exp(-I * sigma * t)
k = sp.sqrt(3)
S = sp.cos(chi)
gam = sp.diag(1, sp.sin(chi)**2, sp.sin(chi)**2 * sp.sin(th)**2)   # round metric on S^3 in (chi, th, ph)
Sl = [sp.sin(chi) / k, 0, 0]                                       # S_i = -D_i S / k
Su = [sp.simplify(sum((gam.inv())[i, j] * Sl[j] for j in range(3))) for i in range(3)]
h = sym2(5, {(0, 1): a * S * E, (1, 1): b * S * E, (1, 2): r * c * Sl[0] * E})
dG = dGamma(h)
ap, bp, cp = sp.diff(a, r), sp.diff(b, r), sp.diff(c, r)
T, Rr = 0, 1
ang = [2, 3, 4]
claim = {}
claim[(T, T, T)] = (m0 / r**3) * a * S
claim[(T, Rr, Rr)] = -(2 * ap + I * sigma * b + 2 * m0 * a / (r**3 * f)) * S / (2 * f)
claim[(Rr, T, T)] = -f * (I * sigma * a + m0 * f * b / r**3) * S
claim[(Rr, T, Rr)] = -(I * sigma * f * b / 2 + m0 * a / r**3) * S
claim[(Rr, Rr, Rr)] = (f * bp / 2 + m0 * b / r**3) * S
for ii, A in enumerate(ang):
    claim[(T, Rr, A)] = (k * a - I * sigma * r * c) * Sl[ii] / (2 * f)
    claim[(Rr, T, A)] = -(f / 2) * (k * a + I * sigma * r * c) * Sl[ii]
    claim[(Rr, Rr, A)] = -f * (k * b / 2 + c) * Sl[ii]
    claim[(A, T, T)] = -(m0 * f * c / r**4) * Su[ii]
    claim[(A, T, Rr)] = (k * a - I * sigma * r * c) * Su[ii] / (2 * r**2)
    claim[(A, Rr, Rr)] = (cp / r + c / (r**2 * f) + k * b / (2 * r**2)) * Su[ii]
    for jj, B in enumerate(ang):
        claim[(T, A, B)] = -r * a * S * gam[ii, jj]
        claim[(Rr, A, B)] = r * f * (f * b + k * c / 3) * S * gam[ii, jj]
        for kk, Cc in enumerate(ang):
            claim[(A, B, Cc)] = f * c * gam[jj, kk] * Su[ii]
bad = []
for aa in range(5):
    for bb in range(5):
        for cc in range(bb, 5):
            got = sp.simplify(dG[aa][bb][cc] / E)
            want = claim.get((aa, bb, cc), claim.get((aa, cc, bb), 0))
            diff = sp.simplify(got - want)
            if diff != 0:
                bad.append(((aa, bb, cc), got, want))
for item in bad:
    print('MISMATCH', item)
assert not bad
print('PASS: every component of delta Gamma for h of lem s15-low (b) agrees with the printed list'
      ' (all unprinted components vanish)')
trh = sum(gi[p, q] * h[p, q] for p in range(5) for q in range(5))
for mu in range(5):
    assert sp.simplify(sum(dG[al][al][mu] for al in range(5)) - sp.diff(trh, x[mu]) / 2) == 0
print('PASS: delta Gamma^a_{a mu} = 1/2 d_mu tr h')
# (a): S = 1, c = 0
h0 = sym2(5, {(0, 1): a * E, (1, 1): b * E})
dG0 = dGamma(h0)
bad = []
for aa in range(5):
    for bb in range(5):
        for cc in range(bb, 5):
            want = claim.get((aa, bb, cc), claim.get((aa, cc, bb), 0))
            want = sp.sympify(want).subs({c: 0}).subs(sp.cos(chi), 1)
            if aa in ang or (bb in ang and cc not in ang) or (cc in ang and bb not in ang):
                want = 0     # terms in S_i and S^i dropped
            diff = sp.simplify(dG0[aa][bb][cc] / E - want)
            if diff != 0:
                bad.append(((aa, bb, cc), diff))
for item in bad:
    print('MISMATCH (a)', item)
assert not bad
print('PASS: for h of lem s15-low (a) the list with S = 1, c = 0 and the S_i, S^i terms dropped is right')
