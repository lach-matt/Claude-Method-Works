#!/usr/bin/env python3
"""RR46 check 2: the template of eq:vlasov-template (lem:vlasov-radial-wave (c)), 82-vlasov.md
lines 1843-1896.

Builds the symmetric form X on R^4 from its definition, evaluates it on the Euclidean frame
(e_theta, e1, e2, xhat) of the proof, and checks: X(xhat, .) = 0, the frame is diagonalising, the
three entries are the printed ones, they sum to 0 and their squares to 2, the axis values
(-1, 2, -1)/sqrt3 and (-1, -1, 2)/sqrt3, e_theta <= -1/sqrt3 for |z| <= 1, invariance under the
two reflections, and the limit of X at an axis point is the same from every direction (continuity
of the template at the axis, as the text requires).  Tools: sympy (exact), mpmath (sampling).
Run: python3 c2_template.py
"""
import sys
import sympy as sp
import mpmath as mp

fails = []


def ok(name, cond):
    print(("PASS " if cond else "FAIL ") + name)
    if not cond:
        fails.append(name)


x1, x2, x3, x4 = sp.symbols('x1 x2 x3 x4', real=True)
X = sp.Matrix([x1, x2, x3, x4])
r2 = x1**2 + x2**2 + x3**2 + x4**2
r = sp.sqrt(r2)
rho1 = sp.sqrt(x1**2 + x2**2)
rho2 = sp.sqrt(x3**2 + x4**2)
z = (x1**2 + x2**2 - x3**2 - x4**2)/r2


def hh(y):
    return sp.sin(sp.pi*y/3)/y


xhat = X/r
Pperp = sp.eye(4) - xhat*xhat.T
w1 = sp.Matrix([-x2, x1, 0, 0])   # x1 dx2 - x2 dx1 as a covector
w2 = sp.Matrix([0, 0, -x4, x3])   # x3 dx4 - x4 dx3
Xm = (-(2/sp.sqrt(3))*sp.cos(sp.pi*z/3)*Pperp
      + 4*hh(1 + z)*(w1*w1.T)/r2 + 4*hh(1 - z)*(w2*w2.T)/r2)

e1 = sp.Matrix([-x2, x1, 0, 0])/rho1
e2 = sp.Matrix([0, 0, -x4, x3])/rho2
eth = sp.Matrix([-x1*rho2/rho1, -x2*rho2/rho1, x3*rho1/rho2, x4*rho1/rho2])/r
frame = [eth, e1, e2, xhat]
ok("frame is Euclidean orthonormal",
   all(sp.simplify((frame[i].T*frame[j])[0] - (1 if i == j else 0)) == 0 for i in range(4) for j in range(4)))
ok("e_theta is tangent to the sphere (e_theta . x = 0 at sample points)",
   all(abs(sp.N((eth.T*X)[0].subs({x1: a, x2: b, x3: c_, x4: d_}), 30)) < 1e-25
       for a, b, c_, d_ in ((1, 2, 3, 4), (-2, 1, sp.Rational(1, 3), 5), (7, -1, -2, sp.Rational(3, 2)))))

cz = sp.cos(sp.pi*z/3)
sz = sp.sin(sp.pi*z/3)
ent = {}
ent['th'] = -(2/sp.sqrt(3))*cz
ent['1'] = (1/sp.sqrt(3))*cz + sz
ent['2'] = (1/sp.sqrt(3))*cz - sz
M = sp.Matrix(4, 4, lambda i, j: (frame[i].T*Xm*frame[j])[0])

# numerical evaluation at random points off the axes (exact simplification of the trig of z is slow)
mp.mp.dps = 30
import random
random.seed(46)
maxerr = 0
for _ in range(40):
    vals = {x1: sp.Rational(random.randint(-90, 90), 37), x2: sp.Rational(random.randint(-90, 90), 41),
            x3: sp.Rational(random.randint(-90, 90), 43), x4: sp.Rational(random.randint(-90, 90), 47)}
    if vals[x1] == 0 and vals[x2] == 0 or vals[x3] == 0 and vals[x4] == 0:
        continue
    Mn = M.subs(vals).evalf(30)
    target = sp.diag(ent['th'].subs(vals), ent['1'].subs(vals), ent['2'].subs(vals), 0).evalf(30)
    maxerr = max(maxerr, max(abs(v) for v in (Mn - target)))
