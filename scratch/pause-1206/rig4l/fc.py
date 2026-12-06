"""RIG-LIE: exact frame calculus for the background of chapter 87 (python-flint multivariate polynomials over Q).

Every scalar is a finite sum of terms
    e^(a P + b Q + c W) R^d sa^e1 sb^e2 N / ((1 + x)^i (1 - x)^j),     sa = sqrt(1 + x), sb = sqrt(1 - x), e1, e2 in {0, 1},
N a polynomial over Q in x, iu = 1/u, m0, n0, s0 and the jets J_f_alpha (f in R m n W s, 1 <= |alpha| <= NJ, the
derivative values d^alpha f at the point).  P = (2(1+x)m - (1-x)n)/3, Q = (2(1-x)n - (1+x)m)/3 (geom.py).
Complex scalars are pairs (re, im); a tensor of definite T^2-weight k carries e^(i k.phi) implicitly.

Frame (orthogonal, not normalised; eta constant):  E0 = l = e^-W (d_u + b d_x), E1 = n = e^-W d_v, E2 = e2 = 2 sa sb
e^(P+Q)/R d_x, E3 = f3 = d_phi1/(R sa e^P), E4 = f4 = d_phi2/(R sb e^Q); b = (1 - x^2) s;
eta_01 = -2, eta_22 = 1, eta_33 = eta_44 = 1/2.  T = c d_u + d_v + c b d_x = e^W (c l + n), c = (1 - u^-2)/2.
The k-norm (k = g + 2 E0' (x) E0', E0' = T/|T|): a covariant slot weighs c/2 (l), 1/(2c) (n), 1 (e2), 2 (f3, f4); a
contravariant slot 2/c, 2c, 1, 1/2."""
import itertools, functools, math
import flint

NJ = 6
FN = ('R', 'm', 'n', 'W', 's')


def jidx(nj):
    return [a for d in range(1, nj + 1) for a in itertools.product(range(d + 1), repeat=3) if sum(a) == d]


def jname(f, a):
    return 'J%s%s' % (f, ''.join('uvx'[i] * a[i] for i in range(3)))


PHI_L = range(1, 9)
PHI_T = range(-8, 9)
NAMES = ['x', 'iu', 'm0', 'n0', 's0'] + [jname(f, a) for f in FN for a in jidx(NJ)] + \
        ['pA%d_%d' % (L, t + 8) for L in PHI_L for t in PHI_T] + ['pB%d_%d' % (L, t + 8) for L in PHI_L for t in PHI_T]
CTX = flint.fmpq_mpoly_ctx.get(tuple(NAMES), 'degrevlex')
GEN = dict(zip(NAMES, CTX.gens()))
VI = {nm: i for i, nm in enumerate(NAMES)}
ZERO = CTX.from_dict({}) if hasattr(CTX, 'from_dict') else GEN['x'] * 0
ONE = ZERO + 1
X = GEN['x']
OPX = 1 + X
OMX = 1 - X
Fq = flint.fmpq


def J(f, a):
    a = tuple(a)
    if sum(a) == 0:
        return {'m': GEN['m0'], 'n': GEN['n0'], 's': GEN['s0']}[f]
    if sum(a) > NJ:
        raise ValueError('jet order %d > NJ' % sum(a))
    return GEN[jname(f, a)]


# total derivatives of the generators: DGEN[i][name] -> polynomial, None (zero) or 'ERR' (beyond the jet order)
def _dgen():
    out = [{}, {}, {}]
    for i in range(3):
        e = [0, 0, 0]; e[i] = 1
        for f in FN:
            for a in [(0, 0, 0)] + jidx(NJ):
                if f in ('R', 'W') and sum(a) == 0:
                    continue
                b = tuple(p + q for p, q in zip(a, e))
                nm = str(J(f, a))
                out[i][nm] = 'ERR' if sum(b) > NJ else J(f, b)
        out[i]['x'] = ONE if i == 2 else None
        out[i]['iu'] = -GEN['iu'] ** 2 if i == 0 else None
        for nm in NAMES:
            if nm.startswith('p'):
                out[i][nm] = 'ERR'
    return out


