"""seed.py -- WP-DN0 task B1: the seed-coefficient module, in interval arithmetic (python-flint arb balls).

Every number returned is an arb ball that contains the true value (outward rounding is arb's).  Inputs u, v, x may be
Python ints/fractions/strings or arb balls (thin or thick); a thick input gives an enclosure valid for every point in it.

STABLE INTERFACE (WP-DN1 may import this file; nothing below changes name or meaning):

  set_prec(bits)            working precision in bits (default 256)
  A_XI = 1/500              the xi-chart constant: xi = arsinh((u+1)/A_XI)  (Appendix C)
  xi_of_u(u), u_of_xi(xi)   the chart change
  G(R)                      2R + log((R-1)/(R+1))
  H(u, v=1/2)               v - 2u + log((u+1)/(u-1))
  Rs(u, v=1/2)              R_s(u, v): the root R > 1 of G(R) = H(u, v)  (rigorous bracket by monotonicity of G)
  seed(u, v=1/2)            namespace with fields, all arb:
      R      = R_s(u, v)              f  = 1 - R^-2            g  = 1 - u^-2
      Om2    = e^{2W_s} = f/(2g)      Om = e^{W_s}             W  = W_s
      dRu    = d_u R_s = -f/g         dRv = d_v R_s = f/2      (so dRu = -2 Om2)
      dWu    = d_u W_s                dWv = d_v W_s = 1/(2R^3)
      lam    = d_u log Om2            (lambda of (F3))
      c      = g(u)/2 = f(-u)/2       cp = c'(u) = u^-3        (T = d_v + c d_u)
      a      = 3 Om2/R                (LEMMAS (3.1); equals -(3/2) d_u log R_s on N0)
      T0     = 3 f/(4 Om2 R)          (the D_{e3} coefficient of T0 in (3.2))
      dv_norm = (2c)^-1/2/Om, du_norm = (c/2)^1/2/Om, T_norm = 2 sqrt(c) Om   (k-norms, (0.1))
  F(s, u, nu=0, nA=0)       (3.4): (R(s)/R(u))^{3/2} (Om2(u)/Om2(s))^nu (R(u)/R(s))^nA, both on N0
  weight(u, nu=0, nA=0)     int_{-10}^u F(s,u) Om2(s) ds.  Closed form for (nu,nA) = (0,0), (0,1), (0,2) using
                            Om2 ds = -dR/2; otherwise a rigorous quadrature enclosure.
  transport(src, u, nu, nA, n=400)   rigorous enclosure of -int_{-10}^u F(s,u) Om2(s) src(s) ds, src a function of an
                            arb s returning an enclosure of the source on s (interval Riemann sum, first order).
  frame(u, x)               k-frame (0.1) on N0: dict of the chart components of E0, E1, f_x, f_1, f_2
  knorm2(Xn, u, x)          k-norm squared |X|^2 of a symmetric 2-tensor given by its NORMALISED chart components
                            Xn = {'uu','uv','vv','ux','vx','xx','11','22'} (missing = 0), where
                            Xn_xx = (1-x^2) X_xx, Xn_11 = X_11/(1+x), Xn_22 = X_22/(1-x), others Xn = X.
  DT_matrix(u), DT_norm(u)  the seed's D T (T = d_v + c d_u) in the k-frame and its operator norm ||DT|| on N0
  op(name, u)               operator tables on N0 from derive.py (gen_n0.py), evaluated at u: a dict
                            out_comp -> list of (input_symbol, x_power, coefficient arb); names:
                            'LAPN' (angular Laplacian (3.2)), 'RIEMPN' (Riem.P = curly-R P on the vacuum seed),
                            'CVUN' (C(e4,e3) P), 'DXN' (connection part of D_x P), 'DUCONN'
                            (connection part of D_u P).  Input symbols 'Q_<comp>_x<j>' are d_x^j of normalised
                            input components; output components are normalised.
  seed_xi_series(xi, K)     Taylor series in tau = xi' - xi (K+1 terms, arb_series) of u, R, Om2, f, g, c, cp, a, ...
                            valid for every centre in a thick xi (used for Lagrange remainders).
  selftest()                returns (ok, lines)

Run `python3 seed.py` for the selftest.  Status of results: computed (interval) -- rigorous enclosures.
"""
import sys, os, math, fractions
from flint import arb, ctx, arb_series
import mpmath

