"""b5.py -- WP-DN0 task B5: eta_0 by (4.1) with (3.5), and the N0 part of delta_w^2 by D5, for one case.

    python3 b5.py <case> <b3 out.pkl> <b2 out.pkl> <out.pkl> [mu]

Inputs (each bound by md5 in the output): b3.py's per-sub-box enclosures of S4 and d_x S4 (every normalised component)
and per-element l1 bounds of G^R, G^s (d_x^j, j <= 3; d_t d_x^j, j <= 1); b2.py's corner sups of
Phi4(S) = M(E4) - 3 c(-10) Om2 S3(S) and of its d_x; the generated tables gen_n0.py (LAPN, RIEMPN, CVUN, NABLA2) and
gen_k.py (LK2, NZ2, Z2, NDT2), gen_u.py (the regular angular variables: LAPU, RIEMPU, CVUU, NABLA2U); the seed (seed.py).  Every number written is an upper bound computed in interval
arithmetic (python-flint arb), status "computed"; nothing is taken from a cell certificate.

Method.
  Pieces p: b3's sub-boxes mapped to u by the xi-chart, clipped to [-10, u*]; on each a thick seed S_p, the length |p|.
  G-bounds on p: g^F_j = max over the elements met of the l1 bound of |d_x^j G^F_i|; the u-derivative
    dg^F_j = max_i l1(d_t d_x^j G_i)/h_i |xi_u| + [blend window b] sup Phi'/(2d) |xi_u| (g_b + g_(b+1)).
  S3 by (3.6): |S3n_vv| <= 144 g^R/R, |S3n_vx| <= 3 R^2 g^s/Om2 (normalised components; x-derivatives alike).
  (3.5) with F(s,u) = A_c(u)/A_c(s), A_c = R^(-3/2) Om2^(n_u) R^(n_A):
    |d_x^j Pin_c|(p)  <= A_c(p) sum_{q <= p} |q| (Om2/A_c)(q) |d_x^j S3n_c|(q),                 j <= 3,
    |d_x^j Phi4n_c|(p) <= A_c(p) [ |d_x^j Phi4n_c(S)|/A_c(-10) + sum_{q <= p} |q| (Om2/A_c)(q) |d_x^j src_c|(q) ], j <= 1,
    src = T0[Pi] + 2 Riem.Pi - S4,  T0[P] = LAPN[P] - (3f/(4 Om2 R)) D_e3 P - (1/2) Om2^-1 CVUN[P],
    D_e3 Pi = a Pi - Om2 S3 (D3 (a)), the operator tables bounded by sum |coefficient| |input|.
  k-norms from component bounds by the frame (0.1) (|x| <= 1, sqrt(1-x^2) <= 1); |nabla-slash X| by NABLA2;
  |L_K Pi| by the exact form LK2 (cross-check: R |nabla-slash Pi| + 2(1 + 2 sqrt(c) Om)|Pi|, recorded); ||DT|| = |kappa| = R^-3 on N0
  (kappa = c' + lam c = -2 d_v W_s), |D_e3 DT| = |kappa'| = 3|R_u|/R^4; |nabla-slash DT| = sqrt(NDT2).
  (4.1): e1 = |Pi|, e2 = |dv||Pi|, e3 = |Phi4 + c D_e3 Pi| + 2||DT|| |Pi|, e4 = max(1, |dv|) max_K |L_K Pi|,
         e5 = ((|Phi4|^2 + c^2 |D_e3 Pi|^2)/(2 c Om2) + |nabla-slash Pi|^2)^(1/2);  eta_0 = max over pieces and entries.
  D5:  J3 = int 2pi^2 R^3 (c|D Pi|^2 + Om2|nab Pi|^2 + 2 Om2 z|Pi|^2) du,
       J4 = int 2pi^2 R^3 (c|D Psi4|^2 + Om2|nab Psi4|^2 + 2 Om2 z|Psi4|^2) du + 16 int 2pi^2 R^3 (c|D L_K Pi|^2 + ...),
       |Psi4| <= e3, |D Psi4| <= |D Phi4| + |c'||D Pi| + c|D D Pi| + 2|kappa||D Pi| + 2|kappa'||Pi|,
       |nab Psi4| <= |nab Phi4| + c(a|nab Pi| + Om2|nab S3|) + 2(|kappa||nab Pi| + |Pi||nab DT|),
       D Phi4 = a Phi4 + Om2 src (D3 (c)), D D Pi = a' Pi + a D Pi - lam Om2 S3 - Om2 D S3,
       D L_K Pi = a L_K Pi - Om2 L_K S3 (D3 (b)); |nab L_K Pi| = |L_K Z| <= R |nab Z| + 3 ||nabla K|| |Z|, Z = nab Pi,
       |nab Z| by NZ2 (derive2.py), ||nabla K|| <= 1 + 2 sqrt(c) Om.
       Written as J = A + z B (z: the weight of (F6), fixed by no source), and mu^3 J3 + mu^4 J4 at the case's mu.
"""
import os, sys, time, pickle, hashlib, math
from fractions import Fraction as Fr
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from flint import arb
import seed, caseio, tm

