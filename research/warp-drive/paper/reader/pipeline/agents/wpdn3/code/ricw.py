#!/usr/bin/env python3
"""WP-DN3: the reduced Ricci operator E(g) := -2 Ric^W(g) (eq:tl5-wg-def, background g-hat) for G-invariant metrics in
coordinates (u, v, x, p1, p2), every component a function of (u, v, x) only, and the pieces of lem:tl5-hf-reduced
(eq:tl5-hf-n): R-hat-ic, L-hat h = box-hat h + 2 R-cal-hat h (lem:tl5-wg-linear (b)), H, K, C, the commutator term
c(H)h and the quadratic term q, all with the chapter's conventions:
  R-hat^rho_{sigma mu nu} V^sigma = [D_mu, D_nu] V^rho,  Ric_{sigma nu} = R^rho_{sigma rho nu},  R_{rho sigma mu nu} =
  g_{rho lambda} R^lambda_{sigma mu nu}.
The code is generic over a ring: elements support +, -, * (also by Fractions/ints) and the adapter gives d(e, axis)
(axis 0 = u, 1 = v, 2 = x; the Killing directions 3, 4 differentiate to zero), inv(e) and zero tests.  Structural zeros
are None.  Two rings are provided: exact jets over Fractions (Jet, for identity checks) and, in hier.py, arb jets.
Tensors are 5x5 (x5) nested lists; the G-invariant symmetric class has the eight components
uu uv vv ux vx xx 11 22 (indices (0,0) (0,1) (1,1) (0,2) (1,2) (2,2) (3,3) (4,4))."""
from fractions import Fraction
import itertools, random

COMP8 = [(0, 0), (0, 1), (1, 1), (0, 2), (1, 2), (2, 2), (3, 3), (4, 4)]
NAMES8 = ['uu', 'uv', 'vv', 'ux', 'vx', 'xx', '11', '22']
R5 = range(5)


# ------------------------------------------------------------------ None-aware arithmetic
def add(*xs):
    s = None
    for x in xs:
        if x is None:
            continue
        s = x if s is None else s + x
    return s


def mul(*xs):
    p = 1
    for x in xs:
        if x is None:
            return None
        p = x * p if not isinstance(p, int) else (x if p == 1 else x * p)
    return p


def neg(x):
    return None if x is None else -x


def sc(c, x):
    return None if x is None else x * c


# ------------------------------------------------------------------ exact jets
class Jet:
    """truncated Taylor polynomial in (u, v, x) about a point, total order <= N, Fraction coefficients"""
    __slots__ = ('c',)
    N = 2

    def __init__(self, c):
        self.c = c

    def __add__(s, o):
        if isinstance(o, Jet):
            r = dict(s.c)
            for k, v in o.c.items():
                r[k] = r.get(k, 0) + v
            return Jet(r)
        r = dict(s.c)
        r[(0, 0, 0)] = r.get((0, 0, 0), 0) + o
        return Jet(r)
    __radd__ = __add__

    def __neg__(s):
        return Jet({k: -v for k, v in s.c.items()})

    def __sub__(s, o):
        return s + (-o)

    def __rsub__(s, o):
        return (-s) + o

    def __mul__(s, o):
        if not isinstance(o, Jet):
            if isinstance(o, Fraction) and s.c and not isinstance(next(iter(s.c.values())), (Fraction, int)):
                o = _coerce(o)
            return Jet({k: v * o for k, v in s.c.items()})
        r = {}
        N = Jet.N
        for k1, a in s.c.items():
            n1 = sum(k1)
            for k2, b in o.c.items():
                if n1 + sum(k2) > N:
                    continue
                k = (k1[0] + k2[0], k1[1] + k2[1], k1[2] + k2[2])
                r[k] = r.get(k, 0) + a * b
        return Jet(r)
    __rmul__ = __mul__

    def val(s):
        return s.c.get((0, 0, 0), 0)


def _coerce(q):
    from flint import arb
    return arb(q.numerator) / q.denominator


