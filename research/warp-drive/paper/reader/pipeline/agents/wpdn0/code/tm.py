"""tm.py -- WP-DN0 task B3': Taylor models in xi on N0 for the sources S3 and S4 (LEMMAS fixed D3'') and their
x-derivatives, by interval arithmetic (python-flint arb) from the first-row integers (caseio.py) and the generated
formulas (derive.py -> gen_n0.py).  No input is taken from a cell certificate.

Representation.  On a sub-box X = [xc - w, xc + w] of an xi-element i, a function f(xi, x) is held as
    f(xc + tau, x) = sum_{j <= K} sum_k c_jk tau^j T_k(x) + r(tau, x),   |r| <= eps  on X x [-1, 1],
an arb_mat c ((K+1) x MX) and an arb eps.  Since |T_k| <= 1, sup |f| <= sum_jk |c_jk| w^j + eps.

Jets.  rho_F = sum_i chi_i G^F_i1(t_i, sigma0, x) at v = 1/2.  On a sub-box of element i the jet of G_i alone is exact
in tau (a polynomial of degree Nt); its truncation to degree K carries the exact tail sum_{j>K} |p_jk| w^j.  x-derivatives
are taken exactly on the Chebyshev modes before truncation; d_u = (dxi/du) d_xi with dxi/du a seed series.
Seed coefficients A(R_s, u) are arb_series in tau at the thin centre; the remainder of the degree-K truncation is
bounded by lagrange_rem: for an order N in K+1 .. K+TAIL_M+1, sum_{K<j<N} |c_j(xc)| w^j + |c_N(X)| w^N, where c_N(X) is
coefficient N of the same series at a thick centre (an enclosure of f^(N)(xi)/N!), bounded as the largest over THICK_P
pieces covering X; the least over N.
(Taking N = K+1 alone, as v2 did, is valid but loose: the thick recurrence over-encloses c_(K+1) by ~15 orders.)

S4 = sum_i chi_i S4[G_i] + sum_b Phi_b'(xi)/(2 d) (dxi/du) L_u[G_(b+1) - G_b], where S4[G] is S4 with rho = G and L_u
collects the terms of S4 whose jet carries one u-derivative (applied to the undifferentiated difference).  Off the blend
windows only one chi_i is nonzero and the first sum is S4[G_i]; on a window |sum chi_i S4[G_i]| <= max_i |S4[G_i]|.
"""
import os, sys, math, pickle, time
from fractions import Fraction as Fr
from flint import arb, arb_mat, arb_series, ctx
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import seed, caseio

FIELDS = ('R', 'm', 'n', 'W', 's')


def A(q):
    if isinstance(q, Fr):
        return arb(q.numerator)/q.denominator
    return seed.A(q)


def ub(x):
    """an exact arb upper bound of |x|"""
    return x.abs_upper()


# ---------------------------------------------------------------- Chebyshev machinery in the x-mode space
_DX = {}


def dx_matrix(MX):
    """D with (c D)_k = coefficients of d/dx sum c_k T_k (row vector convention: P (rows tau, cols k) times D)."""
    if MX in _DX:
        return _DX[MX]
    D = arb_mat(MX, MX)
    # T_k' = sum_{m < k, k-m odd} 2k T_m  (halved for m = 0)
    for k in range(1, MX):
        for m in range(k - 1, -1, -2):
            D[k, m] = arb(2*k) if m > 0 else arb(k)
    _DX[MX] = D
    return D


_XQ = {}


def xmul_matrix(MX, q):
    """multiplication by x^q in the mode space (MX x MX; the caller keeps MX large enough that nothing is lost)."""
    if (MX, q) in _XQ:
        return _XQ[(MX, q)]
    X1 = arb_mat(MX, MX)
    for k in range(MX):
        if k == 0:
            if MX > 1:
                X1[0, 1] = arb(1)
        else:
            X1[k, k - 1] += arb(1)/2
            if k + 1 < MX:
                X1[k, k + 1] += arb(1)/2
    M = arb_mat(MX, MX)
    for k in range(MX):
        M[k, k] = arb(1)
    for _ in range(q):
        M = M*X1
    _XQ[(MX, q)] = M
    return M


