"""Exact Chebyshev machinery of lem:tl5-chebyshev, lem:tl5-rounding and lem:tl5-centre (integers only)."""
import numpy as np
from fractions import Fraction
from math import factorial

N = (24, 30, 15)

def dmat(n):
    """The map (eq:tl5-cheb-derivative) on R^(n+1) as an integer matrix: c'_i = (2/(1+delta_i0)) sum_{i'>i, i'-i odd} i' c_i'."""
    D = np.zeros((n + 1, n + 1), dtype=object)
    for i in range(n + 1):
        for ip in range(i + 1, n + 1):
            if (ip - i) % 2 == 1:
                D[i, ip] = (1 if i == 0 else 2) * ip
    return D

DM = [dmat(n) for n in N]

def ones_vec(n, a):
    """1^(a)_n: (1,...,1) with the map applied a times."""
    v = np.array([1] * (n + 1), dtype=object)
    D = dmat(n)
    for _ in range(a):
        v = D.dot(v)
    return v

def theta(n, a):
    return int(sum(ones_vec(n, a)))

def gfact(g):
    return factorial(g[0]) * factorial(g[1]) * factorial(g[2])

def multi_indices(lo, hi):
    """|gamma| from lo to hi; within an order (g1, g2) decreasing lexicographically."""
    out = []
    for s in range(lo, hi + 1):
        for g1 in range(s, -1, -1):
            for g2 in range(s - g1, -1, -1):
                out.append((g1, g2, s - g1 - g2))
    return out

def deriv(C, axis):
    """Apply the map along one axis of an integer array (object dtype)."""
    D = DM[axis]
    return np.moveaxis(np.tensordot(D, np.moveaxis(C, axis, 0), axes=(1, 0)), 0, axis)

def all_derivs(C, maxorder):
    """Dict gamma -> integer array C^(gamma) (unnormalised derivative coefficients) for |gamma| <= maxorder."""
    out = {(0, 0, 0): C}
    for s in range(1, maxorder + 1):
        for g in multi_indices(s, s):
            # derive from a predecessor
            for d in range(3):
                if g[d] > 0:
                    pg = list(g); pg[d] -= 1; pg = tuple(pg)
                    out[g] = deriv(out[pg], d)
                    break
    return out

def round_up_4(fr):
    """Round a positive Fraction upward to four significant digits; return (mantissa_int, exponent) with value m*10^(e-3)."""
    assert fr > 0
    e = 0
    while fr >= 10 ** (e + 1): e += 1
    while fr < Fraction(10) ** e: e -= 1
    scale = Fraction(10) ** (e - 3)
    q = fr / scale
    m = q.numerator // q.denominator
    if m * q.denominator != q.numerator: m += 1
    if m == 10000: m = 1000; e += 1
    return m, e
