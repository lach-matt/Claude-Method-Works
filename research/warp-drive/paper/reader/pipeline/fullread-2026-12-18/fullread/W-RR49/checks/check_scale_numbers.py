"""Exact checks of the numbers the repair of RR49-M1 uses (sympy + fractions, no floats).

(1) The support of the q_A Borel sum at scale eta lies in {(u+dc)(v+dc) > 9 dc^2/16}, i.e. off {tau0 <= tau0'},
    exactly when eta <= dc/8 = delta_e; negative control eta = dc/8 + dc/1000.
(2) tau_init < tau_0' (dc^2/4 < 9 dc^2/16).
(3) B_A cap N = K_A union the generator segments of length 2 eta from K_A cap S_c, for the repaired B_A, on a
    discrete model with three angles; negative control: with K_A cap S_c empty there are no segments; and the
    corner box is the only part of B_A that is off N and off the two edge strips.
"""
from fractions import Fraction as Fr
import sympy as sp

ok = True
def check(name, cond):
    global ok
    print(('OK   ' if cond else 'FAIL ') + name); ok &= bool(cond)

# (1)
t = sp.symbols('t', positive=True)   # eta = t*dc, scale dc = 1 (the inequality is homogeneous of degree 2)
corner = sp.expand((1 - 2*t)**2 - sp.Rational(9, 16))      # u = v = -2 eta, the corner box's worst point
edge = sp.expand((1 - 2*t)*1 - sp.Rational(9, 16))         # |u| <= 2 eta, v >= 0 (or the mirror)
check('corner-box minimum factors as (1/4-2t)(7/4-2t)', sp.simplify(corner - (sp.Rational(1,4)-2*t)*(sp.Rational(7,4)-2*t)) == 0)
sol = sp.solve_univariate_inequality(corner >= 0, t, relational=False).intersect(sp.Interval(0, sp.Rational(1, 2)))
check('corner minimum >= 9/16 on [0,1/2] exactly for t <= 1/8: ' + str(sol), sol == sp.Interval(0, sp.Rational(1, 8)))
check('edge-strip minimum >= 9/16 for t <= 7/32 (so not binding)',
      sp.solve_univariate_inequality(edge >= 0, t, relational=False).intersect(sp.Interval(0, 1)) == sp.Interval(0, sp.Rational(7, 32)))
check('equality only at t = 1/8, where the cut-off chi(x/eps) vanishes at |x| = 2 eps', corner.subs(t, sp.Rational(1, 8)) == 0)
for tv in [Fr(1, 8), Fr(1, 16), Fr(1, 64)]:
    check(f'eta = {tv} dc: (1-2t)^2 >= 9/16', (1 - 2*tv)**2 >= Fr(9, 16))
tv = Fr(1, 8) + Fr(1, 1000)
check(f'NEGATIVE CONTROL eta = {tv} dc > delta_e: (1-2t)^2 < 9/16 (support would reach tau0 <= tau0\')',
      (1 - 2*tv)**2 < Fr(9, 16))

# (2)
check('tau_init < tau_0\': 1/4 < 9/16', Fr(1, 4) < Fr(9, 16))

# (3)
eta = Fr(1, 4)
K = {  # angle -> (set on N_o as v-interval list, set on N_i as u-interval list)
    0: ([(Fr(0), Fr(1, 8))], [(Fr(0), Fr(1, 8))]),   # meets the corner; 2 eta = 1/2 reaches beyond it
    1: ([(Fr(1), Fr(2))], []),                        # N_o only, away from the corner
    2: ([], [(Fr(1, 4), Fr(1))]),                     # N_i only, away from the corner
}
def inK(u, v, w):
    o, i = K[w]
    if u == 0 and v >= 0 and any(a <= v <= b for a, b in o): return True
    if v == 0 and u >= 0 and any(a <= u <= b for a, b in i): return True
    return False
def inB(u, v, w, e=eta, box=True):
    s1 = abs(u) <= 2*e and v >= 0 and inK(0, v, w)
    s2 = u >= 0 and abs(v) <= 2*e and inK(u, 0, w)
    s3 = box and abs(u) <= 2*e and abs(v) <= 2*e and inK(0, 0, w)
    return s1 or s2 or s3
grid = [Fr(k, 8) for k in range(-24, 25)]
def BcapN(**kw):
    S = set()
    for w in K:
        for x in grid:
            if x >= 0:
                if inB(0, x, w, **kw): S.add(('o', x, w))
                if inB(x, 0, w, **kw): S.add(('i', x, w))
    return S
expect = set()
for w in K:
    for x in grid:
        if x >= 0:
            if inK(0, x, w): expect.add(('o', x, w))
            if inK(x, 0, w): expect.add(('i', x, w))
            if inK(0, 0, w) and x <= 2*eta: expect.add(('o', x, w)); expect.add(('i', x, w))
Kset = {p for p in expect if inK(*(((0, p[1]) if p[0] == 'o' else (p[1], 0)) + (p[2],)))}
check('B_A cap N = K_A + segments of length 2 eta from K_A cap S_c (model)', BcapN() == expect)
check('the segments are not in K_A (B_A cap N strictly contains K_A when K_A meets S_c)', expect > Kset)
check('the corner box adds nothing on N (it is what makes the support claim true off N)', BcapN(box=False) == BcapN())
K0 = K[0]; K[0] = ([(Fr(1, 4), Fr(1, 2))], [(Fr(1, 4), Fr(1, 2))])
check('NEGATIVE CONTROL: K_A cap S_c empty -> B_A cap N = K_A, no segments',
      all(inK(*(((0, p[1]) if p[0] == 'o' else (p[1], 0)) + (p[2],))) for p in BcapN()))
K[0] = K0
offN = [(u, v) for u in grid for v in grid if u < 0 and v < 0 and inB(u, v, 0)]
check('corner box points with u, v < 0 occur only for the angle whose corner is in K_A',
      len(offN) > 0 and not any(inB(u, v, w) for w in (1, 2) for u in grid for v in grid if u < 0 and v < 0))
print('ALL OK' if ok else 'SOME CHECK FAILED')
raise SystemExit(0 if ok else 1)