PREC = 256
ctx.prec = PREC
# python-flint truncates every arb_series operation to ctx.cap terms (default 10).  Version 1 of this module left the
# default, so seed_xi_series returned at most 10 Taylor coefficients whatever K was asked (found 2026-12-13 by
# diag3.py; the selftest's tolerance was too loose to see it).  The cap is raised here and checked in seed_xi_series.
SERIES_CAP = 256
ctx.cap = max(ctx.cap, SERIES_CAP)
HERE = os.path.dirname(os.path.abspath(__file__))
A_XI = arb(1)/500


def set_prec(bits):
    global PREC
    PREC = int(bits)
    ctx.prec = PREC
    ctx.cap = max(ctx.cap, SERIES_CAP)


def A(x):
    """Coerce to arb exactly where possible (ints, Fractions, 'p/q' strings, arb)."""
    if isinstance(x, arb):
        return x
    if isinstance(x, int):
        return arb(x)
    if isinstance(x, fractions.Fraction):
        return arb(x.numerator)/x.denominator
    if isinstance(x, str):
        if '/' in x:
            p, q = x.split('/')
            return arb(int(p))/int(q)
        return arb(x)
    if isinstance(x, float):
        return arb(x)            # exact binary value of the float
    raise TypeError(type(x))


HALF = arb(1)/2


def iv(lo, hi):
    """The ball containing [lo, hi]."""
    lo, hi = A(lo), A(hi)
    return lo.union(hi)


def xi_of_u(u):
    return ((A(u) + 1)/A_XI).asinh()


def u_of_xi(xi):
    return -1 + A_XI*A(xi).sinh()


def G(R):
    R = A(R)
    return 2*R + ((R - 1)/(R + 1)).log()


def Gp(R):
    R = A(R)
    return 2*R*R/(R*R - 1)


def H(u, v=None):
    u = A(u)
    v = HALF if v is None else A(v)
    return v - 2*u + ((u + 1)/(u - 1)).log()


def _root_float(h):
    """High-precision approximate root of G(R) = h (mpmath, R > 1)."""
    with mpmath.workprec(PREC + 40):
        h = mpmath.mpf(h)                 # h: a decimal string (or mpf) read at the working precision
        if h > 4:
            r = h/2
        else:
            r = 1 + 2*mpmath.exp(h - 2)      # G ~ 2 + log((R-1)/2) near R = 1
        for _ in range(200):
            gr = 2*r + mpmath.log((r - 1)/(r + 1))
            gpr = 2*r*r/(r*r - 1)
            dr = (gr - h)/gpr
            rn = r - dr
            if rn <= 1:
                rn = (r + 1)/2
            if abs(rn - r) < mpmath.mpf(2)**(-PREC - 30)*abs(r):
                r = rn
                break
            r = rn
        return r


