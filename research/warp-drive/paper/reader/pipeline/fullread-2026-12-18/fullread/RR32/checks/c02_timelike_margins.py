"""RR32 check 02: numerical margins of lem:s27-below, lem:iii-k-6-1, lem:iii-k-6-2 and the band c'.

Chapter 46-s27-nonlinear.md lines 912-945 (s27-below), 975-1003 (iii-k-6-1), 1037-1053 (iii-k-6-2),
1164-1170 (band).  Exact rationals (fractions) and a randomised check of the Neumann-series bound.
Run: python3 c02_timelike_margins.py
"""
from fractions import Fraction as Fr
import random
import numpy as np  # orientation only (random matrices); the bounds asserted are exact below

l = Fr(1, 2)

# ---- lem:s27-below (iii), on Y: rho <= 2/C_g <= 1/16 (C_g >= 32)
rho_max = Fr(2, 32)
assert rho_max == Fr(1, 16)
x_max = Fr(1, 4)            # rho^(1/2) <= 1/4
assert x_max**2 == rho_max
A_min = 1 - (1 + l)*x_max   # A = 1 - (1+l) rho^l
assert A_min == Fr(5, 8)
B_max = l*rho_max*x_max     # B = l rho^(l+1)
assert B_max == Fr(1, 128)
assert A_min - B_max >= Fr(1, 2)          # -B(A-B) <= -B/2
# perturbation: 3 C1 eps rho^(l+1) = 6 C1 eps B ; eps <= 1/(24 C1) gives <= B/4
assert -Fr(1, 2) + 6*Fr(1, 24) == -Fr(1, 4)
# basis values: rho A^2 <= rho, 2AB <= rho^(3/2) <= rho, rho^-1 B^2 = rho^2/4 <= rho
print("s27-below: rho<=1/16, A in [5/8,1], B<=1/128, A-B>=1/2, -1/2+6/24=-1/4 : OK")
# r = t*/rho >= C_g/4 for t* >= 1/2
print("s27-below: r >= (1/2)/(2/C_g) = C_g/4 : OK" if Fr(1, 2)/Fr(2, 1) == Fr(1, 4) else "FAIL")

# (ii): for t* >= 1/2, |g(V,V)-gbar(V,V)| <= C2 r^-2 (t*+r)^2 <= (t*^2 + 2 t* r)/2 once r>=8C2, r^2>=8C2
random.seed(1)
for _ in range(20000):
    C2 = Fr(random.randint(1, 400), random.randint(1, 40))
    r = max(8*C2, Fr(int((8*C2) ** 0.5) + 1)) * Fr(random.randint(100, 400), 100)
    ts = Fr(1, 2) + Fr(random.randint(0, 10**6), random.randint(1, 1000))
    lhs = C2*(ts + r)**2/r**2
    rhs = (ts**2 + 2*ts*r)/2
    assert lhs <= rhs, (C2, r, ts)
print("s27-below (ii): C2 r^-2 (t*+r)^2 <= (t*^2+2t*r)/2 on 20000 random exact cases : OK")

# ---- lem:iii-k-6-1 (a)
# x <= 1/(37 C T1) <= 1/37 ; A >= 1 - (3/2)(1/37) = 1 - 3/74 >= 1/2
assert (1 + l)*Fr(1, 37) == Fr(3, 74) and 1 - Fr(3, 74) >= Fr(1, 2)
# B' = B + 1/r in [1/r, 5 rho/2]: B <= rho/2, 1/r <= 2 rho
assert Fr(1, 2) + 2 == Fr(5, 2)
# rho A^2 + 2 A B' + rho^-1 B'^2 <= rho + 5 rho + 25/4 rho = 49/4 rho
assert 1 + 5 + Fr(25, 4) == Fr(49, 4)
# 25/4 + 49/4 C <= 37/2 C for C >= 1
for C in [Fr(1), Fr(3, 2), Fr(10)]:
    assert Fr(25, 4) + Fr(49, 4)*C <= Fr(37, 2)*C
# -1 + 37/2 C T1 x <= -1 + 1/2 when x <= 1/(37 C T1)
assert -1 + Fr(37, 2)*Fr(1, 37) == -Fr(1, 2)
print("iii-k-6-1 (a): 3/74, 5/2, 49/4, 37/2, -1/2 margins : OK")

