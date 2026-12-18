"""Truncated multivariate Taylor jets in (u, v, x), order N, vectorised over a grid.  A jet stores Taylor coefficients
f_alpha = d^alpha f / alpha! for |alpha| <= N in an array of shape (K, *grid).  Exact arithmetic on truncated series
(no discretisation): products, reciprocals, exp, log, powers, derivatives.  Used to get the metric of the class and its
derivatives to order N from the fields' jets."""
import itertools, math
import numpy as np

_CACHE = {}


def basis(N):
    if N in _CACHE:
        return _CACHE[N]
    idx = [a for d in range(N + 1) for a in itertools.product(range(d + 1), repeat=3) if sum(a) == d]
    pos = {a: i for i, a in enumerate(idx)}
    pairs = {}
    for i, a in enumerate(idx):
        for j, b in enumerate(idx):
            c = (a[0] + b[0], a[1] + b[1], a[2] + b[2])
            if sum(c) <= N:
                pairs.setdefault(pos[c], []).append((i, j))
    fact = np.array([math.factorial(a[0]) * math.factorial(a[1]) * math.factorial(a[2]) for a in idx], float)
    _CACHE[N] = (idx, pos, pairs, fact)
    return _CACHE[N]


class Jet:
    __array_priority__ = 1000

    def __init__(self, c, N):
        self.c = c
        self.N = N

    # construction
    @staticmethod
    def const(val, N, shape=None):
        idx, pos, pairs, fact = basis(N)
        val = np.asarray(val, float)
        if shape is None:
            shape = val.shape
        c = np.zeros((len(idx),) + tuple(shape))
        c[0] = val
        return Jet(c, N)

    @staticmethod
    def var(k, val, N):
        """the coordinate (u, v, x)[k] at the points val"""
        idx, pos, pairs, fact = basis(N)
        val = np.asarray(val, float)
        c = np.zeros((len(idx),) + val.shape)
        c[0] = val
        if N >= 1:
            e = [0, 0, 0]; e[k] = 1
            c[pos[tuple(e)]] = 1.0
        return Jet(c, N)

    @staticmethod
    def from_derivs(d, N):
        """d: dict alpha -> array of the partial derivative d^alpha f"""
        idx, pos, pairs, fact = basis(N)
        shape = np.shape(d[(0, 0, 0)])
        c = np.zeros((len(idx),) + shape)
        for i, a in enumerate(idx):
            c[i] = d[a] / fact[i]
        return Jet(c, N)

    @property
    def val(self):
        return self.c[0]

    def deriv_value(self, a):
        idx, pos, pairs, fact = basis(self.N)
        return self.c[pos[tuple(a)]] * fact[pos[tuple(a)]]

    def _coerce(self, o):
        if isinstance(o, Jet):
            return o
        return Jet.const(np.broadcast_to(np.asarray(o, float), self.c.shape[1:]), self.N)

    def __add__(self, o):
        o = self._coerce(o)
        return Jet(self.c + o.c, self.N)
    __radd__ = __add__

    def __neg__(self):
        return Jet(-self.c, self.N)

    def __sub__(self, o):
        o = self._coerce(o)
        return Jet(self.c - o.c, self.N)

    def __rsub__(self, o):
        return self._coerce(o) - self

    def __mul__(self, o):
        if not isinstance(o, Jet):
            o = np.asarray(o, float)
            return Jet(self.c * o, self.N)
        idx, pos, pairs, fact = basis(self.N)
        out = np.zeros(np.broadcast_shapes(self.c.shape, o.c.shape))
        for k, pl in pairs.items():
            acc = 0.0
            for i, j in pl:
                acc = acc + self.c[i] * o.c[j]
            out[k] = acc
        return Jet(out, self.N)
    __rmul__ = __mul__

    def _series(self, coeffs):
        """sum_k coeffs[k] delta^k, delta = self - self.val (nilpotent of order N+1)"""
        d = Jet(self.c.copy(), self.N); d.c[0] = 0.0
        out = Jet.const(coeffs[0], self.N, self.c.shape[1:])
        p = None
        for k in range(1, self.N + 1):
            p = d if p is None else p * d
            out = out + p * coeffs[k]
        return out

    def recip(self):
        f0 = self.c[0]
        return self._series([(-1.0) ** k / f0 ** (k + 1) for k in range(self.N + 1)])

    def __truediv__(self, o):
        if not isinstance(o, Jet):
            return Jet(self.c / np.asarray(o, float), self.N)
        return self * o.recip()

    def __rtruediv__(self, o):
        return self._coerce(o) * self.recip()

    def exp(self):
        e0 = np.exp(self.c[0])
        return self._series([e0 / math.factorial(k) for k in range(self.N + 1)])

    def log(self):
        f0 = self.c[0]
        co = [np.log(f0)] + [(-1.0) ** (k + 1) / (k * f0 ** k) for k in range(1, self.N + 1)]
        return self._series(co)

    def pow(self, p):
        f0 = self.c[0]
        co = []
        b = 1.0
        for k in range(self.N + 1):
            co.append(b * f0 ** (p - k))
            b = b * (p - k) / (k + 1)
        return self._series(co)

    def sqrt(self):
        return self.pow(0.5)

    def d(self, k):
        """partial derivative in variable k; the result has order N - 1 (stored at order N - 1)"""
        idx, pos, pairs, fact = basis(self.N)
        idx2, pos2, _, _ = basis(self.N - 1)
        out = np.zeros((len(idx2),) + self.c.shape[1:])
        for i, a in enumerate(idx2):
            b = list(a); b[k] += 1
            out[i] = (a[k] + 1) * self.c[pos[tuple(b)]]
        return Jet(out, self.N - 1)

    def trunc(self, M):
        idx2, pos2, _, _ = basis(M)
        return Jet(self.c[:len(idx2)].copy(), M)


def compose_chart(Fd, tj, sj, xj, N):
    """F(t(u), sigma(v), x): Fd dict alpha -> d^alpha F/d(t, sig, x)^alpha at the points (Taylor in t, sig, x), and tj,
    sj, xj jets of t, sigma, x in (u, v, x).  Returns the jet of the composition in (u, v, x)."""
    idx, pos, pairs, fact = basis(N)
    dt = Jet(tj.c.copy(), N); dt.c[0] = 0
    ds = Jet(sj.c.copy(), N); ds.c[0] = 0
    dx = Jet(xj.c.copy(), N); dx.c[0] = 0
    pw = {}
    for name, dj in (('t', dt), ('s', ds), ('x', dx)):
        pw[name] = [Jet.const(1.0, N, dj.c.shape[1:])]
        for k in range(1, N + 1):
            pw[name].append(pw[name][-1] * dj)
    out = None
    for i, a in enumerate(idx):
        term = pw['t'][a[0]] * pw['s'][a[1]] * pw['x'][a[2]] * (Fd[a] / fact[i])
        out = term if out is None else out + term
    return out