DGEN = _dgen()


def dpoly(N, i):
    """total derivative D_i of a polynomial in the generators"""
    if N.is_zero():
        return N
    out = ZERO
    for k, dk in enumerate(N.degrees()):
        if dk == 0:
            continue
        nm = NAMES[k]
        dg = DGEN[i][nm]
        if dg is None:
            continue
        if isinstance(dg, str):
            raise ValueError('derivative d%s of %s not available' % ('uvx'[i], nm))
        out = out + N.derivative(nm) * dg
    return out


def DP(i):
    """D_i P, D_i Q, D_i W as polynomials (P, Q of geom.py)"""
    e = [0, 0, 0]; e[i] = 1
    mi, ni = J('m', e), J('n', e)
    P = (2 * OPX * mi - OMX * ni) * Fq(1, 3)
    Q = (2 * OMX * ni - OPX * mi) * Fq(1, 3)
    if i == 2:
        P = P + (2 * GEN['m0'] + GEN['n0']) * Fq(1, 3)
        Q = Q + (-2 * GEN['n0'] - GEN['m0']) * Fq(1, 3)
    return P, Q, J('W', e), J('R', e)


DPQ = [DP(i) for i in range(3)]


class Sc:
    """real scalar: dict key -> [N, i, j];  key = (a, b, c, d, e1, e2)"""
    __slots__ = ('t',)

    def __init__(self, t=None):
        self.t = {} if t is None else t

    @staticmethod
    def mono(N, a=0, b=0, c=0, d=0, e1=0, e2=0, i=0, j=0):
        if not isinstance(N, type(ONE)):
            N = ONE * N
        if N.is_zero():
            return Sc()
        return Sc({(a, b, c, d, e1, e2): [N, i, j]})

    def copy(self):
        return Sc({k: list(v) for k, v in self.t.items()})

    def iszero(self):
        return all(v[0].is_zero() for v in self.t.values())

    def __add__(self, o):
        if not self.t: return o.copy() if isinstance(o, Sc) else Sc.mono(o) if o else Sc()
        if not isinstance(o, Sc):
            o = Sc.mono(o)
        r = self.copy()
        for k, (N, i, j) in o.t.items():
            if k in r.t:
                N1, i1, j1 = r.t[k]
                ii, jj = max(i, i1), max(j, j1)
                Nn = N1 * OPX ** (ii - i1) * OMX ** (jj - j1) + N * OPX ** (ii - i) * OMX ** (jj - j)
                if Nn.is_zero():
                    del r.t[k]
                else:
                    r.t[k] = [Nn, ii, jj]
            else:
                r.t[k] = [N, i, j]
        return r
    __radd__ = __add__

    def __neg__(self):
        return Sc({k: [-v[0], v[1], v[2]] for k, v in self.t.items()})

    def __sub__(self, o):
        return self + (-o if isinstance(o, Sc) else Sc.mono(-o))

    def __rsub__(self, o):
        return (-self) + o

    def scale(self, q):
        if q == 0: return Sc()
        return Sc({k: [v[0] * q, v[1], v[2]] for k, v in self.t.items()})

    def __mul__(self, o):
        if not isinstance(o, Sc):
            return self.scale(o)
        r = Sc()
        for k1, (N1, i1, j1) in self.t.items():
            for k2, (N2, i2, j2) in o.t.items():
                a = k1[0] + k2[0]; b = k1[1] + k2[1]; c = k1[2] + k2[2]; d = k1[3] + k2[3]
                e1 = k1[4] + k2[4]; e2 = k1[5] + k2[5]
                N = N1 * N2
                if N.is_zero():
                    continue
                if e1 == 2:
                    e1 = 0; N = N * OPX
                if e2 == 2:
                    e2 = 0; N = N * OMX
                r = r + Sc({(a, b, c, d, e1, e2): [N, i1 + i2, j1 + j2]})
        return r
    __rmul__ = __mul__

    def D(self, i):
        """total derivative d/du, d/dv or d/dx (i = 0, 1, 2)"""
        r = Sc()
        DPi, DQi, DWi, DRi = DPQ[i]
        for (a, b, c, d, e1, e2), (N, ii, jj) in self.t.items():
            base = dpoly(N, i) + N * (DPi * a + DQi * b + DWi * c)
            if i == 2:
                Nn = base * OPX * OMX - N * OMX * ii + N * OPX * jj + N * (OMX * Fq(e1, 2) - OPX * Fq(e2, 2))
                r = r + Sc({(a, b, c, d, e1, e2): [Nn, ii + 1, jj + 1]})
            else:
                r = r + Sc({(a, b, c, d, e1, e2): [base, ii, jj]})
            if d != 0:
                r = r + Sc({(a, b, c, d - 1, e1, e2): [N * DRi * d, ii, jj]})
        return r

    def normalize(self):
        out = {}
        for k, (N, i, j) in self.t.items():
            if N.is_zero():
                continue
            while i > 0:
                if not N.subs({'x': -1}).is_zero():
                    break
                N = N / OPX; i -= 1
            while j > 0:
                if not N.subs({'x': 1}).is_zero():
                    break
                N = N / OMX; j -= 1
            out[k] = [N, i, j]
        self.t = out
        return self

    def nterms(self):
        return sum(len(v[0]) for v in self.t.values())