def cheb_taylor_matrix(tc, N):
    """T[j][a] = coefficient of s^j in T_a(tc + s), a, j = 0..N, as an arb_mat (rows j, cols a)."""
    n = N + 1
    assert n <= ctx.cap, ('series cap', ctx.cap, n)          # seed.py raises flint's cap (default 10)
    s = arb_series([tc, 1], prec=n)
    cols = [arb_series([1], prec=n), s]
    for a in range(1, N):
        cols.append(2*s*cols[a] - cols[a - 1])
    M = arb_mat(n, n)
    assert len(cols[-1].coeffs()) == n
    for a in range(n):
        cf = cols[a].coeffs()
        for j in range(min(len(cf), n)):
            M[j, a] = cf[j]
    return M


# ---------------------------------------------------------------- the case's data
class Case(object):
    def __init__(self, case, pkl):
        self.name = case
        self.L = caseio.layout(case)
        self.data = pickle.load(open(pkl, 'rb'))
        self.pkl = pkl
        self.elems = sorted({i for (i, F) in self.data['blocks']})
        b0 = self.data['blocks'][(1, 'R')]
        self.Nt = max(B['Nt'] for B in self.data['blocks'].values())
        self.M = max(B['M'] for B in self.data['blocks'].values())
        self.MX = self.M + 8
        self._C = {}

    def Cmat(self, i, F, iv, ix=0):
        """(Nt+1) x MX arb_mat of the integers of d_x^ix G (iv = 0) or d_sigma d_x^ix G (iv = 1), and DEN"""
        key = (i, F, iv, ix)
        if key not in self._C:
            if ix > 0:
                M0, den = self.Cmat(i, F, iv, ix - 1)
                self._C[key] = (M0*dx_matrix(self.MX), den)
            else:
                B = self.data['blocks'][(i, F)]
                C = B['C0'] if iv == 0 else B['C1']
                Mt = arb_mat(self.Nt + 1, self.MX)
                for a, row in C.items():
                    for k, val in row.items():
                        Mt[a, k] = arb(val)
                self._C[key] = (Mt, B['den'])
        return self._C[key]

    def l1(self, i, F, iv, ix=0):
        """rigorous sup over t, x in [-1,1]^2 of |d_x^ix G| (iv = 0) or |d_sigma d_x^ix G| (iv = 1): sum |C| T_k^(ix)(1)/den"""
        B = self.data['blocks'][(i, F)]
        C = B['C0'] if iv == 0 else B['C1']
        tot = 0
        for a, row in C.items():
            for k, val in row.items():
                tot += abs(val)*tk_deriv_at1(k, ix)
        return arb(tot)/B['den']


def tk_deriv_at1(k, j):
    """T_k^(j)(1) = prod_{i<j} (k^2 - i^2)/(2i+1)  (the max of |T_k^(j)| on [-1, 1]); exact Fraction -> int ceiling"""
    v = Fr(1)
    for i in range(j):
        v *= Fr(k*k - i*i, 2*i + 1)
    return v


# ---------------------------------------------------------------- Taylor models
class TM(object):
    __slots__ = ('c', 'eps')

    def __init__(self, c, eps):
        self.c, self.eps = c, eps

    def sup(self, w):
        tot = arb(0)
        wp = arb(1)
        K = self.c.nrows()
        for j in range(K):
            rowsum = arb(0)
            for k in range(self.c.ncols()):
                rowsum += ub(self.c[j, k])
            tot += rowsum*wp
            wp *= w
        return tot + self.eps

    def __add__(self, o):
        return TM(self.c + o.c, self.eps + o.eps)

    def __sub__(self, o):
        return TM(self.c - o.c, self.eps + o.eps)


def poly_tm(P, K, w):
    """truncate a full tau-polynomial array P (rows j = 0..N) to K+1 rows; eps = sum_{j>K,k} |p_jk| w^j."""
    N1, MX = P.nrows(), P.ncols()
    c = arb_mat(K + 1, MX)
    for j in range(min(K + 1, N1)):
        for k in range(MX):
            c[j, k] = P[j, k]
    eps = arb(0)
    wp = w**(K + 1)
    for j in range(K + 1, N1):
        s = arb(0)
        for k in range(MX):
            s += ub(P[j, k])
        eps += s*wp
        wp *= w
    return TM(c, eps)


TAIL_M = 28        # thin orders K+1 .. K+TAIL_M carried before the thick (Lagrange) coefficient
THICK_P = 16       # the thick box is split into THICK_P pieces and |c_N(X)| bounded by the largest piece (diag4.py:
                   # on 1DA box 0 the bound falls from 7e-20 at P = 1 to the thin-tail floor 8e-32 at P = 16)


