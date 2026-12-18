#!/usr/bin/env python3
"""RR17 check c4: exact arithmetic of eq tf-lambda / tf-lambda-point and the bound 41/64 (prop tf-gauge-explicit).

Exact rationals (fractions); monotonicity of Λ_tf on the box by sympy. Runs in a second.
"""
from fractions import Fraction as F
import sympy as sp

OK = True


def check(name, cond):
    global OK
    print(("ok   " if cond else "FAIL ") + name)
    OK = OK and bool(cond)


def Lam(g, e):
    return (1 + 2 * g * g) * (4 * e * e / (2 - e) ** 2 + 8 * g * g * e * e)


g = e = F(1, 100)
check("1 + 2γ^2 = 5001/5000", 1 + 2 * g * g == F(5001, 5000))
check("4e^2(2-e)^-2 = 4/39601", 4 * e * e / (2 - e) ** 2 == F(4, 39601))
check("8γ^2e^2 = 1/12500000", 8 * g * g * e * e == F(1, 12500000))
check("sum = 50039601/495012500000", F(4, 39601) + F(1, 12500000) == F(50039601, 495012500000))
check("Λ_tf(1/100,1/100) = 250248044601/2475062500000000", Lam(g, e) == F(250248044601, 2475062500000000))
check("2475062500000000·1.0111e-4 = 24750625·10111 = 250253569375",
      F(2475062500000000) * F(10111, 10 ** 8) == 24750625 * 10111 == 250253569375)
check("Λ_tf(1/100,1/100) < 1.0111e-4", Lam(g, e) < F(10111, 10 ** 8))
check("z at (1/100,1/100) <= 1/2", 4 * e * g * g <= F(1, 2))
# the box 0 <= e <= 1/2, 0 < γ <= 1/4
check("Λ_tf(1/4, 1/2) = (9/8)(4/9 + 1/8) = 41/64", Lam(F(1, 4), F(1, 2)) == F(9, 8) * (F(4, 9) + F(1, 8)) == F(41, 64))
check("z(1/4,1/2) = 1/8", 4 * F(1, 2) * F(1, 4) ** 2 == F(1, 8))
G, E = sp.symbols('gamma e', nonnegative=True)
L = (1 + 2 * G**2) * (4 * E**2 / (2 - E)**2 + 8 * G**2 * E**2)
dE = sp.simplify(sp.diff(4 * E**2 / (2 - E)**2, E) - 16 * E / (2 - E)**3)
check("d/de 4e^2(2-e)^-2 = 16e(2-e)^-3", dE == 0)
# each factor is non-negative and non-decreasing in γ and e on the box, so the maximum is at the corner
check("∂Λ/∂γ >= 0 and ∂Λ/∂e >= 0 on the box (sample grid, exact)",
      all(sp.diff(L, G).subs({G: F(i, 40), E: F(j, 40)}) >= 0 and sp.diff(L, E).subs({G: F(i, 40), E: F(j, 40)}) >= 0
          for i in range(0, 11) for j in range(0, 21)))
print("ALL OK" if OK else "SOME CHECKS FAILED")