class Cx:
    __slots__ = ('re', 'im')

    def __init__(self, re=None, im=None):
        self.re = Sc() if re is None else re
        self.im = Sc() if im is None else im

    @staticmethod
    def real(s):
        return Cx(s, Sc())

    def __add__(self, o): return Cx(self.re + o.re, self.im + o.im)
    def __sub__(self, o): return Cx(self.re - o.re, self.im - o.im)
    def __neg__(self): return Cx(-self.re, -self.im)

    def __mul__(self, o):
        if isinstance(o, Cx):
            return Cx(self.re * o.re - self.im * o.im, self.re * o.im + self.im * o.re)
        if isinstance(o, Sc):
            return Cx(self.re * o, self.im * o)
        return Cx(self.re.scale(o), self.im.scale(o))

    def timesI(self, q=1):
        return Cx(-self.im.scale(q), self.re.scale(q))

    def conj(self): return Cx(self.re, -self.im)
    def D(self, i): return Cx(self.re.D(i), self.im.D(i))

    def normalize(self):
        self.re.normalize(); self.im.normalize(); return self

    def iszero(self): return self.re.iszero() and self.im.iszero()
    def nterms(self): return self.re.nterms() + self.im.nterms()


# ---------------- the frame ----------------
def frame():
    """E[A] = list of 5 coordinate components (u, v, x, phi1, phi2), each an Sc (mode 0)"""
    z = Sc()
    l = [Sc.mono(1, c=-1), z, Sc.mono(OPX * OMX * GEN['s0'], c=-1), z, z]
    n = [z, Sc.mono(1, c=-1), z, z, z]
    e2 = [z, z, Sc.mono(2, a=1, b=1, d=-1, e1=1, e2=1), z, z]
    f3 = [z, z, z, Sc.mono(1, a=-1, d=-1, e1=1, i=1), z]
    f4 = [z, z, z, z, Sc.mono(1, b=-1, d=-1, e2=1, j=1)]
    return [l, n, e2, f3, f4]


E = frame()
ETA = {(0, 1): Fq(-2), (1, 0): Fq(-2), (2, 2): Fq(1), (3, 3): Fq(1, 2), (4, 4): Fq(1, 2)}
ETAI = {(0, 1): Fq(-1, 2), (1, 0): Fq(-1, 2), (2, 2): Fq(1), (3, 3): Fq(2), (4, 4): Fq(2)}
LOWER = {0: (1, Fq(-2)), 1: (0, Fq(-2)), 2: (2, Fq(1)), 3: (3, Fq(1, 2)), 4: (4, Fq(1, 2))}   # V_A = eta_AB V^B
RAISE = {0: (1, Fq(-1, 2)), 1: (0, Fq(-1, 2)), 2: (2, Fq(1)), 3: (3, Fq(2)), 4: (4, Fq(2))}