# exact check of the full chain g^-1(alpha,alpha) bound at random points (x = rho^(1/2) rational)
for _ in range(5000):
    C = Fr(random.randint(10, 400), 10)
    T1 = Fr(random.randint(10, 400), 10) + 1
    xmax = 1/(37*C*T1)
    x = xmax*Fr(random.randint(1, 1000), 1000)      # x = rho^(1/2)
    rho = x*x
    ts = Fr(1, 2) + (T1 - Fr(1, 2))*Fr(random.randint(1, 999), 1000)
    r = ts/rho
    A = 1 - (1 + l)*x
    B = l*x*rho
    Bp = B + 1/r
    val = -2*A*Bp + Bp**2 + C*x*(rho*A**2 + 2*A*Bp + Bp**2/rho)
    assert val <= -1/(2*r), (C, T1, x, ts)
print("iii-k-6-1 (a): -2AB' + B'^2 + Cx(...) <= -1/(2r) on 5000 random exact points : OK")

# ---- lem:iii-k-6-2 (a): eps = 1/20, row sums of eta^-1 delta <= 5 eps = 1/4
eps = Fr(1, 20)
q = 5*eps
assert q == Fr(1, 4)
assert q/(1 - q) == Fr(1, 3)
assert -1 + Fr(1, 3) == -Fr(2, 3)
assert (1 + q)/(1 - q) == Fr(5, 3) and Fr(5, 3) <= 4
print("iii-k-6-2: 5eps=1/4, sum=1/3, g^-1(dt,dt)<=-2/3, |V^x|^2<=(5/3)(V^t)^2 : OK")
# randomised (floating point, orientation): symmetric delta with |entries|<=1/20
eta = np.diag([-1.0, 1, 1, 1, 1])
worst_tt = -10.0
worst_ratio = 0.0
worst_dr = 0.0
rng = np.random.default_rng(0)
for _ in range(20000):
    d = rng.uniform(-0.05, 0.05, (5, 5))
    d = (d + d.T)/2
    d = np.clip(d, -0.05, 0.05)
    g = eta + d
    gi = np.linalg.inv(g)
    worst_tt = max(worst_tt, gi[0, 0])
    xh = rng.normal(size=4); xh /= np.linalg.norm(xh)
    drv = np.concatenate([[0.0], xh])
    worst_dr = max(worst_dr, abs(drv @ gi @ drv), abs(np.array([1.0, 0, 0, 0, 0]) @ gi @ drv))
    # causal vectors: sample null cone of g via eigen-decomposition
    w, Vv = np.linalg.eigh(g)
    for _k in range(5):
        c = rng.normal(size=5)
        Vc = Vv @ c
        if Vc @ g @ Vc <= 0:
            worst_ratio = max(worst_ratio, np.linalg.norm(Vc[1:])/abs(Vc[0]))
print("iii-k-6-2 random (orientation): max g^-1(dt,dt) = %.4f (<= -2/3), max |V^x|/|V^t| = %.4f (<= 2),"
      " max |g^-1(dt|dr,dr)| = %.4f (<= 2)" % (worst_tt, worst_ratio, worst_dr))
assert worst_tt <= -2/3 and worst_ratio <= 2 and worst_dr <= 2

# ---- band c' (L1168): -2/3 + 4c' + 2c'^2 < 0 for c' <= 1/16
cp = Fr(1, 16)
assert -Fr(2, 3) + 4*cp + 2*cp**2 < 0
# On O = {|t_IVP| < 2c'r}: 2c' <= 1/8 ; 2c' R6 <= 1/2 for c' <= 1/(4R6)
assert 2*cp == Fr(1, 8)
# (5/4) c' r(p) <= (5/3) c' r(phi(p)) when r(phi(p)) >= (3/4) r(p); and 5/3 < 2
assert Fr(5, 4)/Fr(3, 4) == Fr(5, 3) and Fr(5, 3) < 2
print("band c': -2/3+4c'+2c'^2 = %s < 0 at c'=1/16; 2c'=1/8; (5/4)/(3/4)=5/3<2 : OK" % (-Fr(2, 3) + 4*cp + 2*cp**2))