def _bracket_endpoint(h_exact, side):
    """A rigorous R with G(R) < h (side=-1) or G(R) > h (side=+1); h_exact an exact arb."""
    r = _root_float(h_exact.mid().str(PREC//3 + 20, radius=False))      # the string keeps every digit
    k = PREC - 40
    for _ in range(60):
        with mpmath.workprec(PREC + 40):
            rr = r*(1 + side*mpmath.mpf(2)**(-k))
        with mpmath.workprec(PREC + 40):
            ra = arb(mpmath.nstr(rr, PREC//3 + 25))
        ra = arb(ra.mid())
        gv = G(ra)
        if side < 0 and gv.upper() < h_exact.lower() and ra > 1:
            return ra
        if side > 0 and gv.lower() > h_exact.upper():
            return ra
        k -= 8
    raise ArithmeticError('bracket failed')


def Rs(u, v=None):
    """R_s(u, v) on the seed: the root R > 1 of G(R) = H(u, v); a ball valid for every (u, v) in the inputs."""
    h = H(u, v)
    lo = _bracket_endpoint(h.lower(), -1)
    hi = _bracket_endpoint(h.upper(), +1)
    return lo.union(hi)


class Seed(object):
    pass


def seed_from_R(R, u):
    s = Seed()
    u = A(u)
    s.u, s.R = u, R
    s.f = 1 - 1/(R*R)
    s.g = 1 - 1/(u*u)
    s.Om2 = s.f/(2*s.g)
    s.Om = s.Om2.sqrt()
    s.W = s.Om2.log()/2
    s.dRu = -s.f/s.g
    s.dRv = s.f/2
    fp = 2/(R*R*R)
    gp = 2/(u*u*u)
    s.lam = fp*s.dRu/s.f - gp/s.g
    s.dWu = s.lam/2
    s.dWv = 1/(2*R*R*R)
    s.c = s.g/2
    s.cp = -1/(u*u*u)  # BROKEN
    s.a = 3*s.Om2/R
    s.T0 = 3*s.f/(4*s.Om2*R)
    s.dv_norm = 1/((2*s.c).sqrt()*s.Om)
    s.du_norm = (s.c/2).sqrt()/s.Om
    s.T_norm = 2*s.c.sqrt()*s.Om
    return s


def seed(u, v=None):
    return seed_from_R(Rs(u, v), u)


def F(s, u, nu=0, nA=0):
    Ss, Su = seed(s), seed(u)
    return (Ss.R/Su.R)**(arb(3)/2)*(Su.Om2/Ss.Om2)**nu*(Su.R/Ss.R)**nA


RS10 = None


def r_s():
    global RS10
    if RS10 is None or RS10.rel_accuracy_bits() < PREC - 30:
        RS10 = Rs(-10)
    return RS10


def weight(u, nu=0, nA=0, n=400):
    """int_{-10}^u F_(nu,nA)(s, u) Om2(s) ds."""
    if nu == 0 and nA in (0, 1, 2):
        Ru, r0 = Rs(u), r_s()
        e = arb(3)/2 - nA                     # F = (R(s)/R(u))^e ; Om2 ds = -dR/2
        return (r0**(e + 1) - Ru**(e + 1))/(2*(e + 1)*Ru**e)
    return -transport(lambda s: arb(1), u, nu, nA, n)


def transport(src, u, nu=0, nA=0, n=400):
    """-int_{-10}^u F(s,u) Om2(s) src(s) ds: rigorous enclosure by an interval Riemann sum on n equal pieces."""
    u = A(u)
    Su = seed(u)
    tot = arb(0)
    L = u + 10
    for k in range(n):
        a_, b_ = -10 + L*k/n, -10 + L*(k + 1)/n
        S = iv(a_.lower() if not a_.is_exact() else a_, b_.upper() if not b_.is_exact() else b_)
        Ss = seed(S)
        Fk = (Ss.R/Su.R)**(arb(3)/2)*(Su.Om2/Ss.Om2)**nu*(Su.R/Ss.R)**nA
        tot += (b_ - a_)*Fk*Ss.Om2*src(S)
    return -tot


def frame(u, x, S=None):
    S = seed(u) if S is None else S
    x = A(x)
    sc = S.c.sqrt()
    return {'E0': {'u': sc/(2*S.Om), 'v': 1/(2*sc*S.Om)},
            'E1': {'u': -sc/(2*S.Om), 'v': 1/(2*sc*S.Om)},
            'fx': {'x': 2*(1 - x*x).sqrt()/S.R},
            'f1': {'1': (2/(1 + x)).sqrt()/S.R},
            'f2': {'2': (2/(1 - x)).sqrt()/S.R}}


def knorm2(Xn, u, x, S=None):
    """|X|_k^2 for a symmetric 2-tensor with normalised chart components Xn (see the module doc)."""
    S = seed(u) if S is None else S
    x = A(x)
    g = lambda k: A(Xn.get(k, 0))
    sc = S.c.sqrt()
    eu = {'E0': sc/(2*S.Om), 'E1': -sc/(2*S.Om)}
    ev = 1/(2*sc*S.Om)
    tot = arb(0)
    for M in ('E0', 'E1'):
        for N in ('E0', 'E1'):
            val = eu[M]*eu[N]*g('uu') + (eu[M]*ev + ev*eu[N])*g('uv') + ev*ev*g('vv')
            tot += val*val
    # mixed E-f_x: X(E, f_x) = E^a X_ax 2 sqrt(1-x^2)/R ; squared, counted twice (E,f) and (f,E)
    for M in ('E0', 'E1'):
        val = (eu[M]*g('ux') + ev*g('vx'))*2/S.R
        tot += 2*val*val*(1 - x*x)
    # angular-angular: X(f_x,f_x) = 4 Xn_xx/R^2 ; X(f_1,f_1) = 2 Xn_11/R^2 ; X(f_2,f_2) = 2 Xn_22/R^2
    R2 = S.R*S.R
    tot += (4*g('xx')/R2)**2 + (2*g('11')/R2)**2 + (2*g('22')/R2)**2
    return tot


def DT_matrix(u, S=None):
    """The seed's D T on N0 in the k-frame: M[N][M'] = component along F_N of D_{F_M'} T, for (E0, E1); the angular
    block of DT is zero on N0 (T(R_s) = 0) and the mixed blocks vanish (checked in derive.py's table DT)."""
    S = seed(u) if S is None else S
    # chart (D_a T)^b on N0, a, b in (u, v): from the seed's Christoffels, T = c d_u + d_v
    # D_a T^b = d_a T^b + Gamma^b_{a c} T^c ; on N0 Gamma^u_uu = lam, Gamma^v_vv = d_v log Om2, Gamma^u_uv = Gamma^v_uv = 0
    lamv = 2*S.dWv
    DTc = {('u', 'u'): S.cp + S.lam*S.c, ('u', 'v'): arb(0), ('v', 'u'): arb(0), ('v', 'v'): lamv}
    sc = S.c.sqrt()
    E = {'E0': {'u': sc/(2*S.Om), 'v': 1/(2*sc*S.Om)}, 'E1': {'u': -sc/(2*S.Om), 'v': 1/(2*sc*S.Om)}}
    out = {}
    for Mn in ('E0', 'E1'):
        Vu = E[Mn]['u']*DTc[('u', 'u')] + E[Mn]['v']*DTc[('v', 'u')]
        Vv = E[Mn]['u']*DTc[('u', 'v')] + E[Mn]['v']*DTc[('v', 'v')]
        out[('E0', Mn)] = Vu*S.Om/sc + Vv*sc*S.Om
        out[('E1', Mn)] = -Vu*S.Om/sc + Vv*sc*S.Om
    return out


def DT_norm(u, S=None):
    """Operator norm of DT in the k-frame (largest singular value of the 2x2 block; the rest is zero)."""
    M = DT_matrix(u, S)
    a_, b_, c_, d_ = M[('E0', 'E0')], M[('E0', 'E1')], M[('E1', 'E0')], M[('E1', 'E1')]
    fro2 = a_*a_ + b_*b_ + c_*c_ + d_*d_
    det = a_*d_ - b_*c_
    disc = (fro2*fro2 - 4*det*det).nonnegative_part()
    return ((fro2 + disc.sqrt())/2).sqrt()


# ---- operator tables from derive.py ------------------------------------------------------------------------------
_GEN = None
_OPS = {}


def _gen():
    global _GEN
    if _GEN is None:
        import importlib.util
        spec = importlib.util.spec_from_file_location('gen_n0', os.path.join(HERE, 'gen_n0.py'))
        m = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(m)
        _GEN = m
    return _GEN


_CODE = {}


def compile_expr(s):
    """Compile a generated expression string (sympy syntax, symbols Rs, us, x) to a function evaluated in arb with
    every rational constant exact (re-parsed by sympy; no float literal survives)."""
    if s in _CODE:
        return _CODE[s]
    import sympy as sp
    from sympy.printing.str import StrPrinter

    class P(StrPrinter):
        def _print_Rational(self, e):
            return '(Q(%d)/%d)' % (e.p, e.q)

        def _print_Integer(self, e):
            return 'Q(%d)' % e.p

        def _print_Pow(self, e, rational=False):
            b, ex = e.as_base_exp()
            if ex.is_Integer:
                return '(%s)**(%d)' % (self._print(b), int(ex))
            if ex == sp.Rational(1, 2):
                return '(%s).sqrt()' % self._print(b)
            if ex == -sp.Rational(1, 2):
                return '(1/(%s).sqrt())' % self._print(b)
            return '(%s)**(%s)' % (self._print(b), self._print(ex))

        def _print_Function(self, e):
            name = e.func.__name__
            if name in ('sqrt', 'log', 'exp'):
                return '(%s).%s()' % (self._print(e.args[0]), name)
            raise ValueError(name)

    e = sp.sympify(s, locals={'Rs': sp.Symbol('Rs'), 'us': sp.Symbol('us'), 'x': sp.Symbol('x')})
    src = P().doprint(e)
    code = compile('lambda Rs, us, x: ' + src, '<gen>', 'eval')
    fn = eval(code, {'Q': arb})
    _CODE[s] = fn
    return fn


def op(name, u, S=None):
    S = seed(u) if S is None else S
    T = getattr(_gen(), name)
    out = {}
    for comp, terms in T.items():
        lst = []
        for (sym, q, ex) in terms:
            if q is None:
                raise ValueError('non-polynomial operator coefficient %s %s %s' % (name, comp, sym))
            lst.append((sym, q, compile_expr(ex)(S.R, S.u, arb(0))))
        out[comp] = lst
    return out


# ---- Taylor series in xi ------------------------------------------------------------------------------------------
def seed_xi_series(xi, K):
    """Taylor coefficients in tau (xi = xi_c + tau) of the seed on N0, as arb_series with K+1 terms.  xi may be thick:
    then each coefficient encloses the coefficient at every centre in xi (all operations are interval extensions)."""
    xi = A(xi)
    n = K + 1
    assert n <= ctx.cap, ('series cap', ctx.cap, n)
    tau = arb_series([0, 1], prec=n)
    e = (tau + xi).exp()
    sh = (e - 1/e)/2
    ch = (e + 1/e)/2
    u = -1 + A_XI*sh
    dudxi = A_XI*ch
    g = 1 - 1/(u*u)
    R0 = Rs(u_of_xi(xi))
    R = arb_series([R0], prec=n)
    for _ in range(n + 1):           # Picard: each pass fixes one more coefficient (interval-valid)
        f = 1 - 1/(R*R)
        R = arb_series([R0], prec=n) + (-(f/g)*dudxi).integral()
    f = 1 - 1/(R*R)
    out = {'u': u, 'R': R, 'f': f, 'g': g, 'Om2': f/(2*g), 'c': g/2, 'cp': 1/(u*u*u), 'dudxi': dudxi,
           'dxidu': 1/dudxi, 'a': 3*f/(2*g)/R}
    assert len(R.coeffs()) == n and len(u.coeffs()) == n, ('series truncated', len(R.coeffs()), n)
    return out


# ---- selftest -----------------------------------------------------------------------------------------------------
def _close(a_, ref, tol):
    return abs(float(a_.mid()) - ref) <= tol and a_.rad() < 1e-30


def selftest(verbose=True):
    lines = []
    ok = True

    def chk(name, cond, detail=''):
        nonlocal ok
        ok &= bool(cond)
        lines.append('%-6s %s %s' % ('PASS' if cond else 'FAIL', name, detail))

    r0 = r_s()
    chk('r_s = R_s(-10, 1/2) = 10.2475603902', abs(float(r0.mid()) - 10.2475603902) < 6e-11 and r0.rad() < 1e-60,
        r0.str(15))
    R2 = Rs(-2)
    chk('R_s(-2) = 2.192951479', abs(float(R2.mid()) - 2.192951479) < 6e-10, R2.str(12))
    f2 = (r0/R2)**(arb(3)/2)
    chk('(r_s/R_s(-2))^(3/2) = 10.101531', abs(float(f2.mid()) - 10.101531) < 6e-7, f2.str(10))
    R11 = Rs('-11/10')
    f11 = (r0/R11)**(arb(3)/2)
    chk('R_s(-1.1) = 1.152215788', abs(float(R11.mid()) - 1.152215788) < 6e-10, R11.str(12))
    chk('(r_s/R_s(-1.1))^(3/2) = 26.523449', abs(float(f11.mid()) - 26.523449) < 6e-7, f11.str(10))
    c2, c11 = seed(-2).c, seed('-11/10').c
    chk('c(-2) = 0.375 (= 3/8 exactly)', c2.contains(arb(3)/8) and c2.rad() < 1e-60, c2.str(10))
    chk('c(-1.1) = 0.08677686 (= 21/242)', abs(float(c11.mid()) - 0.08677686) < 6e-9 and c11.contains(arb(21)/242),
        c11.str(10))
    chk('c(-10) = 0.495', seed(-10).c.contains(arb(99)/200))
    # independent cross-check of R_s with mpmath interval arithmetic (iv) bisection, not using arb
    iv_ = mpmath.iv
    iv_.prec = 120
    for uu in (-10, -2, '-11/10'):
        U = iv_.mpf(-11)/10 if uu == '-11/10' else iv_.mpf(uu)      # an interval enclosure of the exact u
        h = iv_.mpf(1)/2 - 2*U + iv_.log((U + 1)/(U - 1))
        lo, hi = iv_.mpf(1.0000001), iv_.mpf(40)
        for _ in range(110):
            mid = (lo.a + hi.b)/2
            gm = 2*iv_.mpf(mid) + iv_.log((iv_.mpf(mid) - 1)/(iv_.mpf(mid) + 1))
            if gm.b < h.a:
                lo = iv_.mpf(mid)
            elif gm.a > h.b:
                hi = iv_.mpf(mid)
            else:
                break
        Ra = Rs(uu)
        enc = iv_.mpf([lo.a, hi.b])
        with mpmath.workprec(200):
            ea, eb = mpmath.mpf(enc.a.a), mpmath.mpf(enc.b.b)
            rlo = mpmath.mpf(Ra.lower().mid().str(60, radius=False))
            rhi = mpmath.mpf(Ra.upper().mid().str(60, radius=False))
            tol = mpmath.mpf(10)**-35
            good = (ea - tol <= rlo) and (rhi <= eb + tol)
        chk('R_s(%s) inside an mpmath-iv bisection bracket' % uu, good,
            '[%s, %s]' % (mpmath.nstr(enc.a, 14), mpmath.nstr(enc.b, 14)))
    # seed identities: d_u R = -2 e^{2W}; a = -(3/2) d_u log R; d_v R = f/2; G'(R) = 2/f
    S = seed(-3)
    chk('d_uR_s = -2 e^{2W_s}', (S.dRu + 2*S.Om2).contains(0))
    chk('a = -(3/2) d_u log R_s', (S.a + arb(3)/2*S.dRu/S.R).contains(0))
    chk("G'(R) = 2/f(R)", (Gp(S.R) - 2/S.f).contains(0))
    # d_u R_s by a difference quotient of the interval root (independent of the formula dR/du = -f/g)
    hh = arb(1)/10**20
    dq = (Rs(arb(-3) + hh) - Rs(arb(-3) - hh))/(2*hh)
    chk('d_uR_s = -f/g against a difference quotient of R_s', abs(float((dq - S.dRu).mid())) < 1e-30)
    dqv = (Rs(-3, HALF + hh) - Rs(-3, HALF - hh))/(2*hh)
    chk('d_vR_s = f/2 against a difference quotient of R_s', abs(float((dqv - S.dRv).mid())) < 1e-30)
    dqo = ((seed(arb(-3) + hh).Om2).log() - (seed(arb(-3) - hh).Om2).log())/(2*hh)
    chk('lambda = d_u log Om2 against a difference quotient', abs(float((dqo - S.lam).mid())) < 1e-30)
    # static Killing field (F1): T(R_s) = d_vR + c d_uR = 0 and T(W_s) = 0
    chk('T(R_s) = 0 (F1)', (S.dRv + S.c*S.dRu).contains(0) and abs(float((S.dRv + S.c*S.dRu).mid())) < 1e-60)
    # T is Killing but u is not adapted: g_uv T-invariance reads c' + c lam + 2 d_vW = 0, i.e. T(W_s) = -c'/2
    chk("Killing equation (uv): c' + c lam + 2 d_vW_s = 0 (F1)", abs(float((S.cp + S.c*S.lam + 2*S.dWv).mid())) < 1e-60)
    # closed-form weights against the quadrature
    for nA in (0, 1):
        w_cf = weight(-2, 0, nA)
        w_q = -transport(lambda s: arb(1), -2, 0, nA, n=300)
        chk('weight(-2, nA=%d) closed form inside the quadrature enclosure' % nA,
            w_q.overlaps(w_cf) and w_q.rad() < 0.1*abs(float(w_cf.mid())), '%s in %s' % (w_cf.str(12), w_q.str(5)))
    # manufactured source with a known solution: Pi_true(u) = (u+10)^2 e^u for each (nu, nA) class;
    # source S := (a Pi + (nu lam + nA dRu/R) Pi - d_u Pi)/Om2 solves D_e3 Pi = a Pi - Om2 S with Pi(-10) = 0.
    def manufactured(nu, nA, Fexp=arb(3)/2):
        def src(s):
            Ss = seed(s)
            P = (s + 10)**2*s.exp()
            dP = (2*(s + 10) + (s + 10)**2)*s.exp()
            return (Ss.a*P + (nu*Ss.lam + nA*Ss.dRu/Ss.R)*P - dP)/Ss.Om2
        uu = arb(-2)
        Su = seed(uu)
        tot = arb(0)
        n = 600
        for k in range(n):
            a_, b_ = -10 + 8*arb(k)/n, -10 + 8*arb(k + 1)/n
            Sk = iv(a_, b_)
            Ss = seed(Sk)
            Fk = (Ss.R/Su.R)**Fexp*(Su.Om2/Ss.Om2)**nu*(Su.R/Ss.R)**nA
            tot += (b_ - a_)*Fk*Ss.Om2*src(Sk)
        return -tot, (uu + 10)**2*uu.exp()
    for (nu, nA) in ((0, 0), (0, 1), (1, 1), (2, 0), (0, 2)):
        got, want = manufactured(nu, nA)
        chk('manufactured solution, transport (3.4) class (n_u,n_A)=(%d,%d)' % (nu, nA),
            got.contains(want) and got.rad() < 0.05*abs(float(want.mid())), '%s vs %s' % (got.str(8), want.str(8)))
    # negative controls (must FAIL): a wrong exponent in F, and R_s at v = 0 instead of v = 1/2
    got, want = manufactured(0, 1, Fexp=arb(1))
    neg1 = got.contains(want)
    chk('NEGATIVE CONTROL: F with exponent 1 instead of 3/2 is rejected', not neg1,
        '(the control %s)' % ('was wrongly accepted' if neg1 else 'fails as it must'))
    wrong = Rs(-10, 0)
    neg2 = abs(float(wrong.mid()) - 10.2475603902) < 6e-11
    chk('NEGATIVE CONTROL: R_s(-10, v=0) does not reproduce r_s', not neg2, wrong.str(12))
    # DT: T Killing => DT antisymmetric w.r.t. g; in the k-frame the 2x2 block is a boost [[0,k],[k,0]]
    M = DT_matrix(-3)
    chk('DT block is a boost (zero diagonal, symmetric off-diagonal)',
        M[('E0', 'E0')].contains(0) and M[('E1', 'E1')].contains(0) and (M[('E0', 'E1')] - M[('E1', 'E0')]).contains(0),
        'k = %s, ||DT|| = %s' % (M[('E0', 'E1')].str(10), DT_norm(-3).str(10)))
    # knorm2 against the closed form for Pi with vv and vx components
    S = seed(-3)
    x = arb(1)/3
    Xn = {'vv': arb(2), 'vx': arb(5)}
    k2 = knorm2(Xn, -3, x, S)
    ref = 4/(4*S.c**2*S.Om2**2) + 4*(1 - x*x)*25/(S.c*S.Om2*S.R**2)
    chk('k-norm of a (vv, vx) tensor = |dv|^4 Pvv^2 + 2|dv|^2|dx|^2 Pvx^2', (k2 - ref).contains(0))
    # |dv|, |du|, |T| of (0.1)
    chk('|dv| = (2c)^(-1/2)/Om, |T| = 2 sqrt(c) Om', (S.dv_norm**2*2*S.c*S.Om2 - 1).contains(0) and
        (S.T_norm**2 - 4*S.c*S.Om2).contains(0))
    # xi-series: R(xi) series against direct evaluation at a shifted point
    xs = xi_of_u(-3)
    ser = seed_xi_series(xs, 12)
    tval = arb(1)/100
    Rser = sum(cf*tval**j for j, cf in enumerate(ser['R'].coeffs()))
    Rdir = Rs(u_of_xi(xs + tval))
    chk('seed_xi_series: 13 coefficients returned for K = 12 (series cap)', len(ser['R'].coeffs()) == 13,
        'got %d' % len(ser['R'].coeffs()))
    # with all 13 coefficients the truncation error at tau = 1/100 is about c_13 tau^13, below 1e-30 here
    chk('seed_xi_series: R Taylor polynomial at tau=0.01 against R_s(u(xi+tau))', abs(float((Rser - Rdir).mid())) < 1e-30,
        'diff %.2e' % abs(float((Rser - Rdir).mid())))
    serK = seed_xi_series(xs, 16)
    Rser2 = sum(cf*tval**j for j, cf in enumerate(serK['R'].coeffs()))
    chk('series-cap control: the K = 16 polynomial beats K = 12 by six orders or more (equal if the series were capped)',
        abs(float((Rser2 - Rdir).mid())) < 1e-6*abs(float((Rser - Rdir).mid())) + 1e-60,
        'K=16 diff %.2e' % abs(float((Rser2 - Rdir).mid())))
    # operator tables (if gen_n0.py exists): Killing field DT table and the generated a, Box v
    if os.path.exists(os.path.join(HERE, 'gen_n0.py')):
        gm = _gen()
        S = seed(-3)
        aco = compile_expr(gm.A_COEF)(S.R, S.u, arb(0))
        chk('generated a = Om^2 Box v equals 3 e^{2W}/R', (aco - S.a).contains(0))
        DTg = [[compile_expr(e)(S.R, S.u, arb(0)) for e in row] for row in gm.DT]
        chk('generated chart DT matches DT_matrix inputs (u,u),(v,v)',
            (DTg[0][0] - (S.cp + S.lam*S.c)).contains(0) and (DTg[1][1] - 2*S.dWv).contains(0)
            and all(DTg[i][j].contains(0) for i in range(5) for j in range(5) if (i, j) not in ((0, 0), (1, 1))))
    if verbose:
        print('\n'.join(lines))
        print('SELFTEST', 'PASS' if ok else 'FAIL')
    return ok, lines


if __name__ == '__main__':
    ok, _ = selftest()
    sys.exit(0 if ok else 1)