COMPS = ['uu', 'uv', 'vv', 'ux', 'vx', 'xx', '11', '22']
NUA = {'uu': (2, 0), 'uv': (1, 0), 'vv': (0, 0), 'ux': (1, 1), 'vx': (0, 1), 'xx': (0, 2), '11': (0, 2), '22': (0, 2),
       'U2': (0, 2), 'U3': (0, 2)}
PCOMPS = COMPS + ['U2', 'U3']    # Phi4 is carried in the chart components and in the regular U2, U3 (U1 = xx); derive3.py
NABIN = ('uu', 'uv', 'vv', 'ux', 'vx', 'U1', 'U2', 'U3')     # the inputs of NABLA2U
MU = {'1DA': Fr(1, 10**5), '2Ds': Fr(3, 10**6), '1Ds': Fr(1, 10**6), '2DA': Fr(3, 10**5), 'pilot': Fr(3, 10**5)}
ZERO = arb(0)
XBALL = arb(0, 1)           # x in [-1, 1]


def ub(x):
    return x.abs_upper()


def U(me):
    """the exact number man * 2^exp written by b3/b2 (an upper bound)"""
    man, e = me
    if man == 0:
        return arb(0)
    v = arb(man)*arb(2)**e if e >= 0 else arb(man)/(arb(2)**(-e))
    return v.abs_upper()


def ex(x):
    assert x.is_finite(), ('non-finite bound', x)
    return tuple(int(q) for q in x.abs_upper().mid().man_exp())


def fl(x):
    return float(x.abs_upper().mid())


def umax(*xs):
    best = ZERO
    for x in xs:
        x = ub(x)
        if x > best:
            best = x
    return best


def md5(fn):
    return caseio.md5(fn)


# ------------------------------------------------------------------ generated tables
_GK = None


def gen_k():
    global _GK
    if _GK is None:
        import importlib.util
        spec = importlib.util.spec_from_file_location('gen_k', os.path.join(HERE, 'gen_k.py'))
        m = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(m)
        _GK = m
    return _GK


def parse_q(sym):
    """'Q_vv_x2' -> ('vv', 2); 'Pvx_x1' -> ('vx', 1); 'U2_x1' -> ('U2', 1)"""
    if sym.startswith('Q_'):
        _, c, xj = sym.split('_')
    elif sym.startswith('U'):
        c, xj = sym.split('_')
    else:
        a, xj = sym.split('_')
        c = a[1:]
    return c, int(xj[1:])


