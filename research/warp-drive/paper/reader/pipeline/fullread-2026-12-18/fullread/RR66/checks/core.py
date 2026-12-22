"""Exact (integer / rational) parts of the rules of Chapter 57, implemented from the text.

- the Chebyshev derivative map (eq:tl5-cheb-derivative), applied to the printed integers z (scale 10^-18)
- Theta_n^(a) and the vectors 1^(a)_n (lem:tl5-rounding and the paragraph before lem:tl5-centre)
- Lambda^F_gamma = (sum |C~^(F,gamma)| + eps0 Theta_gamma)/gamma!, rounded upward to four significant digits
- J^F_gamma(c) = [F~_gamma(c) - r_gamma(c), F~_gamma(c) + r_gamma(c)] at a dyadic point c (exact Fractions)
"""
import math, os, pickle
from fractions import Fraction
import numpy as np
import parse

FIELDS = parse.FIELDS
NS = (24, 30, 15)
EPS0 = Fraction(5, 10 ** 19)
SCALE = Fraction(1, 10 ** 18)
HERE = os.path.dirname(os.path.abspath(__file__))


def multi(order):
    """Multi-indices of the given order, (g1, g2) decreasing lexicographically."""
    out = []
    for g1 in range(order, -1, -1):
        for g2 in range(order - g1, -1, -1):
            out.append((g1, g2, order - g1 - g2))
    return out


def multis(lo, hi):
    return [g for o in range(lo, hi + 1) for g in multi(o)]


def fact(g):
    return math.factorial(g[0]) * math.factorial(g[1]) * math.factorial(g[2])


def dmap(arr, axis):
    """Apply c'_i = (2/(1+delta_i0)) sum_{i'>i, i'-i odd} i' c_i' along axis (exact, object ints)."""
    a = np.moveaxis(arr, axis, 0)
    n = a.shape[0] - 1
    d = np.empty((n + 3,) + a.shape[1:], dtype=object)
    d[...] = 0
    for i in range(n, 0, -1):
        d[i - 1] = d[i + 1] + 2 * i * a[i]
    out = d[:n + 1].copy()
    for idx in np.ndindex(out[0].shape):
        v = out[(0,) + idx]
        assert v % 2 == 0
        out[(0,) + idx] = v // 2
    return np.moveaxis(out, 0, axis)


def dmap1(vec):
    n = len(vec) - 1
    d = [0] * (n + 3)
    for i in range(n, 0, -1):
        d[i - 1] = d[i + 1] + 2 * i * vec[i]
    assert d[0] % 2 == 0
    d[0] //= 2
    return d[:n + 1]


def ones(n, a):
    v = [1] * (n + 1)
    for _ in range(a):
        v = dmap1(v)
    return v


def theta(n, a):
    return sum(ones(n, a))


def theta_formula(n, a):
    s = Fraction(0)
    for i in range(n + 1):
        p = Fraction(1)
        for r in range(a):
            p *= Fraction(i * i - r * r, 2 * r + 1)
        s += p
    return s


def deriv_arrays(z, maxorder):
    """{gamma: integer array C^(gamma) in units of 10^-18} for |gamma| <= maxorder."""
    base = np.empty((25, 31, 16), dtype=object)
    for i in range(25):
        for j in range(31):
            for k in range(16):
                base[i, j, k] = z[i][j][k]
    out = {(0, 0, 0): base}
    for g in multis(1, maxorder):
        # derive from a predecessor
        for d in range(3):
            if g[d] > 0:
                prev = list(g)
                prev[d] -= 1
                prev = tuple(prev)
                if prev in out:
                    out[g] = dmap(out[prev], d)
                    break
    return out


def round_up_sig(x, sig):
    """Smallest number with `sig` significant decimal digits >= x > 0, as (mantissa_int, exponent)."""
    assert x > 0
    e = math.floor(math.log10(x)) if x.numerator and True else 0
    # fix e exactly
    while Fraction(10) ** e > x:
        e -= 1
    while Fraction(10) ** (e + 1) <= x:
        e += 1
    q = Fraction(10) ** (e - sig + 1)
    m = math.ceil(x / q)
    if m == 10 ** sig:
        m = 10 ** (sig - 1)
        e += 1
        q = Fraction(10) ** (e - sig + 1)
    return Fraction(m) * q


def cheb_T(x, n):
    T = [Fraction(1), x]
    for _ in range(2, n + 1):
        T.append(2 * x * T[-1] - T[-2])
    return T[:n + 1]


def load(maxorder=7):
    """Derivative arrays for both kinds and all fields (cached)."""
    fn = os.path.join(HERE, 'cache_deriv%d.pkl' % maxorder)
    if os.path.exists(fn):
        return pickle.load(open(fn, 'rb'))
    z = parse.coeffs()
    out = {}
    for kind in (1, 2):
        for F in FIELDS:
            out[(kind, F)] = deriv_arrays(z[kind][F], maxorder)
    pickle.dump(out, open(fn, 'wb'))
    return out


def lambdas(D):
    """{(kind, F, gamma): Fraction exact value (before rounding), rounded value}."""
    res = {}
    for (kind, F), arrs in D.items():
        for g in multis(2, 7):
            S = sum(abs(v) for v in arrs[g].flat)
            th = theta(NS[0], g[0]) * theta(NS[1], g[1]) * theta(NS[2], g[2])
            exact = (S * SCALE + EPS0 * th) / fact(g)
            res[(kind, F, g)] = (exact, round_up_sig(exact, 4))
    return res


def centre_values(arrs, c, gammas):
    """Exact F~_gamma(c) (Fraction) for the gammas given; arrs the derivative arrays of one field."""
    T1 = np.array(cheb_T(c[0], 24), dtype=object)
    T2 = np.array(cheb_T(c[1], 30), dtype=object)
    T3 = np.array(cheb_T(c[2], 15), dtype=object)
    out = {}
    for g in gammas:
        A = arrs[g]
        v = np.tensordot(np.tensordot(np.tensordot(A, T3, axes=([2], [0])), T2, axes=([1], [0])), T1,
                         axes=([0], [0]))
        v = v.item() if hasattr(v, "item") else v
        out[g] = Fraction(v) * SCALE / fact(g)
    return out


def radius(c, g):
    p = Fraction(1)
    for d in range(3):
        o = ones(NS[d], g[d])
        T = cheb_T(c[d], NS[d])
        p *= sum(o[l] * abs(T[l]) for l in range(NS[d] + 1))
    return EPS0 * p / fact(g)