print("   max deviation of frame matrix from diag(e_th, e_1, e_2, 0):", maxerr)
ok("X is diag(e_th, e_1, e_2) in the frame with X(xhat,.)=0, printed entries", maxerr < 1e-25)

Z = sp.symbols('Z', real=True)
c = sp.cos(sp.pi*Z/3)
s_ = sp.sin(sp.pi*Z/3)
eth_Z = -(2/sp.sqrt(3))*c
e1_Z = eth_Z + 2*sp.sin(sp.pi*(1 + Z)/3)
e2_Z = eth_Z + 2*sp.sin(sp.pi*(1 - Z)/3)
ok("e_1 = c/sqrt3 + s", sp.simplify(sp.expand_trig(e1_Z - (c/sp.sqrt(3) + s_))) == 0)
ok("e_2 = c/sqrt3 - s", sp.simplify(sp.expand_trig(e2_Z - (c/sp.sqrt(3) - s_))) == 0)
ok("sum = 0", sp.simplify(sp.expand_trig(eth_Z + e1_Z + e2_Z)) == 0)
ok("sum of squares = 2", sp.simplify(sp.expand_trig(eth_Z**2 + e1_Z**2 + e2_Z**2) - 2) == 0)
ok("axis 2 (z=1): (-1, 2, -1)/sqrt3",
   [sp.nsimplify(sp.simplify(v.subs(Z, 1))) for v in (eth_Z, e1_Z, e2_Z)] ==
   [sp.nsimplify(-1/sp.sqrt(3)), sp.nsimplify(2/sp.sqrt(3)), sp.nsimplify(-1/sp.sqrt(3))])
ok("axis 1 (z=-1): (-1, -1, 2)/sqrt3",
   [sp.nsimplify(sp.simplify(v.subs(Z, -1))) for v in (eth_Z, e1_Z, e2_Z)] ==
   [sp.nsimplify(-1/sp.sqrt(3)), sp.nsimplify(-1/sp.sqrt(3)), sp.nsimplify(2/sp.sqrt(3))])
ok("e_theta <= -1/sqrt3 on |z| <= 1 (cos(pi z/3) >= 1/2)",
   all(mp.cos(mp.pi*t/3) >= mp.mpf(1)/2 - mp.mpf('1e-25') for t in mp.linspace(-1, 1, 401)))
ok("h(y) = sin(pi y/3)/y -> pi/3 at 0", sp.limit(hh(Z), Z, 0) == sp.pi/3)

# reflections x2 -> -x2 and x4 -> -x4 : R^T X(Rx) R = X(x)
for name, R in (("x2 -> -x2", sp.diag(1, -1, 1, 1)), ("x4 -> -x4", sp.diag(1, 1, 1, -1))):
    vals = {x1: sp.Rational(7, 5), x2: sp.Rational(-3, 4), x3: sp.Rational(2, 3), x4: sp.Rational(5, 7)}
    Rx = R*sp.Matrix([vals[x1], vals[x2], vals[x3], vals[x4]])
    sub2 = {x1: Rx[0], x2: Rx[1], x3: Rx[2], x4: Rx[3]}
    lhs = (R.T*Xm.subs(sub2)*R).evalf(30)
    rhs = Xm.subs(vals).evalf(30)
    ok("invariance under " + name, max(abs(v) for v in (lhs - rhs)) < 1e-25)

# continuity at an axis-2 point (x3 = x4 = 0): limit along different directions agrees
fX = sp.lambdify((x1, x2, x3, x4), Xm, 'mpmath')
lims = []
for ang in ('0.3', '1', '2.5'):
    eps = mp.mpf('1e-10')
    A_ = mp.mpf(ang)
    lims.append(mp.matrix(fX(mp.mpf('1.5'), mp.mpf('0.5'), eps*mp.cos(A_), eps*mp.sin(A_))))
spread = max(max(abs(v) for v in (lims[0] - L)) for L in lims[1:])
print("   spread of X near the axis over approach directions:", spread)
ok("X continuous at axis 2 (direction-independent limit)", spread < 1e-6)

print("\nfailures:", fails if fails else "none")
sys.exit(1 if fails else 0)