def op_bound(name, S, Bin, present, dx=0):
    """upper bounds of |out_c| (dx = 0) or |d_x out_c| (dx = 1) for the generated operator `name` (normalised
    components), given Bin[(comp, j)] >= |d_x^j Qn_comp| for comp in `present` (all other inputs are zero)."""
    out = {}
    mod = tm.gen_u() if name.endswith('U') else seed._gen()
    for comp, terms in getattr(mod, name).items():
        acc = ZERO
        for (sym, q, exs) in terms:
            c, j = parse_q(sym)
            if c not in present:
                continue
            if q is None:
                raise ValueError('non-polynomial coefficient needed: %s %s %s' % (name, comp, sym))
            co = ub(seed.compile_expr(exs)(S.R, S.u, ZERO))
            acc += co*Bin[(c, j + dx)]
            if dx and q:
                acc += co*q*Bin[(c, j)]
        out[comp] = ub(acc)
    return out


def nabla_bound(S, Bin, present, table='NABLA2'):
    """upper bound of |nabla-slash X|_k by NABLA2 (normalised inputs Q_c_x0, Q_c_x1) or by derive3.py's NABLA2U
    (inputs Q_c for c in uu uv vv ux vx and the regular U1, U2, U3)"""
    tot = ZERO
    tab = tm.gen_u().NABLA2U if table == 'NABLA2U' else seed._gen().NABLA2
    for (qa, qb, q, exs) in tab:
        ca, ja = parse_q(qa)
        cb, jb = parse_q(qb)
        if ca not in present or cb not in present:
            continue
        if q is None:
            raise ValueError('non-polynomial NABLA2 coefficient needed: %s %s' % (qa, qb))
        co = ub(seed.compile_expr(exs)(S.R, S.u, ZERO))
        tot += co*Bin[(ca, ja)]*Bin[(cb, jb)]
    return ub(ub(tot).sqrt())


_XPOLY = {}


def xpoly_bound(exs, S):
    """an upper bound of sup_{|x| <= 1} |coeff(Rs, us, x)| for a coefficient polynomial in x: sum_k |p_k(Rs, us)|.
    (Evaluating at the ball x = [-1, 1] is not usable: python-flint 0.9 returns nan for an integer power of a ball
    that contains 0, e.g. arb(0, 1)**2.)"""
    if exs not in _XPOLY:
        import sympy as sp
        x = sp.Symbol('x')
        num, den = sp.fraction(sp.together(sp.sympify(exs)))
        assert not den.has(x), ('coefficient not polynomial in x', exs)
        P = sp.Poly(sp.expand(num), x)
        _XPOLY[exs] = [sp.sstr(sp.cancel(cq/den)) for cq in P.all_coeffs()]
    tot = ZERO
    for cs in _XPOLY[exs]:
        tot += ub(seed.compile_expr(cs)(S.R, S.u, ZERO))
    return ub(tot)


def form_bound(table, S, Bin):
    """upper bound of the square root of a gen_k quadratic form (LK2, NLK2) over x in [-1, 1], |trig|, Y <= 1"""
    tot = ZERO
    for (qa, qb, key, exs) in table:
        ca, ja = parse_q(qa)
        cb, jb = parse_q(qb)
        ba, bb = Bin.get((ca, ja), ZERO), Bin.get((cb, jb), ZERO)
        if ba == 0 or bb == 0:
            continue
        co = xpoly_bound(exs, S)
        tot += co*ba*bb
    return ub(ub(tot).sqrt())


def quad_bound(table, S, Bin):
    """upper bound of the square root of a T^2-invariant quadratic form [(qa, qb, x-power, coeff)] (gen_k.py NZ2, Z2)"""
    tot = ZERO
    for (qa, qb, q, exs) in table:
        ca, ja = parse_q(qa)
        cb, jb = parse_q(qb)
        ba, bb = Bin.get((ca, ja), ZERO), Bin.get((cb, jb), ZERO)
        if ba == 0 or bb == 0:
            continue
        tot += ub(seed.compile_expr(exs)(S.R, S.u, ZERO))*ba*bb
    return ub(ub(tot).sqrt())