def coframe(V):
    """frame components theta^A(V) of a vector with coordinate components V (Sc or Cx, mode irrelevant)"""
    b = Sc.mono(OPX * OMX * GEN['s0'])
    ew = Sc.mono(1, c=1)
    q2 = Sc.mono(Fq(1, 2), a=-1, b=-1, d=1, e1=1, e2=1, i=1, j=1)       # R/(2 sa sb e^(P+Q))
    f3 = Sc.mono(1, a=1, d=1, e1=1)                                      # R sa e^P
    f4 = Sc.mono(1, b=1, d=1, e2=1)
    return [V[0] * ew, V[1] * ew, (V[2] - V[0] * b) * q2, V[3] * f3, V[4] * f4]


def fder(A, f, k=(0, 0)):
    """E_A(f) for a complex scalar f of T^2-weight k"""
    EA = E[A]
    out = Cx()
    for mu in range(3):
        if not EA[mu].iszero():
            out = out + f.D(mu) * EA[mu]
    for j in range(2):
        if k[j] and not EA[3 + j].iszero():
            out = out + f.timesI(k[j]) * EA[3 + j]
    return out


def _commutators():
    C = {}
    for A in range(5):
        for B in range(A + 1, 5):
            comp = []
            for mu in range(5):
                t = Sc()
                for nu in range(3):
                    if not E[A][nu].iszero() and not E[B][mu].iszero():
                        t = t + E[A][nu] * E[B][mu].D(nu)
                    if not E[B][nu].iszero() and not E[A][mu].iszero():
                        t = t - E[B][nu] * E[A][mu].D(nu)
                comp.append(t.normalize())
            fr = [s.normalize() for s in coframe(comp)]
            C[(A, B)] = fr
            C[(B, A)] = [-s for s in fr]
    return C


@functools.lru_cache(None)
def connection():
    """G[(A, B, C)] = Gamma_AB^C with nabla_{E_A} E_B = Gamma_AB^C E_C (Sc, normalised); only nonzero entries"""
    C = _commutators()
    def Cl(A, B, Cc):            # C_ABC = eta_CD [E_A, E_B]^D
        if A == B: return Sc()
        D, q = LOWER[Cc]
        return C[(A, B)][D].scale(q)
    Gl = {}
    for A in range(5):
        for B in range(5):
            for Cc in range(5):
                g = (Cl(A, B, Cc) - Cl(A, Cc, B) - Cl(B, Cc, A)).scale(Fq(1, 2)).normalize()
                if not g.iszero():
                    Gl[(A, B, Cc)] = g
    G = {}
    for (A, B, D), g in Gl.items():
        Cc, q = RAISE[D]
        G[(A, B, Cc)] = G.get((A, B, Cc), Sc()) + g.scale(q)
    return {k: v.normalize() for k, v in G.items() if not v.iszero()}


# ---------------- tensors ----------------
class Ten:
    """frame components of a complex tensor of T^2-weight k; slots 'd' (covariant) or 'u' (contravariant)"""

    def __init__(self, slots, k=(0, 0), comp=None):
        self.slots = slots
        self.k = tuple(k)
        self.c = {} if comp is None else comp       # index tuple -> Cx (missing = 0)

    def get(self, idx):
        return self.c.get(idx, None)

    def normalize(self):
        for key in list(self.c):
            self.c[key].normalize()
            if self.c[key].iszero():
                del self.c[key]
        return self

    def nterms(self):
        return sum(v.nterms() for v in self.c.values())