class JetRing:
    @staticmethod
    def d(e, ax):
        if e is None or ax >= 3:
            return None
        r = {}
        for k, v in e.c.items():
            if k[ax] > 0:
                kk = list(k)
                kk[ax] -= 1
                r[tuple(kk)] = v * k[ax]
        return Jet(r) if r else None

    @staticmethod
    def inv(e):
        a0 = e.val()
        t = Jet({k: -v / a0 for k, v in e.c.items() if k != (0, 0, 0)})        # t = -(e - a0)/a0
        one = a0 / a0
        s = Jet({(0, 0, 0): one})
        p = Jet({(0, 0, 0): one})
        for _ in range(Jet.N):
            p = p * t
            s = s + p
        return Jet({k: v / a0 for k, v in s.c.items()})


    @staticmethod
    def exp(e):
        a0 = e.val()
        t = Jet({k: v for k, v in e.c.items() if k != (0, 0, 0)})
        s = Jet({(0, 0, 0): a0 / a0})
        p = Jet({(0, 0, 0): a0 / a0})
        f = 1
        for n in range(1, Jet.N + 1):
            p = p * t
            f *= n
            s = s + Jet({k: v / f for k, v in p.c.items()})
        return s * a0.exp()


def rand_jet(rng, scale=Fraction(1, 4), base=None, N=2, den=8):
    c = {}
    for i in range(N + 1):
        for j in range(N + 1 - i):
            for k in range(N + 1 - i - j):
                c[(i, j, k)] = Fraction(rng.randint(-den, den), den) * scale
    if base is not None:
        c[(0, 0, 0)] = Fraction(base)
    return Jet(c)


# ------------------------------------------------------------------ tensors
def sym8(vals):
    """8 components -> symmetric 5x5 (None where absent)"""
    g = [[None] * 5 for _ in R5]
    for (a, b), v in zip(COMP8, vals):
        g[a][b] = v
        g[b][a] = v
    return g


def tadd(A, B, s=1):
    return [[add(A[i][j], sc(s, B[i][j])) for j in R5] for i in R5]


def inverse(g, R):
    """inverse of a G-invariant metric: the (u, v, x) block by the adjugate, the Killing block diagonally"""
    m = [[g[i][j] for j in range(3)] for i in range(3)]

    def det2(a, b, c, d):
        return add(mul(a, d), neg(mul(b, c)))
    cof = [[None] * 3 for _ in range(3)]
    for i in range(3):
        for j in range(3):
            r = [k for k in range(3) if k != i]
            c = [k for k in range(3) if k != j]
            dd = det2(m[r[0]][c[0]], m[r[0]][c[1]], m[r[1]][c[0]], m[r[1]][c[1]])
            cof[i][j] = dd if (i + j) % 2 == 0 else neg(dd)
    det = add(*(mul(m[0][j], cof[0][j]) for j in range(3)))
    idet = R.inv(det)
    gi = [[None] * 5 for _ in R5]
    for i in range(3):
        for j in range(3):
            gi[i][j] = mul(cof[j][i], idet)
    gi[3][3] = R.inv(g[3][3])
    gi[4][4] = R.inv(g[4][4])
    return gi


def dmetric(g, R):
    """dg[l][a][b] = d_l g_ab"""
    return [[[R.d(g[a][b], l) for b in R5] for a in R5] for l in R5]


def christoffel(g, gi, R, dg=None):
    dg = dg or dmetric(g, R)
    low = [[[add(dg[a][n][b], dg[b][n][a], neg(dg[n][a][b])) for b in R5] for a in R5] for n in R5]   # 2 Gamma_{n a b}
    G = [[[None] * 5 for _ in R5] for _ in R5]
    for m in R5:
        for a in R5:
            for b in range(a, 5):
                s = add(*(mul(gi[m][n], low[n][a][b]) for n in R5))
                s = sc(Fraction(1, 2), s)
                G[m][a][b] = s
                G[m][b][a] = s
    return G


