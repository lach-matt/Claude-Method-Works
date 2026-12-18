from fractions import Fraction as Fr
import math, sympy as sp
e = Fr(1,102400)
h1 = Fr(1, 2*10**10)
for l in range(130,136):
    K = l*(l+2)
    D = lambda h: h*h*K*K - 24*e*K + 20*h*K + 4
    hm = (math.sqrt(96 - 0.007 + 24*float(e)*K) - 10)/K
    hp = (math.sqrt(96 + 0.0011 + 24*float(e)*K) - 10)/K
    print(l, K, float(D(h1)), float(D(Fr(1,10**6))), '%.6e %.6e' % (hm, hp))
# majorant bounds on J=[2.1,2.95], x in [0, 0.018495]
i, x = sp.symbols('iota x')
R1e = 5*i**3 - 9*i**2*x + i*x**2 - 20*i**2 + 15*i*x - x**2 + 5*i - 3*x + 30
R10 = -5*i**4 + 8*i**3*x - 3*i**2*x**2 + 33*i**3 - 32*i**2*x + 6*i*x**2 - 71*i**2 + 33*i*x - 2*x**2 + 45*i + x + 10
R2e = 6*i**4 - 2*i**3*x - 19*i**3 + 4*i**2*x + 6*i**2 - i*x + 21*i - x - 10
R20 = -4*i**5 + 3*i**4*x + 25*i**4 - 12*i**3*x - 49*i**3 + 12*i**2*x + 21*i**2 + 21*i - 3*x - 6
R3e = i*(i-2)*(i-1)**2*(i+1)
R30 = R3e*(3-i)
import numpy as np
def mx(f):
    F = sp.lambdify((i,x), f, 'numpy')
    I = np.linspace(2.1, 2.95, 4001); X = np.linspace(0, 0.018495, 201)
    A, B = np.meshgrid(I, X)
    return float(np.max(np.abs(F(A,B))))
for name, f in [('R1e',R1e),('R10',R10),('R2e',R2e),('R20',R20),('R3e',R3e),('R30',R30)]:
    print(name, mx(f))