def thick_pieces(lo, hi, P):
    """P closed pieces covering [lo, hi] (Fractions), as arb intervals."""
    out = []
    for p in range(P):
        a_ = A(lo + (hi - lo)*p/P)
        b_ = A(lo + (hi - lo)*(p + 1)/P)
        out.append(a_.union(b_))
    return out


def max_abs_coeffs(series_list, n):
    """per order N < n, the largest exact upper bound of |c_N| over a list of arb_series (a cover of X)."""
    mx = [arb(0)]*n
    for sr in series_list:
        cf = sr.coeffs()
        assert len(cf) == n, ('series length', len(cf), n)
        for N in range(n):
            u_ = cf[N].abs_upper()
            if u_ > mx[N]:
                mx[N] = u_
    return mx


def lagrange_rem(tc_thin, tc_thick, K, w):
    """an exact arb bound of sup_{|tau| <= w} |f(xc + tau) - sum_{j <= K} c_j(xc) tau^j|.  For each N with
    K < N < len(tc_thick) and N - 1 < len(tc_thin), Taylor's theorem with the Lagrange remainder of order N gives
    sum_{K<j<N} |c_j(xc)| w^j + |c_N(X)| w^N, c_N(X) enclosing f^(N)(xi)/N! for every xi in X; each is a valid bound
    and the least upper endpoint is returned."""
    best = None
    acc = arb(0)
    wp = w**(K + 1)
    for N in range(K + 1, len(tc_thick)):
        cand = ub(acc + ub(tc_thick[N])*wp)
        if best is None or cand < best:
            best = cand
        if N >= len(tc_thin):
            break
        acc += ub(tc_thin[N])*wp
        wp *= w
    return best if best is not None else arb(0)


def series_tm(fn_series, lo, hi, K):
    """a seed coefficient as a TM on [lo, hi] (Fractions): thin series at the centre and the remainder by lagrange_rem
    with the thick coefficients bounded over THICK_P pieces."""
    xc, w = A((lo + hi)/2), A((hi - lo)/2)
    thin = fn_series(seed.seed_xi_series(xc, K + TAIL_M))
    thick = [fn_series(seed.seed_xi_series(X, K + TAIL_M + 1)) for X in thick_pieces(lo, hi, THICK_P)]
    cf = thin.coeffs()
    a = [cf[j] if j < len(cf) else arb(0) for j in range(K + 1)]
    return a, lagrange_rem(cf, max_abs_coeffs(thick, K + TAIL_M + 2), K, w)


def arb_ball(c, r):
    return (c - r).union(c + r)


def mul_series_tm(a, ea, P, w):
    """(sum a_j tau^j + r_a) * P  ->  TM, P a TM; truncation of degrees > K bounded."""
    K = P.c.nrows() - 1
    MX = P.c.ncols()
    TL = arb_mat(K + 1, K + 1)
    TU = arb_mat(K, K + 1) if K > 0 else None
    for r in range(K + 1):
        for cc in range(r + 1):
            TL[r, cc] = a[r - cc]
    for r in range(K):
        for cc in range(K + 1):
            d = K + 1 + r - cc
            if 0 <= d <= K:
                TU[r, cc] = a[d]
    c = TL*P.c
    trunc = arb(0)
    if TU is not None:
        hi = TU*P.c
        wp = w**(K + 1)
        for r in range(K):
            s = arb(0)
            for k in range(MX):
                s += ub(hi[r, k])
            trunc += s*wp
            wp *= w
    supa = arb(0)
    wp = arb(1)
    for j in range(K + 1):
        supa += ub(a[j])*wp
        wp *= w
    supa += ea
    supP = P.sup(w)
    return TM(c, ea*supP + supa*P.eps + trunc)


def xmul_tm(T, q, MX):
    if q == 0:
        return T
    return TM(T.c*xmul_matrix(MX, q), T.eps)


# ---------------------------------------------------------------- generated formulas
_TERMS = {}
_GU = None


def gen_u():
    """derive3.py's tables (gen_u.py): the angular block in the regular variables U1, U2, U3"""
    global _GU
    if _GU is None:
        import importlib.util
        spec = importlib.util.spec_from_file_location('gen_u', os.path.join(HERE, 'gen_u.py'))
        m = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(m)
        _GU = m
    return _GU