def knorm(B, S):
    """upper bound of |X|_k given B[c] >= sup_x |Xn_c| (normalised chart components; frame (0.1))"""
    sc = S.c.sqrt()
    al, be = ub(sc/(2*S.Om)), ub(1/(2*sc*S.Om))
    iR = ub(1/S.R)
    b = lambda k: B.get(k, ZERO)
    X00 = al*al*b('uu') + 2*al*be*b('uv') + be*be*b('vv')
    X01 = al*al*b('uu') + be*be*b('vv')
    X0x = (al*b('ux') + be*b('vx'))*2*iR
    Xxx, X1, X2 = 4*b('xx')*iR*iR, 2*b('11')*iR*iR, 2*b('22')*iR*iR
    tot = 2*X00*X00 + 2*X01*X01 + 4*X0x*X0x + Xxx*Xxx + X1*X1 + X2*X2
    return ub(ub(tot).sqrt())


def Afac(c, S):
    nu, nA = NUA[c]
    return S.R**(arb(-3)/2)*S.Om2**nu*S.R**nA


# ------------------------------------------------------------------ main
def main():
    casename, b3fn, b2fn, outfn = sys.argv[1:5]
    t0 = time.process_time()
    seed.set_prec(256)
    B3 = pickle.load(open(b3fn, 'rb'))
    B2 = pickle.load(open(b2fn, 'rb'))
    assert B3['case'] == casename == B2['case'] and B3['pkl_md5'] == B2['pkl_md5'], 'b3/b2 inputs of different cases'
    mu = Fr(sys.argv[5]) if len(sys.argv) > 5 else MU[casename]
    L = caseio.layout(casename)
    ustar = tm.A(L['ustar'])
    phip = U(B3['phip'])
    d = tm.A(L['d'])
    l1 = {k: {kk: U(vv) for kk, vv in dd.items()} for k, dd in B3['l1'].items()}
    hs = {i + 1: tm.A(h) for i, (m, h) in enumerate(L['mh'])}
    S4comps = B3['comps']
    GK = gen_k()
    S10 = seed.seed(-10)
    # ---- pieces
    pieces = []
    for rec in B3['boxes']:
        lo, hi = Fr(*rec['lo']), Fr(*rec['hi'])
        ulo, uhi = seed.u_of_xi(tm.A(lo)), seed.u_of_xi(tm.A(hi))
        a_ = ulo.lower()
        b_ = uhi.upper()
        if b_ < -10 or a_ > ustar:
            continue
        if a_ < -10:
            a_ = arb(-10)
        if b_ > ustar:
            b_ = ustar
        U_ = a_.union(b_)
        S = seed.seed(U_)
        elems = [rec['elem']] if rec['kind'] == 'pure' else [rec['kind'][1], rec['kind'][1] + 1]
        xiu = ub(1/((U_ + 1)**2 + seed.A_XI**2).sqrt())          # d xi / d u
        g, dg = {}, {}
        for F in ('R', 's'):
            for j in range(4):
                g[(F, j)] = umax(*[l1[(i, F)]['x%d' % j] for i in elems])
            for j in range(2):
                v = umax(*[l1[(i, F)]['t_x%d' % j]/hs[i] for i in elems])*xiu
                if rec['kind'] != 'pure':
                    v = v + phip/(2*d)*xiu*(l1[(elems[0], F)]['x%d' % j] + l1[(elems[1], F)]['x%d' % j])
                dg[(F, j)] = ub(v)
        S4 = {(c, dx): U(rec['S4'][(c, dx)][0]) for c in S4comps for dx in (0, 1)}
        pieces.append(dict(u=(float(a_.mid()), float(b_.mid())), U=U_, len=ub(b_ - a_), S=S, g=g, dg=dg, S4=S4,
                           kind=rec['kind'] if rec['kind'] == 'pure' else 'win', elems=elems))
    print('case', casename, 'pieces', len(pieces), 'u from', pieces[0]['u'][0], 'to', pieces[-1]['u'][1], 'mu', mu,
          flush=True)
    # ---- S3 and Pi (3.5)
    cum = {('vv', j): ZERO for j in range(4)}
    cum.update({('vx', j): ZERO for j in range(4)})
    for P in pieces:
        S = P['S']
        BS3 = {}
        for j in range(4):
            BS3[('vv', j)] = ub(144*P['g'][('R', j)]/S.R)
            BS3[('vx', j)] = ub(3*S.R*S.R/S.Om2*P['g'][('s', j)])
        P['BS3'] = BS3
        BPi = {}
        for c in ('vv', 'vx'):
            Ac = Afac(c, S)
            w = ub(P['len']*S.Om2/Ac)
            for j in range(4):
                cum[(c, j)] = ub(cum[(c, j)] + w*BS3[(c, j)])
                BPi[(c, j)] = ub(ub(Ac)*cum[(c, j)])
        P['BPi'] = BPi
        P['BDPi'] = {k: ub(ub(S.a)*BPi[k] + ub(S.Om2)*BS3[k]) for k in BPi}
    # ---- the source of Phi4 and Phi4 (3.5)
    B0 = {(c, dx): U(B2['sup'][('Phi4S', c)][dx]) if ('Phi4S', c) in B2['sup'] else ZERO
          for c in PCOMPS for dx in (0, 1)}
    cumF = {(c, dx): ZERO for c in PCOMPS for dx in (0, 1)}
    present = ('vv', 'vx')
    for P in pieces:
        S = P['S']
        Bsrc = {}
        for dx in (0, 1):
            lap = op_bound('LAPN', S, P['BPi'], present, dx)
            cvu = op_bound('CVUN', S, P['BPi'], present, dx)
            rp = op_bound('RIEMPN', S, P['BPi'], present, dx)
            lap.update(op_bound('LAPU', S, P['BPi'], present, dx))
            cvu.update(op_bound('CVUU', S, P['BPi'], present, dx))
            rp.update(op_bound('RIEMPU', S, P['BPi'], present, dx))
            for c in PCOMPS:
                v = lap.get(c, ZERO) + 2*rp.get(c, ZERO) + ub(1/(2*S.Om2))*cvu.get(c, ZERO) + P['S4'].get((c, dx), ZERO)
                if c in present:
                    v = v + ub(S.T0)*P['BDPi'][(c, dx)]
                Bsrc[(c, dx)] = ub(v)
        P['Bsrc'] = Bsrc
        BPhi = {}
        for c in PCOMPS:
            Ac = Afac(c, S)
            w = ub(P['len']*S.Om2/Ac)
            for dx in (0, 1):
                cumF[(c, dx)] = ub(cumF[(c, dx)] + w*Bsrc[(c, dx)])
                BPhi[(c, dx)] = ub(ub(Ac)*(B0[(c, dx)]*ub(1/Afac(c, S10)) + cumF[(c, dx)]))
        P['BPhi'] = BPhi
        P['BPhi_corner'] = {c: ub(ub(Ac)*B0[(c, 0)]*ub(1/Afac(c, S10))) for c in COMPS for Ac in [Afac(c, S)]}
    # ---- (4.1) and D5 per piece
    twopi2 = 2*arb.pi()**2
    eta = ZERO
    J3A = J3B = J4A = J4B = ZERO
    rows = []
    for P in pieces:
        S = P['S']
        BPi, BDPi, BS3, BPhi, Bsrc = P['BPi'], P['BDPi'], P['BS3'], P['BPhi'], P['Bsrc']
        c_, Om2, a_ = ub(S.c), ub(S.Om2), ub(S.a)
        nPi = knorm({'vv': BPi[('vv', 0)], 'vx': BPi[('vx', 0)]}, S)
        nDPi = knorm({'vv': BDPi[('vv', 0)], 'vx': BDPi[('vx', 0)]}, S)
        nS3 = knorm({'vv': BS3[('vv', 0)], 'vx': BS3[('vx', 0)]}, S)
        nPhi = knorm({c: BPhi[(c, 0)] for c in COMPS}, S)
        nPhiC = knorm(P['BPhi_corner'], S)
        nPhiP = knorm({c: BPhi[(c, 0)] + (c_*BDPi[(c, 0)] if c in present else ZERO) for c in COMPS}, S)
        kap = ub(1/S.R**3)
        kapp = ub(3*S.dRu/S.R**4)
        dvn = ub(S.dv_norm)
        nabPi = nabla_bound(S, BPi, present)
        nabS3 = nabla_bound(S, BS3, present)
        nabDPi = ub(a_*nabPi + Om2*nabS3)
        rot = ub(ub(S.R)*nabPi + 2*(1 + ub(S.T_norm))*nPi)            # T_norm = 2 sqrt(c) Om
        Pin = {('vv', j): BPi[('vv', j)] for j in range(3)}
        Pin.update({('vx', j): BPi[('vx', j)] for j in range(3)})
        lk2 = form_bound(GK.LK2, S, Pin)
        LKPi = lk2                                                     # exact form; rot is a cross-check
        S3n = {('vv', j): BS3[('vv', j)] for j in range(3)}
        S3n.update({('vx', j): BS3[('vx', j)] for j in range(3)})
        rotS3 = ub(ub(S.R)*nabS3 + 2*(1 + ub(S.T_norm))*nS3)
        lkS3 = form_bound(GK.LK2, S, S3n)
        LKS3 = lkS3
        # |nabla-slash L_K Pi| = |L_K Z|, Z = nabla-slash Pi: <= R |nabla-slash Z| + 3 ||nabla K|| |Z| (derive2.py)
        nz = quad_bound(GK.NZ2, S, Pin)
        nlk = ub(ub(S.R)*nz + 3*(1 + ub(S.T_norm))*nabPi)
        e1 = nPi
        e2 = ub(dvn*nPi)
        e3 = ub(nPhiP + 2*kap*nPi)
        e4 = ub((dvn if dvn > 1 else arb(1))*LKPi)
        cO_lo = (S.c*S.Om2).lower()                                    # a lower bound of c Om2 (> 0)
        assert cO_lo > 0
        e5 = ub(((nPhi*nPhi + c_*c_*nDPi*nDPi)/(2*cO_lo) + nabPi*nabPi).sqrt())
        etap = umax(e1, e2, e3, e4, e5)
        if etap > eta:
            eta = etap
        # ---- J3
        vol = ub(P['len']*twopi2*ub(S.R)**3)
        J3A = ub(J3A + vol*(c_*nDPi*nDPi + Om2*nabPi*nabPi))
        J3B = ub(J3B + vol*2*Om2*nPi*nPi)
        # ---- J4
        nDPhi = knorm({c: a_*BPhi[(c, 0)] + Om2*Bsrc[(c, 0)] for c in COMPS}, S)
        app = ub(3*S.Om2*(S.lam/S.R - S.dRu/S.R**2))                   # a' = d_u (3 Om2 / R)
        lamO = ub(S.lam*S.Om2)
        BDS3 = {'vv': ub(144*(ub(1/S.R)*P['dg'][('R', 0)] + ub(S.dRu/S.R**2)*P['g'][('R', 0)])),
                'vx': ub(3*(ub((2*S.R*S.dRu - S.R*S.R*S.lam)/S.Om2)*P['g'][('s', 0)] + ub(S.R*S.R/S.Om2)*P['dg'][('s', 0)])
                         + ub(S.dRu/S.R)*BS3[('vx', 0)])}
        BDDPi = {c: ub(app*BPi[(c, 0)] + a_*BDPi[(c, 0)] + lamO*BS3[(c, 0)] + Om2*BDS3[c]) for c in present}
        nDDPi = knorm(BDDPi, S)
        nPsi = e3
        nDPsi = ub(nDPhi + ub(S.cp)*nDPi + c_*nDDPi + 2*kap*nDPi + 2*kapp*nPi)
        Bin = {(c, j): BPhi[(c, j)] for c in PCOMPS for j in (0, 1)}
        Bin.update({('U1', j): BPhi[('xx', j)] for j in (0, 1)})
        nabPhi = nabla_bound(S, Bin, NABIN, 'NABLA2U')       # regular variables: NABLA2 is singular for xx, 11, 22
        nab_route = 'NABLA2U'
        ndt = ub(ub(seed.compile_expr(GK.NDT2)(S.R, S.u, ZERO)).sqrt())
        nabPsi = ub(nabPhi + c_*nabDPi + 2*(kap*nabPi + nPi*ndt))
        nDLK = ub(a_*LKPi + Om2*LKS3)
        J4A = ub(J4A + vol*(c_*nDPsi*nDPsi + Om2*nabPsi*nabPsi + 16*(c_*nDLK*nDLK + Om2*nlk*nlk)))
        J4B = ub(J4B + vol*2*Om2*(nPsi*nPsi + 16*LKPi*LKPi))
        row = dict(u=P['u'], kind=P['kind'], e=[ex(e1), ex(e2), ex(e3), ex(e4), ex(e5)], eta=ex(etap),
                   Pi=ex(nPi), DPi=ex(nDPi), Phi4=ex(nPhi), Phi4_corner=ex(nPhiC), nabPi=ex(nabPi), LKPi=ex(LKPi),
                   lk2=ex(lk2), rot=ex(rot), Psi4=ex(nPsi), DPsi4=ex(nDPsi), nabPsi4=ex(nabPsi), nabPhi4=ex(nabPhi),
                   S4max=ex(umax(*P['S4'].values())), G=ex(umax(P['g'][('R', 0)], P['g'][('s', 0)])))
        rows.append(row)
        print('u [%8.4f, %8.4f] %-4s eta-entries %.3e %.3e %.3e %.3e %.3e | Phi4 %.3e (corner %.3e) Pi %.3e S4 %.3e'
              % (P['u'][0], P['u'][1], P['kind'], fl(e1), fl(e2), fl(e3), fl(e4), fl(e5), fl(nPhi), fl(nPhiC), fl(nPi),
                 fl(umax(*P['S4'].values()))), flush=True)
    muA = tm.A(mu)
    dw0 = ub(muA**3*J3A + muA**4*J4A)
    dw1 = ub(muA**3*J3B + muA**4*J4B)
    print('eta_0 <= %s  (computed; sup over u in [-10, u*] = [-10, %s])' % (eta.str(6), str(L['ustar'])))
    print('J3 <= %s + z %s ;  J4 <= %s + z %s' % (J3A.str(4), J3B.str(4), J4A.str(4), J4B.str(4)))
    print('N0 part of delta_w^2 <= mu^3 J3 + mu^4 J4 = %s + z %s  at mu = %s' % (dw0.str(4), dw1.str(4), mu))
    res = dict(case=casename, b3=os.path.abspath(b3fn), b3_md5=md5(b3fn), b2=os.path.abspath(b2fn), b2_md5=md5(b2fn),
               gen_n0_md5=md5(os.path.join(HERE, 'gen_n0.py')), gen_k_md5=md5(os.path.join(HERE, 'gen_k.py')),
               gen_u_md5=md5(os.path.join(HERE, 'gen_u.py')),
               src_md5=B3['src_md5'], mu=(mu.numerator, mu.denominator), eta0=ex(eta), J3=(ex(J3A), ex(J3B)),
               J4=(ex(J4A), ex(J4B)), dw2_N0=(ex(dw0), ex(dw1)), rows=rows, nab_route=nab_route)
    pickle.dump(res, open(outfn, 'wb'))
    print('wrote', outfn, 'cpu %.1f s' % (time.process_time() - t0))
    print([l.strip() for l in open('/proc/self/status') if l.startswith('VmHWM')])


if __name__ == '__main__':
    main()