def cov(Tt):
    """nabla T: new first slot 'd'"""
    G = connection()
    r = len(Tt.slots)
    out = {}
    for A in range(5):
        for idx in itertools.product(range(5), repeat=r):
            acc = None
            v = Tt.get(idx)
            if v is not None:
                acc = fder(A, v, Tt.k)
            for s in range(r):
                for Cc in range(5):
                    idx2 = idx[:s] + (Cc,) + idx[s + 1:]
                    w = Tt.get(idx2)
                    if w is None:
                        continue
                    if Tt.slots[s] == 'd':
                        g = G.get((A, idx[s], Cc))
                        if g is not None:
                            t = -(w * g)
                            acc = t if acc is None else acc + t
                    else:
                        g = G.get((A, Cc, idx[s]))
                        if g is not None:
                            t = w * g
                            acc = t if acc is None else acc + t
            if acc is not None:
                acc.normalize()
                if not acc.iszero():
                    out[(A,) + idx] = acc
    return Ten('d' + Tt.slots, Tt.k, out)


def vec_T():
    """T = e^W (c l + n), c = (1 - iu^2)/2"""
    c = (ONE - GEN['iu'] ** 2) * Fq(1, 2)
    return Ten('u', (0, 0), {(0,): Cx.real(Sc.mono(c, c=1)), (1,): Cx.real(Sc.mono(1, c=1))})


def vec_Z(s1, s2):
    """Z_s = e^(i s.phi)(-2 sa sb d_x - i s1 (sb/sa) d_phi1 + i s2 (sa/sb) d_phi2): frame components
    Z^2 = -R e^-(P+Q), Z^3 = -i s1 R sb e^P, Z^4 = i s2 R sa e^Q"""
    return Ten('u', (s1, s2), {(2,): Cx.real(Sc.mono(-1, a=-1, b=-1, d=1)),
                                (3,): Cx(Sc(), Sc.mono(-s1, a=1, d=1, e2=1)),
                                (4,): Cx(Sc(), Sc.mono(s2, b=1, d=1, e1=1))})


def lower(V):
    """V_A = eta_AB V^B for a vector"""
    out = {}
    for (B,), v in V.c.items():
        A, q = LOWER[B]
        out[(A,)] = v * q
    return Ten('d', V.k, out)


def mul_modes(k1, k2):
    return (k1[0] + k2[0], k1[1] + k2[1])


def deform(Z):
    """pi^Z_AB = nabla_A Z_B + nabla_B Z_A"""
    DZ = cov(lower(Z))
    out = {}
    for A in range(5):
        for B in range(5):
            a = DZ.get((A, B)); b = DZ.get((B, A))
            if a is None and b is None: continue
            v = a if b is None else (b if a is None else a + b)
            v.normalize()
            if not v.iszero():
                out[(A, B)] = v
    return Ten('dd', Z.k, out)


def gprime(h, Dh=None):
    """Gamma'[h]^A_BC = 1/2 eta^AD (nabla_B h_DC + nabla_C h_BD - nabla_D h_BC)"""
    Dh = cov(h) if Dh is None else Dh
    out = {}
    for A in range(5):
        for B in range(5):
            for Cc in range(5):
                acc = None
                for (AA, D), q in ETAI.items():
                    if AA != A: continue
                    for sgn, idx in ((1, (B, D, Cc)), (1, (Cc, B, D)), (-1, (D, B, Cc))):
                        v = Dh.get(idx)
                        if v is None: continue
                        t = v * (q * sgn * Fq(1, 2))
                        acc = t if acc is None else acc + t
                if acc is not None:
                    acc.normalize()
                    if not acc.iszero():
                        out[(A, B, Cc)] = acc
    return Ten('udd', h.k, out)


