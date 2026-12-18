"""WP-DN2 (from WP-DN1 xjet.py, generalised to acb_series): x-jets of v-series.  An XJ is a list c[0..L-1] of flint arb_series in dv (common length N); c[j] is the
coefficient of dx^j in the Taylor expansion in x (so d^j/dx^j = j! c[j]).  Products truncate to the shorter jet;
dx() shortens the jet by one, so a result carries exactly the x-orders it is valid to."""
from flint import arb_series, acb_series, arb, acb, ctx

N_DEFAULT = 40


class XJ:
    __slots__ = ('c',)

    def __init__(self, c):
        self.c = c

    # construction
    @staticmethod
    def const(val, L, N, ser=arb_series):
        """constant jet: val (a number) at order 0, zeros above; every series built with explicit prec=N"""
        z = ser([0], prec=N)
        return XJ([ser([val], prec=N)] + [z] * (L - 1))

    @staticmethod
    def series(s, L):
        z = type(s)([0], prec=s.prec)
        return XJ([s] + [z] * (L - 1))

    @staticmethod
    def numbers(vals, N, ser=arb_series):
        """jet whose x-Taylor coefficients are the numbers vals (constant in v), explicit prec=N"""
        return XJ([ser([v], prec=N) for v in vals])

    def L(self):
        return len(self.c)

    # arithmetic
    def __add__(self, o):
        if isinstance(o, XJ):
            n = min(len(self.c), len(o.c))
            return XJ([self.c[j] + o.c[j] for j in range(n)])
        return XJ([self.c[0] + o] + self.c[1:])
    __radd__ = __add__

    def __neg__(self):
        return XJ([-a for a in self.c])

    def __sub__(self, o):
        if isinstance(o, XJ):
            n = min(len(self.c), len(o.c))
            return XJ([self.c[j] - o.c[j] for j in range(n)])
        return XJ([self.c[0] - o] + self.c[1:])

    def __rsub__(self, o):
        return (-self) + o

    def __mul__(self, o):
        if isinstance(o, XJ):
            n = min(len(self.c), len(o.c))
            a, b = self.c, o.c
            out = []
            for j in range(n):
                s = a[0] * b[j]
                for i in range(1, j + 1):
                    s = s + a[i] * b[j - i]
                out.append(s)
            return XJ(out)
        return XJ([a * o for a in self.c])
    __rmul__ = __mul__

    def inv(self):
        a = self.c
        n = len(a)
        i0 = 1 / a[0]
        y = [i0]
        for j in range(1, n):
            s = a[1] * y[j - 1]
            for i in range(2, j + 1):
                s = s + a[i] * y[j - i]
            y.append(-s * i0)
        return XJ(y)

    def __truediv__(self, o):
        if isinstance(o, XJ):
            return self * o.inv()
        return XJ([a / o for a in self.c])

    def __rtruediv__(self, o):
        return self.inv() * o

    def __pow__(self, p):
        if isinstance(p, int) and p >= 0:
            if p == 0:
                return XJ.const(1, len(self.c), self.c[0].prec, type(self.c[0]))
            r = self
            for _ in range(p - 1):
                r = r * self
            return r
        if isinstance(p, int) and p < 0:
            return self.inv() ** (-p)
        return self.powr(p)

    def powr(self, p):
        a = self.c
        n = len(a)
        y = [a[0] ** p]
        i0 = 1 / a[0]
        for j in range(1, n):
            s = None
            for k in range(1, j + 1):
                t = a[k] * y[j - k] * (p * k - (j - k))
                s = t if s is None else s + t
            y.append(s * i0 / j)
        return XJ(y)

    def exp(self):
        a = self.c
        n = len(a)
        y = [a[0].exp()]
        for j in range(1, n):
            s = None
            for k in range(1, j + 1):
                t = a[k] * y[j - k] * k
                s = t if s is None else s + t
            y.append(s / j)
        return XJ(y)

    def log(self):
        a = self.c
        n = len(a)
        y = [a[0].log()]
        i0 = 1 / a[0]
        for j in range(1, n):
            s = a[j] * j
            for k in range(1, j):
                s = s - y[k] * a[j - k] * k
            y.append(s * i0 / j)
        return XJ(y)

    def sincos(self):
        a = self.c
        n = len(a)
        s0, c0 = a[0].sin_cos()
        S, C = [s0], [c0]
        for j in range(1, n):
            ss = cc = None
            for k in range(1, j + 1):
                ts = a[k] * C[j - k] * k
                tc = a[k] * S[j - k] * k
                ss = ts if ss is None else ss + ts
                cc = tc if cc is None else cc + tc
            S.append(ss / j)
            C.append(-cc / j)
        return XJ(S), XJ(C)

    # derivatives
    def dx(self):
        return XJ([self.c[j + 1] * (j + 1) for j in range(len(self.c) - 1)])

    def dv(self):
        return XJ([a.derivative() for a in self.c])

    def integral(self):
        return XJ([a.integral() for a in self.c])

    def trunc(self, L):
        return XJ(self.c[:L])


def xj_exp(a):
    return a.exp() if isinstance(a, XJ) else a.exp()