def ricci(G, R):
    """Ric_ab = d_m G^m_ab - d_b G^m_ma + G^m_mn G^n_ab - G^m_bn G^n_ma"""
    tr = [add(*(G[m][m][a] for m in R5)) for a in R5]
    Ric = [[None] * 5 for _ in R5]
    for a in R5:
        for b in range(a, 5):
            s = add(*(R.d(G[m][a][b], m) for m in R5), neg(R.d(tr[a], b)),
                    *(mul(tr[n], G[n][a][b]) for n in R5),
                    neg(add(*(mul(G[m][b][n], G[n][m][a]) for m in R5 for n in R5))))
            Ric[a][b] = s
            Ric[b][a] = s
    return Ric


def riemann(G, R):
    """Rm[r][s][m][n] = R^r_{s m n} = d_m G^r_ns - d_n G^r_ms + G^r_ml G^l_ns - G^r_nl G^l_ms"""
    Rm = [[[[None] * 5 for _ in R5] for _ in R5] for _ in R5]
    for r in R5:
        for s in R5:
            for m in R5:
                for n in range(m + 1, 5):
                    t = add(R.d(G[r][n][s], m), neg(R.d(G[r][m][s], n)),
                            *(mul(G[r][m][l], G[l][n][s]) for l in R5),
                            neg(add(*(mul(G[r][n][l], G[l][m][s]) for l in R5))))
                    Rm[r][s][m][n] = t
                    Rm[r][s][n][m] = neg(t)
    return Rm


def E_reduced(g, gh, R, parts=False):
    """E = -2 Ric^W(g) with background gh (eq:tl5-wg-def)"""
    gi = inverse(g, R)
    ghi = inverse(gh, R)
    G = christoffel(g, gi, R)
    Gh = christoffel(gh, ghi, R)
    Ric = ricci(G, R)
    C = [[[add(G[m][a][b], neg(Gh[m][a][b])) for b in R5] for a in R5] for m in R5]
    U = [add(*(mul(gi[a][b], C[m][a][b]) for a in R5 for b in R5)) for m in R5]
    DU = [[add(R.d(U[l], b), *(mul(Gh[l][b][s], U[s]) for s in R5)) for l in R5] for b in R5]   # DU[b][l] = D_b U^l
    E = [[None] * 5 for _ in R5]
    for a in R5:
        for b in range(a, 5):
            gt = add(*(mul(g[a][l], DU[b][l]) for l in R5), *(mul(g[b][l], DU[a][l]) for l in R5))
            e = add(sc(-2, Ric[a][b]), gt)
            E[a][b] = e
            E[b][a] = e
    if parts:
        return E, {'gi': gi, 'ghi': ghi, 'G': G, 'Gh': Gh, 'Ric': Ric, 'U': U}
    return E


# ------------------------------------------------------------------ the pieces of lem:tl5-hf-reduced
def Dh1(h, Gh, R):
    """Dh[l][a][b] = (D-hat_l h)_ab"""
    return [[[add(R.d(h[a][b], l), neg(add(*(mul(Gh[r][l][a], h[r][b]) for r in R5))),
                  neg(add(*(mul(Gh[r][l][b], h[a][r]) for r in R5)))) for b in R5] for a in R5] for l in R5]


def Dh2(Dh, Gh, R):
    """DDh[l][s][a][b] = (D-hat_l D-hat_s h)_ab"""
    out = [[[[None] * 5 for _ in R5] for _ in R5] for _ in R5]
    for l in R5:
        for s in R5:
            for a in R5:
                for b in range(a, 5):
                    t = add(R.d(Dh[s][a][b], l),
                            neg(add(*(mul(Gh[r][l][s], Dh[r][a][b]) for r in R5))),
                            neg(add(*(mul(Gh[r][l][a], Dh[s][r][b]) for r in R5))),
                            neg(add(*(mul(Gh[r][l][b], Dh[s][a][r]) for r in R5))))
                    out[l][s][a][b] = t
                    out[l][s][b][a] = t
    return out


def raise2(T, gi):
    """T^{ab} = gi^{ac} gi^{bd} T_cd"""
    A = [[add(*(mul(gi[a][c], T[c][b]) for c in R5)) for b in R5] for a in R5]
    return [[add(*(mul(A[a][d], gi[b][d]) for d in R5)) for b in R5] for a in R5]


