#!/usr/bin/env python3
"""WP-DN3: the coefficients of the linear operator L-hat (lem:tl5-wg-linear (b)) about the double-null g-hat on N1, as
jets, for the approximant (FLOAT; the defects that carry the bounds are evaluated in arb by hier.py with the full
nonlinear operator, so nothing here is relied on for an enclosure).

Rings:
  NX  float jets in (du, dx) over n points at once: array (n, LU, PX) of Taylor coefficients, box-truncated; products
      truncate to the smaller box, d/du and d/dx shrink the box, so every result carries the orders it is valid to.
  VJ  (F, d_v F, d_v^2 F) of NX (or of any base with +, *), the third slot None once unknown; d_v shifts.
  LF  a linear form sum_c c_{k,mu} d^mu h_k over the eight components h_k and multi-indices mu = (iu, iv, ix), with
      coefficients in a base ring (VJ here, Jet in the exact check).
ricw.lhat applied to the tensor of formal h_k returns L-hat h as linear forms: the coefficients C^mu_{(ab),k}.
"""
import numpy as np
from fractions import Fraction
import ricw
from ricw import COMP8, R5


# ------------------------------------------------------------------ float (du, dx) jets
class NX:
    __slots__ = ('a',)

    def __init__(self, a):
        self.a = a

    @staticmethod
    def const(c, n, LU, PX):
        a = np.zeros((n, LU, PX))
        a[:, 0, 0] = c
        return NX(a)

    def __add__(s, o):
        if isinstance(o, NX):
            lu, px = min(s.a.shape[1], o.a.shape[1]), min(s.a.shape[2], o.a.shape[2])
            return NX(s.a[:, :lu, :px] + o.a[:, :lu, :px])
        r = s.a.copy()
        r[:, 0, 0] += o
        return NX(r)
    __radd__ = __add__

    def __neg__(s):
        return NX(-s.a)

    def __sub__(s, o):
        return s + (-o)

    def __rsub__(s, o):
        return (-s) + o

    def __mul__(s, o):
        if not isinstance(o, NX):
            if isinstance(o, Fraction):
                o = float(o)
            return NX(s.a * o)
        A, B = s.a, o.a
        lu, px = min(A.shape[1], B.shape[1]), min(A.shape[2], B.shape[2])
        out = np.zeros((A.shape[0], lu, px))
        for i in range(lu):
            for j in range(px):
                c = A[:, i, j]
                if not c.any():
                    continue
                out[:, i:, j:] += c[:, None, None] * B[:, :lu - i, :px - j]
        return NX(out)
    __rmul__ = __mul__

    def _series(s, coef):
        """f(a) = sum_k coef[k] t^k, t = a - a0 (zero constant term); coef: list of arrays (n,)"""
        a0 = s.a[:, 0, 0]
        t = NX(s.a.copy())
        t.a[:, 0, 0] = 0
        lu, px = s.a.shape[1], s.a.shape[2]
        out = np.zeros_like(s.a)
        out[:, 0, 0] = coef[0]
        p = None
        for k in range(1, lu + px - 1):
            p = t if p is None else p * t
            out += coef[k][:, None, None] * p.a
        return NX(out)

    def inv(s):
        a0 = s.a[:, 0, 0]
        K = s.a.shape[1] + s.a.shape[2]
        return s._series([(-1.0) ** k / a0 ** (k + 1) for k in range(K)])

    def exp(s):
        a0 = s.a[:, 0, 0]
        K = s.a.shape[1] + s.a.shape[2]
        e = np.exp(a0)
        f = 1.0
        cs = []
        for k in range(K):
            cs.append(e / f)
            f *= (k + 1)
        return s._series(cs)

    def du(s):
        lu = s.a.shape[1]
        return NX(s.a[:, 1:, :] * np.arange(1, lu)[None, :, None])

    def dx(s):
        px = s.a.shape[2]
        return NX(s.a[:, :, 1:] * np.arange(1, px)[None, None, :])