def lie(Y, Tt, DT=None, DY=None):
    """L_Y T = Y^C nabla_C T + sum_(cov slots) T(..C..) nabla_(B_i) Y^C - sum_(contra slots) T(..C..) nabla_C Y^(B_i)"""
    DT = cov(Tt) if DT is None else DT
    DY = cov(Y) if DY is None else DY          # DY[(A, B)] = nabla_A Y^B
    r = len(Tt.slots)
    out = {}
    for idx in itertools.product(range(5), repeat=r):
        acc = None
        for (Cc,), y in Y.c.items():
            v = DT.get((Cc,) + idx)
            if v is None: continue
            t = y * v
            acc = t if acc is None else acc + t
        for s in range(r):
            for Cc in range(5):
                w = Tt.get(idx[:s] + (Cc,) + idx[s + 1:])
                if w is None: continue
                if Tt.slots[s] == 'd':
                    dy = DY.get((idx[s], Cc))
                    if dy is None: continue
                    t = w * dy
                else:
                    dy = DY.get((Cc, idx[s]))
                    if dy is None: continue
                    t = -(w * dy)
                acc = t if acc is None else acc + t
        if acc is not None:
            acc.normalize()
            if not acc.iszero():
                out[idx] = acc
    return Ten(Tt.slots, mul_modes(Y.k, Tt.k), out)


def raise2(h):
    """h^AB = eta^AC eta^BD h_CD"""
    out = {}
    for (Cc, D), v in h.c.items():
        A, qa = RAISE[Cc]; B, qb = RAISE[D]
        out[(A, B)] = v * (qa * qb)
    return Ten('uu', h.k, out)


def kweight(slots, idx):
    """the k-norm weight of a frame component, as (power of c, rational factor)"""
    pc = 0; q = Fq(1)
    for s, A in zip(slots, idx):
        if s == 'd':
            if A == 0: pc += 1; q *= Fq(1, 2)
            elif A == 1: pc -= 1; q *= Fq(1, 2)
            elif A >= 3: q *= 2
        else:
            if A == 0: pc -= 1; q *= 2
            elif A == 1: pc += 1; q *= 2
            elif A >= 3: q *= Fq(1, 2)
    return pc, q


def dcov(Y, Tt):
    """nabla_Y T = Y^C nabla_C T (directional), weight k_Y + k_T"""
    G = connection()
    r = len(Tt.slots)
    out = {}
    for idx in itertools.product(range(5), repeat=r):
        acc = None
        for (Cc,), y in Y.c.items():
            v = Tt.get(idx)
            part = None
            if v is not None:
                part = fder(Cc, v, Tt.k)
            for s in range(r):
                for D in range(5):
                    w = Tt.get(idx[:s] + (D,) + idx[s + 1:])
                    if w is None: continue
                    if Tt.slots[s] == 'd':
                        g = G.get((Cc, idx[s], D))
                        if g is None: continue
                        t = -(w * g)
                    else:
                        g = G.get((Cc, D, idx[s]))
                        if g is None: continue
                        t = w * g
                    part = t if part is None else part + t
            if part is None: continue
            t = y * part
            acc = t if acc is None else acc + t
        if acc is not None:
            acc.normalize()
            if not acc.iszero():
                out[idx] = acc
    return Ten(Tt.slots, mul_modes(Y.k, Tt.k), out)


def lied(Y, Tt, DY=None):
    """L_Y T with the directional derivative only"""
    DY = cov(Y) if DY is None else DY
    out = dcov(Y, Tt).c
    r = len(Tt.slots)
    for idx in itertools.product(range(5), repeat=r):
        acc = out.get(idx)
        for s in range(r):
            for Cc in range(5):
                w = Tt.get(idx[:s] + (Cc,) + idx[s + 1:])
                if w is None: continue
                if Tt.slots[s] == 'd':
                    dy = DY.get((idx[s], Cc))
                    if dy is None: continue
                    t = w * dy
                else:
                    dy = DY.get((Cc, idx[s]))
                    if dy is None: continue
                    t = -(w * dy)
                acc = t if acc is None else acc + t
        if acc is not None:
            acc.normalize()
            if acc.iszero():
                out.pop(idx, None)
            else:
                out[idx] = acc
    return Ten(Tt.slots, mul_modes(Y.k, Tt.k), out)