def chapter_pieces(gh, h, R, drop=None):
    """the right side of eq:tl5-hf-n term by term.  drop: a name of a q-group or c-term to omit (negative control)"""
    g = tadd(gh, h)
    gi = inverse(g, R)
    ghi = inverse(gh, R)
    H = tadd(gi, ghi, -1)
    Gh = christoffel(gh, ghi, R)
    Rm = riemann(Gh, R)
    Rich = [[add(*(Rm[r][s][r][n] for r in R5)) for n in R5] for s in R5]
    Dh = Dh1(h, Gh, R)
    DDh = Dh2(Dh, Gh, R)
    # L-hat h = box h + 2 R-cal h
    box = [[add(*(mul(ghi[l][m], DDh[l][m][a][b]) for l in R5 for m in R5)) for b in R5] for a in R5]
    hup = raise2(h, ghi)                                                   # h^{mu nu}
    Rlow = [[[[add(*(mul(gh[r][l], Rm[l][s][m][n]) for l in R5)) for n in R5] for m in R5] for s in R5] for r in R5]
    Rh = [[add(*(mul(Rlow[a][m][b][n], hup[m][n]) for m in R5 for n in R5)) for b in R5] for a in R5]
    hmix = [[add(*(mul(ghi[r][c], h[c][b]) for c in R5)) for b in R5] for r in R5]        # h^r_b
    Ricmix = [[add(*(mul(ghi[r][c], Rich[c][b]) for c in R5)) for b in R5] for r in R5]   # Ric^r_b
    Rcal = [[add(Rh[a][b], sc(Fraction(-1, 2), add(*(mul(Rich[a][r], hmix[r][b]) for r in R5),
                                                     *(mul(h[a][r], Ricmix[r][b]) for r in R5)))) for b in R5] for a in R5]
    Lh = [[add(box[a][b], sc(2, Rcal[a][b])) for b in R5] for a in R5]
    # N(h)
    HDD = [[add(*(mul(H[l][s], DDh[l][s][a][b]) for l in R5 for s in R5)) for b in R5] for a in R5]

    def cH(Hm, groups=None):
        out = [[None] * 5 for _ in R5]
        for a in R5:
            for b in R5:
                tg = {}
                for l in R5:
                    for s in R5:
                        if Hm[l][s] is None:
                            continue
                        five = {'c1': add(*(mul(Rm[r][b][l][a], h[r][s]) for r in R5)),
                                'c2': add(*(mul(Rm[r][s][l][a], h[b][r]) for r in R5)),
                                'c3': add(*(mul(Rm[r][a][l][b], h[r][s]) for r in R5)),
                                'c4': add(*(mul(Rm[r][s][l][b], h[a][r]) for r in R5)),
                                'c5': add(*(mul(Rm[r][l][a][b], h[r][s]) for r in R5))}
                        for k, t in five.items():
                            tg[k] = add(tg.get(k), mul(Hm[l][s], t))
                tg = {k: sc(Fraction(-1, 2), t) for k, t in tg.items()}
                if groups is not None:
                    for k, t in tg.items():
                        groups.setdefault(k, [[None] * 5 for _ in R5])[a][b] = t
                out[a][b] = add(*(t for k, t in tg.items() if k != drop))
        return out
    cgroups = {}
    cHh = cH(H, cgroups)
    K = [[[sc(Fraction(1, 2), add(Dh[m][s][n], Dh[n][s][m], neg(Dh[s][m][n]))) for n in R5] for m in R5] for s in R5]
    Cc = [[[add(*(mul(gi[l][s], K[s][m][n]) for s in R5)) for n in R5] for m in R5] for l in R5]
    Dgi = [[[neg(add(*(mul(gi[l][m], gi[s][n], Dh[k][m][n]) for m in R5 for n in R5))) for s in R5] for l in R5]
           for k in R5]                                                     # Dgi[k][l][s] = D_k g^{ls}
    U = [add(*(mul(gi[l][s], gi[m][n], K[s][m][n]) for s in R5 for m in R5 for n in R5)) for l in R5]
    q = [[None] * 5 for _ in R5]
    qgroups = {}
    for a in R5:
        for b in R5:
            q1 = add(*(mul(Dgi[l][l][s], K[s][a][b]) for l in R5 for s in R5))
            q2 = sc(Fraction(-1, 2), add(*(mul(Dgi[b][l][s], Dh[a][l][s]) for l in R5 for s in R5)))
            q3 = add(*(mul(Cc[l][l][s], Cc[s][a][b]) for l in R5 for s in R5))
            q4 = neg(add(*(mul(Cc[l][b][s], Cc[s][l][a]) for l in R5 for s in R5)))
            q5 = sc(Fraction(-1, 2), add(*(mul(Dgi[b][m][n], K[a][m][n]) for m in R5 for n in R5),
                                         *(mul(Dgi[a][m][n], K[b][m][n]) for m in R5 for n in R5)))
            q6 = sc(Fraction(1, 2), add(*(mul(add(Dh[b][a][l], Dh[a][b][l]), U[l]) for l in R5)))
            grp = {'q1': q1, 'q2': q2, 'q3': q3, 'q4': q4, 'q5': q5, 'q6': q6}
            for k, t in grp.items():
                qgroups.setdefault(k, [[None] * 5 for _ in R5])[a][b] = t
            q[a][b] = add(*(t for k, t in grp.items() if k != drop))
    Nh = [[add(HDD[a][b], sc(-2, cHh[a][b]), sc(-2, q[a][b])) for b in R5] for a in R5]
    return {'Rich': Rich, 'Lh': Lh, 'Nh': Nh, 'box': box, 'Rcal': Rcal, 'cH': cHh, 'q': q, 'HDD': HDD,
            'cghi': cH(ghi), 'H': H, 'gi': gi, 'qg': qgroups, 'cg': cgroups}