# ------------------------------------------------------------------ v-jets
class VJ:
    """(F, F_v, F_vv); a slot is a base element, 0 (known zero) or None (unknown)"""
    __slots__ = ('s',)

    def __init__(self, s):
        self.s = s

    @staticmethod
    def _add(x, y):
        if x is None or y is None:
            return None
        if isinstance(x, int) and x == 0:
            return y
        if isinstance(y, int) and y == 0:
            return x
        return x + y

    @staticmethod
    def _mul(x, y):
        if (isinstance(x, int) and x == 0) or (isinstance(y, int) and y == 0):
            return 0
        if x is None or y is None:
            return None
        return x * y

    def __add__(s, o):
        if isinstance(o, LF):
            return NotImplemented
        if not isinstance(o, VJ):
            return VJ([s.s[0] + o, s.s[1], s.s[2]])
        return VJ([VJ._add(a, b) for a, b in zip(s.s, o.s)])
    __radd__ = __add__

    def __neg__(s):
        return VJ([(-a if a is not None and not (isinstance(a, int) and a == 0) else a) for a in s.s])

    def __sub__(s, o):
        return s + (-o)

    def __rsub__(s, o):
        return (-s) + o

    def __mul__(s, o):
        if isinstance(o, LF):
            return NotImplemented
        if not isinstance(o, VJ):
            return VJ([(a * o if a is not None and not (isinstance(a, int) and a == 0) else a) for a in s.s])
        a, b = s.s, o.s
        m, ad = VJ._mul, VJ._add
        s0 = m(a[0], b[0])
        s1 = ad(m(a[0], b[1]), m(a[1], b[0]))
        s2 = ad(ad(m(a[0], b[2]), m(m(a[1], b[1]), 2)), m(a[2], b[0]))
        return VJ([s0, s1, s2])
    __rmul__ = __mul__

    def _f(s, f0, f1, f2):
        """f(F) with f0 = f(F0), f1 = f'(F0), f2 = f''(F0) (base elements)"""
        a = s.s
        m, ad = VJ._mul, VJ._add
        return VJ([f0, m(f1, a[1]), ad(m(f2, m(a[1], a[1])), m(f1, a[2]))])

    def inv(s):
        i0 = s.s[0].inv()
        return s._f(i0, -(i0 * i0), (i0 * i0 * i0) * 2)

    def exp(s):
        e = s.s[0].exp()
        return s._f(e, e, e)


class VJRing:
    @staticmethod
    def d(e, ax):
        if e is None or ax >= 3:
            return None
        if isinstance(e, LF):
            return e.d(ax)
        if ax == 1:
            return VJ([e.s[1], e.s[2], None])
        f = (lambda q: q.du()) if ax == 0 else (lambda q: q.dx())
        return VJ([(f(q) if q is not None and not (isinstance(q, int) and q == 0) else q) for q in e.s])

    @staticmethod
    def inv(e):
        return e.inv()


# ------------------------------------------------------------------ linear forms
class LF:
    __slots__ = ('t', 'Rb')

    def __init__(self, t, Rb):
        self.t = t        # {(k, (iu, iv, ix)): coefficient}
        self.Rb = Rb

    def __add__(s, o):
        if o is None:
            return s
        r = dict(s.t)
        for k, c in o.t.items():
            r[k] = r[k] + c if k in r else c
        return LF(r, s.Rb)
    __radd__ = __add__

    def __neg__(s):
        return LF({k: -c for k, c in s.t.items()}, s.Rb)

    def __sub__(s, o):
        return s + (-o)

    def __mul__(s, o):
        if isinstance(o, LF):
            raise TypeError('LF*LF: the operator is linear')
        return LF({k: c * o for k, c in s.t.items()}, s.Rb)
    __rmul__ = __mul__

    def d(s, ax):
        if ax >= 3:
            return None
        r = {}
        for (k, mu), c in s.t.items():
            dc = s.Rb.d(c, ax)
            if dc is not None:
                r[(k, mu)] = r[(k, mu)] + dc if (k, mu) in r else dc
            m2 = list(mu)
            m2[ax] += 1
            m2 = tuple(m2)
            r[(k, m2)] = r[(k, m2)] + c if (k, m2) in r else c
        return LF(r, s.Rb)


class MixRing:
    """ring adapter for tensors mixing base elements and linear forms"""

    def __init__(self, Rb):
        self.Rb = Rb

    def d(self, e, ax):
        if e is None:
            return None
        if isinstance(e, LF):
            return e.d(ax)
        return self.Rb.d(e, ax)

    def inv(self, e):
        return self.Rb.inv(e)


def formal_h(one, Rb):
    return ricw.sym8([LF({(k, (0, 0, 0)): one}, Rb) for k in range(8)])


def lhat_coeffs(gh, one, Rb):
    """{(a, b): {(k, mu): coefficient}} for (a, b) in COMP8, from ricw.lhat on formal h"""
    R = MixRing(Rb)
    Lh = ricw.lhat(gh, formal_h(one, Rb), R)
    return {(a, b): (Lh[a][b].t if Lh[a][b] is not None else {}) for (a, b) in COMP8}


# ------------------------------------------------------------------ g-hat (double-null) from field VJ's
def metric_from_fields(f):
    """f: {'g1','g2','g3','W','b': VJ} -> 5x5 of VJ (None where zero)"""
    e1 = f['g1'].exp()
    b = f['b']
    vals = [e1 * b * b, (f['W'] * 2).exp() * (-2), None, (e1 * b) * (-1), None, e1, f['g2'].exp(), f['g3'].exp()]
    return ricw.sym8(vals)