def terms(name):
    """table name -> {comp: [(jet, q, compiled fn)]}; names ending in U are read from gen_u.py"""
    if name not in _TERMS:
        G = gen_u() if name.endswith('U') else seed._gen()
        T = getattr(G, name)
        out = {}
        for comp, lst in T.items():
            out[comp] = [(jet, q, seed.compile_expr(ex)) for (jet, q, ex) in lst]
        _TERMS[name] = out
    return _TERMS[name]


def parse_jet(name):
    # 'J_F_v{iv}_u{iu}_x{ix}'
    _, F, v_, u_, x_ = name.split('_')
    return F, int(v_[1:]), int(u_[1:]), int(x_[1:])


# ---------------------------------------------------------------- per sub-box evaluation
class SubBox(object):
    def __init__(self, case, i, lo, hi, K):
        self.case, self.i, self.K = case, i, K
        self.lo, self.hi = lo, hi                       # Fractions (dyadic)
        self.xc = A((lo + hi)/2)
        self.w = A((hi - lo)/2)
        m, h = case.L['mh'][i - 1]
        self.m, self.h = A(m), A(h)
        self.hv = A(case.L['hv'])
        self._full = {}
        self._T = None
        self._others = {}
        self._ser = None

    def series(self):
        """seed series in tau at the thin centre (K+TAIL_M+1 terms) and over each of THICK_P pieces of the box
        (K+TAIL_M+2 terms), computed once"""
        if self._ser is None:
            self._ser = (seed.seed_xi_series(self.xc, self.K + TAIL_M),
                         [seed.seed_xi_series(X, self.K + TAIL_M + 1) for X in thick_pieces(self.lo, self.hi, THICK_P)])
        return self._ser

    def coef_tm(self, fn):
        """a seed coefficient fn(series dict) as (a_0..a_K, remainder bound) on this sub-box (lagrange_rem)"""
        thin, thick = self.series()
        v_thin = fn(thin)
        if not hasattr(v_thin, 'coeffs'):          # a constant coefficient (no R_s or u in it): a plain arb
            return [arb(v_thin)] + [arb(0)]*self.K, arb(0)
        cf = v_thin.coeffs()
        assert len(cf) == self.K + TAIL_M + 1, ('series length', len(cf))
        a = [cf[j] for j in range(self.K + 1)]
        tc = max_abs_coeffs([fn(T) for T in thick], self.K + TAIL_M + 2)
        return a, lagrange_rem(cf, tc, self.K, self.w)

    def tmat(self):
        if self._T is None:
            tc = (self.xc - self.m)/self.h
            Tm = cheb_taylor_matrix(tc, self.case.Nt)
            hinv = 1/self.h
            sc = arb(1)
            for j in range(Tm.nrows()):
                for a in range(Tm.ncols()):
                    Tm[j, a] = Tm[j, a]*sc
                sc *= hinv
            self._T = Tm
        return self._T

    def full(self, F, iv, ix, dtau=0, elem=None):
        """the full tau-polynomial (rows j) of d_tau^dtau d_x^ix d_v^iv G^F_elem(t(xc + tau), sigma0, x) at v = 1/2."""
        e = self.i if elem is None else elem
        key = (e, F, iv, ix, dtau)
        if key in self._full:
            return self._full[key]
        if dtau:
            P0 = self.full(F, iv, ix, dtau - 1, e)
            N1, MX = P0.nrows(), P0.ncols()
            P = arb_mat(N1, MX)
            for j in range(N1 - 1):
                for k in range(MX):
                    P[j, k] = P0[j + 1, k]*(j + 1)
        elif e == self.i:
            C, den = self.case.Cmat(e, F, iv, ix)
            fac = arb(1)/den
            if iv == 1:
                fac = fac/self.hv
            P = (self.tmat()*C)*fac
        else:
            if e not in self._others:
                self._others[e] = SubBox(self.case, e, self.lo, self.hi, self.K)
            P = self._others[e].full(F, iv, ix, 0)
        self._full[key] = P
        return P

    def jet_tm(self, F, iv, ix, dtau=0, elem=None):
        return poly_tm(self.full(F, iv, ix, dtau, elem), self.K, self.w)

    def source(self, table, comp, dx=0, elem=None, only_u=False, diff=None):
        """TM of the normalised component comp of a generated source table (S3N, S4N) on this sub-box with rho = G_elem,
        or its d_x (dx = 1).  only_u: keep only the terms whose jet carries a u-derivative, with the u-derivative removed
        and applied as the factor dxi/du (for the blend correction); diff = (b, b+1) evaluates on G_(b+1) - G_b."""
        K, w, MX = self.K, self.w, self.case.MX
        tot = TM(arb_mat(K + 1, MX), arb(0))
        for (jet, q, fn) in terms(table).get(comp, []):
            F, iv, iu, ix = parse_jet(jet)
            if only_u and iu == 0:
                continue
            assert iu <= 1, jet
            def coef_series(S, fn=fn, iu=iu, only_u=only_u):
                val = fn(S['R'], S['u'], arb(0))
                if iu == 1:
                    val = val*S['dxidu']
                return val
            a, ea = self.coef_tm(coef_series)
            for (qq, dxx, mult) in ([(q, 0, 1)] if dx == 0 else [(q, 1, 1)] + ([(q - 1, 0, q)] if q > 0 else [])):
                dt = iu if not only_u else 0
                if diff is None:
                    J = self.jet_tm(F, iv, ix + dxx, dt, elem)
                else:
                    J = self.jet_tm(F, iv, ix + dxx, dt, diff[1]) - self.jet_tm(F, iv, ix + dxx, dt, diff[0])
                term = xmul_tm(mul_series_tm(a, ea, J, w), qq, MX)
                if mult != 1:
                    term = TM(term.c*arb(mult), term.eps*mult)
                tot = tot + term
        return tot