def val(e):
    return 0 if e is None else e.val()


def lhat(gh, h, R, ghi=None, Gh=None):
    """L-hat h = box-hat h + 2 R-cal-hat h (lem:tl5-wg-linear (b)) alone; D-hat D-hat h only for the (l, s) with
    ghat^{ls} != 0.  Generic: h may be a tensor of linear forms (lin.py) to extract the coefficients."""
    ghi = ghi or inverse(gh, R)
    Gh = Gh or christoffel(gh, ghi, R)
    Dh = Dh1(h, Gh, R)
    pairs = [(l, s) for l in R5 for s in R5 if ghi[l][s] is not None]
    box = [[None] * 5 for _ in R5]
    for (l, s) in pairs:
        for a in R5:
            for b in range(a, 5):
                t = add(R.d(Dh[s][a][b], l),
                        neg(add(*(mul(Gh[r][l][s], Dh[r][a][b]) for r in R5))),
                        neg(add(*(mul(Gh[r][l][a], Dh[s][r][b]) for r in R5))),
                        neg(add(*(mul(Gh[r][l][b], Dh[s][a][r]) for r in R5))))
                box[a][b] = add(box[a][b], mul(ghi[l][s], t))
    for a in R5:
        for b in range(a):
            box[a][b] = box[b][a]
    Rm = riemann(Gh, R)
    Rich = [[add(*(Rm[r][s][r][n] for r in R5)) for n in R5] for s in R5]
    hup = raise2(h, ghi)
    Rlow = [[[[add(*(mul(gh[r][l], Rm[l][s][m][n]) for l in R5)) for n in R5] for m in R5] for s in R5] for r in R5]
    hmix = [[add(*(mul(ghi[r][c], h[c][b]) for c in R5)) for b in R5] for r in R5]
    Ricmix = [[add(*(mul(ghi[r][c], Rich[c][b]) for c in R5)) for b in R5] for r in R5]
    out = [[None] * 5 for _ in R5]
    for a in R5:
        for b in range(a, 5):
            Rh = add(*(mul(Rlow[a][m][b][n], hup[m][n]) for m in R5 for n in R5))
            rc = sc(Fraction(-1, 2), add(*(mul(Rich[a][r], hmix[r][b]) for r in R5),
                                         *(mul(h[a][r], Ricmix[r][b]) for r in R5)))
            out[a][b] = add(box[a][b], sc(2, add(Rh, rc)))
            out[b][a] = out[a][b]
    return out
