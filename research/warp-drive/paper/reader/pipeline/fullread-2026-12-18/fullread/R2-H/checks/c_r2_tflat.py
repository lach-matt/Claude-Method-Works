#!/usr/bin/env python3
"""R2-H check for RR14-m1 (exact rationals, stdlib only).

The time function of lem:ii-c-3-2, extended by lem:ii-e-1-2 (iv) to {t_* >= 1/2} with the gluing constant
C >= 4(r'_0 + 1), is on {r <= C t_*/2}  t_flat = C'(t_* + R(r)),  C' = (1 - C^(-l))/(1 + C),
with R a smooth maximum of r and r'_0 (R = r'_0 for r <= r'_0 - 1, R = r for r >= r'_0 + 1, 0 <= R' <= 1), and on
{r >= r'_0 + 1} t_flat = t_* F(t_*/r) with C' <= F <= 1, a bound in rho = t_*/r alone (proof of (b)), which does not
see t_*. So the only t_*-dependent part of (b) is the first branch, tested here.

Any admissible R satisfies  max(r, r'_0) <= R(r) <= Rup(r) := r'_0 (r <= r'_0 - 1), min(r, r'_0) + 1 (|r - r'_0| < 1),
r (r >= r'_0 + 1); the test uses Rup, the worst case for the upper bound, and Rlo = max(r, r'_0) for the lower.
C' is made exact by taking l = 1/2 and C a perfect square; for other l the larger 1/(1 + C) is used (a stronger test).

Tests:
 T1  C' t_* <= t_flat <= t_* on {1/2 <= t_* < 1, r^# <= r <= C t_*/2} for C = 4(r'_0 + 1) and larger, many r'_0.
 T2  the two regions {r <= C t_*/2} and {r >= r'_0 + 1} cover {t_* >= 1/2} when C >= 4(r'_0 + 1).
 C1  control: with the lemma's own threshold C slightly above 2(r'_0 + 1), at t_* = 1/2 the regions leave a gap,
     so the formulae do not define t_flat there (why (iv) takes C >= 4(r'_0 + 1)).
 C2  control: the upper bound does fail for small t_* (t_* = 1/100), so T1 can fail.
Usage: python3 c_r2_tflat.py   (exit 0 iff all pass)
"""
from fractions import Fraction as Fr

def Rup(r, r0):
    if r <= r0 - 1: return r0
    if r >= r0 + 1: return r
    return min(r, r0) + 1

def Rlo(r, r0):
    return max(r, r0)

def Cp_bounds(C, l):
    # exact for l = 1/2 and C a perfect square; otherwise (0, 1/(1+C)] bracket (upper bound used)
    if l == Fr(1, 2):
        s = int(round(float(C) ** 0.5))
        if Fr(s * s) == C:
            v = (1 - Fr(1, s)) / (1 + C)
            return v, v
    return Fr(0), Fr(1) / (1 + C)

ok = True
def check(name, cond):
    global ok
    print(('PASS ' if cond else 'FAIL ') + name)
    ok = ok and bool(cond)

ts = [Fr(1, 2), Fr(51, 100), Fr(3, 5), Fr(3, 4), Fr(7, 8) - Fr(1, 1000), Fr(99, 100)]
cases = 0; bad = []
for r0 in [Fr(3), Fr(8), Fr(15), Fr(24), Fr(5, 2), Fr(40), Fr(100)]:
    for mult in [4, 5, 8]:
        C = mult * (r0 + 1)
        if mult == 4 and r0 in (3, 8, 15, 24):
            pass                                  # C = 16, 36, 64, 100: perfect squares, exact C' at l = 1/2
        for l in [Fr(1, 2), Fr(1, 4), Fr(1, 10)]:
            lo, hi = Cp_bounds(C, l)
            for t in ts:
                rmax = C * t / 2
                rs = [Fr(1, 10) + (rmax - Fr(1, 10)) * Fr(k, 400) for k in range(401)]
                rs += [r0 - 1, r0 - Fr(1, 2), r0, r0 + Fr(1, 2), r0 + 1]
                for r in rs:
                    if not (Fr(1, 10) <= r <= rmax): continue
                    cases += 1
                    upper = hi * (t + Rup(r, r0))
                    lower = lo * (t + Rlo(r, r0))
                    if not (upper <= t and lower >= lo * t):
                        bad.append((r0, C, l, t, r))
check('T1: C\'t_* <= t_flat <= t_* on {1/2 <= t_* < 1, r <= C t_*/2}, C >= 4(r\'_0+1) (%d cases, %d bad)'
      % (cases, len(bad)), not bad)

cover = all(C * Fr(1, 2) / 2 >= r0 + 1 for r0 in [Fr(1), Fr(3), Fr(10), Fr(100)] for C in [4 * (r0 + 1), 6 * (r0 + 1)])
check('T2: {r <= C t_*/2} and {r >= r\'_0 + 1} overlap for t_* >= 1/2 when C >= 4(r\'_0 + 1)', cover)

gaps = [(r0, C) for r0 in [Fr(1), Fr(3), Fr(10)] for C in [2 * (r0 + 1) + Fr(1, 1000)] if C * Fr(1, 2) / 2 < r0 + 1]
check('C1: with C just above 2(r\'_0 + 1) the regions leave a gap at t_* = 1/2 (%d of 3)' % len(gaps), len(gaps) == 3)

t = Fr(1, 100); r0 = Fr(3); C = 16
lo, hi = Cp_bounds(Fr(C), Fr(1, 2))
check('C2: control, t_flat <= t_* fails at t_* = 1/100, r = r\'_0 - 1 (C\'(t_* + r\'_0) = %s > t_*)'
      % float(lo * (t + r0)), lo * (t + r0) > t)

print('ALL PASS' if ok else 'SOME FAIL')
raise SystemExit(0 if ok else 1)