# ---------------------------------------------------------------- the blend
def Phi_prime_sup(n=4096):
    """rigorous sup over s in (0,1) of Phi'(s), Phi(s) = 1/(1 + e^q), q = 1/s - 1/(1-s), Phi' = q'/(4 cosh^2(q/2)) with
    q' = 1/s^2 + 1/(1-s)^2: interval evaluation on n pieces; on the two end pieces (s <= 1/n or s >= 1 - 1/n),
    Phi' <= (n^2 + 4) e^(-(n-2)) since |q| >= n - n/(n-1) >= n - 2 there and 4 cosh^2(q/2) >= e^|q|."""
    best = (arb(n)**2 + 4)*(-(arb(n) - 2)).exp()
    for k in range(1, n - 1):
        S = (arb(k)/n).union(arb(k + 1)/n)
        qv = 1/S - 1/(1 - S)
        dq = 1/(S*S) + 1/((1 - S)*(1 - S))
        val = dq/(4*((qv/2).cosh())**2)
        if val.upper() > best.upper():
            best = val
    return arb(best.upper())


def windows(case):
    L = case.L
    return [(Fr(c) - L['d'], Fr(c) + L['d']) for c in L['cuts']]


def xi_star(case):
    return seed.xi_of_u(A(case.L['ustar']))


def dyadic_up(x, bits=20):
    return Fr(math.ceil(float(x.upper())*2**bits), 2**bits)


def dyadic_down(x, bits=20):
    return Fr(math.floor(float(x.lower())*2**bits), 2**bits)


def subboxes(case, wmax):
    """list of (element, lo, hi, kind): kind 'pure' (one chi = 1) or ('win', b) for blend window b (between elements b,
    b+1).  Covers [xi_lo, xi*] with xi_lo <= xi0 (the first box's start)."""
    L = case.L
    xs = dyadic_up(xi_star(case))
    xlo = Fr(L['xi'][0][0])
    assert seed.xi_of_u(-10).lower() > A(xlo).upper()
    wins = windows(case)
    out = []
    n = len(L['xi'])
    # pieces: [xlo, w1lo], [w1lo, w1hi] (window 1), [w1hi, w2lo], ... , [w_last_hi, xs]
    cuts = [xlo]
    kinds = []
    for b, (a_, b_) in enumerate(wins, 1):
        cuts += [a_, b_]
    cuts.append(xs)
    for p in range(len(cuts) - 1):
        lo, hi = cuts[p], cuts[p + 1]
        if p % 2 == 0:
            elem = p//2 + 1
            kind = 'pure'
        else:
            elem = (p + 1)//2
            kind = ('win', elem)
        npc = max(1, math.ceil(float(hi - lo)/(2*wmax)))
        for q in range(npc):
            a_ = lo + (hi - lo)*q/npc
            b_ = lo + (hi - lo)*(q + 1)/npc
            out.append((elem, a_, b_, kind))
    # every sub-box must lie inside its element's box (and both boxes on a window)
    for (e, a_, b_, kind) in out:
        es = [e] if kind == 'pure' else [e, e + 1]
        for ee in es:
            bl, bh = L['xi'][ee - 1]
            assert Fr(bl) <= a_ and b_ <= Fr(bh), (e, a_, b_, ee)
    return out
