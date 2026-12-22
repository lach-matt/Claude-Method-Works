"""SLAB-G selftests: closed-form cases the machinery must bound from above, converge to, and negative controls it must
reject.  Run: python3 selftest.py  (stdlib + numpy; exits 1 on a failure)."""
import sys, math, time
from fractions import Fraction as Fr
import numpy as np
import slabg
from slabg import Domain, Slabs, IV, KAP, KAPP, HALF
from phi import PLRate
from provider import FuncProvider, BallProvider
import integrals as IG

FAIL = []


def check(name, ok, info=''):
    print(('PASS ' if ok else 'FAIL ') + name + (('  ' + info) if info else ''), flush=True)
    if not ok:
        FAIL.append(name)


def exact_SF_const(al, be, us, vs=3.5):
    """int_(-10)^(u*) sup_(Sigma_1(t, v*)) e^(phi/2) dt for a_o = al, a_i = be constant and the integrand 1:
    phi = al (tau1 + 10) + be (tau2 - 1/2); on Sigma_1(t, v*) the largest tau2 is min(v*, 1/2 + (t + 10)/kap') (the face
    is cut by u = -10 while t + 10 < kap' (v_top - 1/2)); computed by quadrature-free closed form, in high precision floats"""
    kp = float(KAPP); k = float(KAP)
    # t_c: the t where 1/2 + (t+10)/kap' first reaches the tau2 = v* line on u = -10, i.e. 1/2 + (t+10)/kp = v*
    tc = -10 + kp * (vs - 0.5)
    # part 1: t in [-10, tc]: exponent (al (t+10) + be (t+10)/kp)/2
    g1 = 0.5 * (al + be / kp)
    I1 = (math.exp(g1 * (tc + 10)) - 1) / g1 if g1 else (tc + 10)
    # part 2: t in [tc, u*]: exponent (al (t+10) + be (v* - 1/2))/2
    g2 = 0.5 * al
    c2 = 0.5 * be * (vs - 0.5)
    I2 = math.exp(c2) * ((math.exp(g2 * (us + 10)) - math.exp(g2 * (tc + 10))) / g2 if g2 else (us - tc))
    return I1 + I2


def exact_SF2_const(al, be, us, vs=3.5):
    """int_(1/2)^(v*) sup_(Sigma_2(u*, t)) e^(phi/2) dt: on Sigma_2(u*, t) (tau2 = t, tau1 <= u*), the largest tau1 is
    min(u*, tau1 at v = 1/2 with tau2 = t) = min(u*, -10 + (t - 1/2)/kap)"""
    k = float(KAP)
    tc = 0.5 + k * (us + 10)
    g1 = 0.5 * (al / k + be)
    I1 = (math.exp(g1 * (tc - 0.5)) - 1) / g1
    c2 = 0.5 * al * (us + 10)
    g2 = 0.5 * be
    I2 = math.exp(c2) * (math.exp(g2 * (vs - 0.5)) - math.exp(g2 * (tc - 0.5))) / g2
    return I1 + I2


def make(al, be, us, nu=25, nv=13, funcs=None, mono=None, scal=None):
    uu = np.linspace(-10, float(us), nu); vv = np.linspace(0.5, 3.5, nv)
    ro = PLRate([-10.0, float(us)], [al, al], -10); ri = PLRate([0.5, 3.5], [be, be], 0.5)
    funcs = funcs or dict(ao=lambda u, v: np.ones_like(u), ai=lambda u, v: np.ones_like(u))
    mono = mono or dict(ao=(1, 1), ai=(1, 1))
    P = FuncProvider(funcs, mono, dict(mu=1.0, **(scal or {})), (ro, ri))
    return P, uu, vv


def exact_SF_num(al, be, ga, us, vs=3.5, n=400001):
    """int sup_(Sigma_1(t, v*)) e^(ga u) e^(phi/2) dt and int sup_(Sigma_2(u*, t)) e^(ga u) e^(phi/2) dt for constant rates:
    on a face the exponent is linear in the face's parameter, so the supremum is at one of the face's two ends (computed
    exactly per t); the outer integral by Simpson's rule on n points (error far below the slacks tested)"""
    k, kp = float(KAP), float(KAPP); D = 1 - k * kp
    def simpson(y, x):
        h = (x[-1] - x[0]) / (len(x) - 1)
        return h / 3 * (y[0] + y[-1] + 4 * y[1:-1:2].sum() + 2 * y[2:-1:2].sum())
    t = np.linspace(-10, us, n)
    vtop = np.minimum(np.minimum(0.5 + (t + 10) / kp, (vs - k * (t + 10) - k * kp / 2) / D), vs)
    ex = []
    for v in (np.full_like(t, 0.5), vtop):
        u = t - kp * (v - 0.5); tau2 = v + k * (u + 10)
        ex.append(ga * u + 0.5 * (al * (t + 10) + be * (tau2 - 0.5)))
    I1 = simpson(np.exp(np.maximum(*ex)), t)
    t2 = np.linspace(0.5, vs, n)
    utop = np.minimum(np.minimum(-10 + (t2 - 0.5) / k, (us - kp * (t2 - 0.5 - 10 * k)) / D), us)
    ex = []
    for u in (np.full_like(t2, -10.0), utop):
        v = t2 - k * (u + 10); tau1 = u + kp * (v - 0.5)
        ex.append(ga * u + 0.5 * (al * (tau1 + 10) + be * (t2 - 0.5)))
    I2 = simpson(np.exp(np.maximum(*ex)), t2)
    return I1, I2


def make_g(al, be, us, ga):
    g = lambda u, v: np.exp(ga * u)
    d = 1 if ga >= 0 else -1
    return make(al, be, us, funcs=dict(ao=g, ai=g), mono=dict(ao=(d, 1), ai=(d, 1)))


def t_SF(us_fr):
    """S_F of the integrand e^(0.3 u) (a function that varies over the faces, so the incidence matters)"""
    us = float(us_fr)
    al, be, ga = 0.9, 0.7, 0.3
    ex_o, ex_i = exact_SF_num(al, be, ga, us)
    rows = []
    for n in (8, 32, 128, 512):
        P, uu, vv = make_g(al, be, us, ga)
        A = IG.Assembly(P, Domain(us_fr), uu, vv, mode='tau')
        S1 = Slabs.uniform(-10, us_fr, n); S2 = Slabs.uniform(HALF, Fr(7, 2), n)
        r = IG.S_F(A, S1, S2)
        rows.append((n, r['o'] / ex_o - 1, r['i'] / ex_i - 1, r['nref']))
    for n, eo, ei, nr in rows:
        check('S_F e^(0.3u) u*=%s n=%d: upper bound' % (us_fr, n), eo >= -1e-12 and ei >= -1e-12, 'slack o %.3e i %.3e refinements %s' % (eo, ei, nr))
    check('S_F e^(0.3u) u*=%s: slack falls with n' % us_fr, rows[-1][1] < rows[0][1] / 10 and rows[-1][2] < rows[0][2] / 10,
          'o %.2e -> %.2e, i %.2e -> %.2e' % (rows[0][1], rows[-1][1], rows[0][2], rows[-1][2]))
    return rows


def t_negative(us_fr):
    """negative controls on the Sigma_1 integral: (a) the incidence with kap' of the wrong sign, (b) phi with the wrong
    sign, (c) the incidence one slab off.  A variant is rejected when, for one of the two integrands e^(+-u), its
    'bound' falls below the exact value: a wrong incidence is wrong if some admissible input exposes it, and which
    integrand does depends on the direction of the error (a shift to larger u is exposed by e^(-u), to smaller u by
    e^(u))."""
    us = float(us_fr); al, be = 0.9, 0.7
    out = {}
    for ga in (1.0, -1.0):
        ex_o, _ = exact_SF_num(al, be, ga, us)
        # (a) wrong incidence: tau1 = u - kap'(v - 1/2) for every cell, base and refined (slabg.tau1 patched while the
        #     cells are built and refined), refined to the slack of the correct run so the error is not hidden
        tau1_ok = slabg.tau1
        try:
            slabg.tau1 = lambda u, v: u - KAPP * (v - HALF)
            P, uu, vv = make_g(al, be, us, ga)
            A = IG.Assembly(P, Domain(us_fr), uu, vv)
            S1 = Slabs.uniform(-10, us_fr, 512)
            M = A.bracket(lambda g, o: g('ao'), S1, which=1, ephi=True, refine=True)
            out.setdefault('wrong_kappa_sign', []).append(A.slab_sum(S1, M.M, 1)[0] / ex_o - 1)
        finally:
            slabg.tau1 = tau1_ok
        # the same run with the correct tau1 (the positive twin of (a): same slabs, same refinement)
        P, uu, vv = make_g(al, be, us, ga)
        A = IG.Assembly(P, Domain(us_fr), uu, vv)
        S1 = Slabs.uniform(-10, us_fr, 512)
        M = A.bracket(lambda g, o: g('ao'), S1, which=1, ephi=True, refine=True)
        out.setdefault('correct_refined_512', []).append(A.slab_sum(S1, M.M, 1)[0] / ex_o - 1)
        # (b) wrong sign of phi: e^(-phi/2) for the factor left in the bracket
        P, uu, vv = make_g(al, be, us, ga)
        A = IG.Assembly(P, Domain(us_fr), uu, vv)
        A.ehalf_cells_orig = A.ehalf_cells
        A.ehalf_cells = lambda ids, S, k, w, A=A: 1.0 / A.ehalf_cells_orig(ids, S, k, w)
        S1 = Slabs.uniform(-10, us_fr, 512)
        M = A.bracket(lambda g, o: g('ao'), S1, which=1, ephi=True, refine=False)
        out.setdefault('wrong_phi_sign', []).append(A.slab_sum(S1, M.M, 1)[0] / ex_o - 1)
        # (c) incidence one slab off: cells meeting I_k credited to I_(k+1) (8 slabs, wider than the cells)
        P, uu, vv = make_g(al, be, us, ga)
        A = IG.Assembly(P, Domain(us_fr), uu, vv)
        S1 = Slabs.uniform(-10, us_fr, 8)
        inc = slabg.incidence(A.C, S1, 1)
        M = A.bracket(lambda g, o: g('ao'), S1, which=1, ephi=True, refine=False, inc=[[]] + inc[:-1])
        out.setdefault('incidence_shift', []).append(A.slab_sum(S1, M.M, 1)[0] / ex_o - 1)
        # the correct incidence on the same input (8 and 512 slabs, unrefined) must be a bound
        M = A.bracket(lambda g, o: g('ao'), S1, which=1, ephi=True, refine=False, inc=inc)
        out.setdefault('correct_unrefined_8', []).append(A.slab_sum(S1, M.M, 1)[0] / ex_o - 1)
    for k, v in out.items():
        if k.startswith('correct'):
            check('control: correct incidence on the same inputs is a bound (%s)' % k, min(v) >= -1e-12, 'relative e^(u) %.3e, e^(-u) %.3e' % tuple(v))
        else:
            check('negative control %s rejected (bound below the exact value)' % k, min(v) < 0, 'relative e^(u) %.3e, e^(-u) %.3e' % tuple(v))
    return out


def t_SM_options(us_fr):
    """S_M with constant brackets: every factor 1 except the option brackets; the slab sum must be
    int e^(phi(t, v*)/2) dt times the product of the constants, and the option with the least bound is chosen,
    o-circle winning ties"""
    us = float(us_fr); al, be = 0.9, 0.7
    one = lambda u, v: np.ones_like(u)
    names = ['Om', 'm', 'v6R3', 'v8R3', 'kk2', 'k2p', 'k0u', 'kmu', 'w1', 'w2', 'lG', 'lJG', 'LP2', 'D', 'dg2', 'l2', 'kg', 'v4R3', 'ao', 'ai']
    funcs = {n: one for n in names}
    funcs['D'] = lambda u, v: np.zeros_like(u); funcs['w1'] = lambda u, v: np.zeros_like(u); funcs['w2'] = lambda u, v: np.zeros_like(u)
    funcs['lJG'] = lambda u, v: np.zeros_like(u)
    mono = {n: (1, 1) for n in names}
    # options U = {1, 4}: Y1(o) = mu c0 k2' + c1 LP2 with mu = 1, D = 0: form 1: u + 2/u, form 2: u + 1/u
    # u = 1: 3 and 2; u = 4: 4.5 and 4.25 -> least is (1, form 2) = 2.  o-circle: (mu t30 + t31 l2^2) kk2 with t30 = uM,
    # t31 = 1/uM: min over UM = {1}: 1 + 1 = 2  -> a tie at 2: o-circle must win.
    P, uu, vv = make(al, be, us, funcs=funcs, mono=mono, scal=dict(cA=1.0, cB=0.0, C3=1.0, C4=1.0, U_Om=IV(np.array([1.0, 4.0])), UM=IV(np.array([1.0]))))
    A = IG.Assembly(P, Domain(us_fr), uu, vv)
    S1 = Slabs.uniform(-10, us_fr, 256)
    r = IG.S_M(A, S1)
    # exact: int_(-10)^(u*) e^(phi(t, v*)/2) dt * X1 Y1 with X1 = sqrt(x3) sqrt(XA) = 1 and Y1 = sqrt(2)
    ex = math.exp(0.5 * be * 3.0) * (math.exp(0.5 * al * (us + 10)) - 1) / (0.5 * al) * math.sqrt(2)
    check('S_M constant brackets: upper bound', r['A'] >= ex * (1 - 1e-12), 'slack %.3e' % (r['A'] / ex - 1))
    check('S_M options: o-circle wins the tie', r['n_circ'] == S1.K, '%d of %d slabs' % (r['n_circ'], S1.K))
    # break the tie: UM = {2}: t30 = 2, t31 = 1/2 -> 2.5 > 2: the option (1, form 2) must be chosen
    P.S['UM'] = IV(np.array([2.0]))
    r2 = IG.S_M(A, S1)
    ok = all(r2['opts'][n] == (1.0, 2) for n in r2['choice'])
    check('S_M options: least upper bound chosen (u = 1, form 2)', ok, str(sorted(set(r2['opts'][n] for n in r2['choice'] if n >= 0))))
    # negative control: a choice by the GREATEST bound gives a larger sum (the rule matters) -> must be rejected as 'least'
    return r, r2


def exact_Snorm_const(al, be, us, vs=3.5, weight=True, n=400001):
    """S-norm of the density 1 (so int_face e^(-phi) dv, and du on Sigma_2), rates al, be constant: the inner integral in
    closed form, the outer one by Simpson's rule on n points (error far below the slack tested)"""
    k, kp = float(KAP), float(KAPP); D = 1 - k * kp
    def simpson(y, x):
        h = (x[-1] - x[0]) / (len(x) - 1)
        return h / 3 * (y[0] + y[-1] + 4 * y[1:-1:2].sum() + 2 * y[2:-1:2].sum())
    t = np.linspace(-10, us, n)
    vtop = np.minimum(0.5 + (t + 10) / kp, (vs - k * (t + 10) - k * kp / 2) / D)
    L = vtop - 0.5
    if weight:
        g = be * D
        inner = np.exp(-al * (t + 10) - be * k * (t + 10)) * (1 - np.exp(-g * L)) / g
    else:
        inner = L
    I1 = simpson(np.sqrt(inner), t)
    t2 = np.linspace(0.5, vs, n)
    utop = np.minimum(-10 + (t2 - 0.5) / k, (us - kp * (t2 - 0.5 - 10 * k)) / D)
    L2 = utop + 10
    if weight:
        g = al * D
        inner2 = np.exp(-al * kp * (t2 - 0.5) - be * (t2 - 0.5)) * (1 - np.exp(-g * L2)) / g
    else:
        inner2 = L2
    I2 = simpson(np.sqrt(inner2), t2)
    return I1, I2


def t_Snorm(us_fr):
    """the L2 face norms of eps on slabs: an upper bound, converging, with e^(-phi) and without; negative control: line
    heights halved must undercut"""
    us = float(us_fr); al, be = 0.9, 0.7
    one = lambda u, v: np.ones_like(u)
    rows = []
    for wt in (True, False):
        ex1, ex2 = exact_Snorm_const(al, be, us, weight=wt)
        res = []
        # weight 1: the faces near t = -10 are short (v_top = 1/2 + (t + 10)/kap' reaches v* at t = -10 + kap'(v* - 1/2) =
        # -9.97), so the first slab's sup of the face length is the full length while its mean is half: an excess of about
        # 0.03 sqrt(3)/3 that falls only once the slabs are narrower than 0.03; hence n = 1024 there
        for n, dep in (((16, 0), (64, 1), (256, 3)) if wt else ((16, 0), (64, 1), (1024, 3))):
            P, uu, vv = make(al, be, us, funcs=dict(d=one, ao=one, ai=one), mono=dict(d=(1, 1), ao=(1, 1), ai=(1, 1)))
            A = IG.Assembly(P, Domain(us_fr), uu, vv)
            S1 = Slabs.uniform(-10, us_fr, n); S2 = Slabs.uniform(HALF, Fr(7, 2), n)
            r = IG.S_norm(A, S1, S2, lambda g, o: g('d'), lambda g, o: g('d'), weight=wt, depth=dep)
            res.append((n, r['o'] / ex1 - 1, r['i'] / ex2 - 1, dep))
        for n, e1, e2, dep in res:
            check('S-norm closed form u*=%s %s n=%d depth %d: upper bound' % (us_fr, 'e^-phi' if wt else 'weight 1', n, dep), e1 >= -1e-9 and e2 >= -1e-9,
                  'slack o %.3e i %.3e' % (e1, e2))
        check('S-norm u*=%s %s: slack falls with n and the line depth' % (us_fr, 'e^-phi' if wt else 'weight 1'), res[-1][1] < res[0][1] / 3 and res[-1][2] < res[0][2] / 3,
              'o %.2e -> %.2e, i %.2e -> %.2e' % (res[0][1], res[-1][1], res[0][2], res[-1][2]))
        rows.append(res)
    # negative control: every line height halved
    P, uu, vv = make(al, be, us, funcs=dict(d=one, ao=one, ai=one), mono=dict(d=(1, 1), ao=(1, 1), ai=(1, 1)))
    A = IG.Assembly(P, Domain(us_fr), uu, vv)
    S1 = Slabs.uniform(-10, us_fr, 256)
    L = IG.Lines(A, S1, 1); L.hi = [l + (h - l) / 2 for l, h in zip(L.lo, L.hi)]
    q, _ = IG.face_sq_up(A, S1, 1, lambda g, o: g('d'), weight=True, L=L)
    v = slabg.iv_sum_up([slabg.fr(A.wint_neg(S1, k, 1)) for k in range(S1.K)], np.sqrt(q))[0]   # e^(-Phi_o(t)/2) factored, as in S_norm
    ex1, _ = exact_Snorm_const(al, be, us, weight=True)
    check('negative control S-norm line heights halved rejected (bound below the exact value)', v < ex1, 'relative %.3e' % (v / ex1 - 1))
    return rows


def t_ball(us_fr):
    """a Ball provider (the proved letters' shape) taken by the machinery without change: S_F of e^(0.3u) with the point
    functions evaluated in Ball arithmetic must be a bound, labelled PROVED, and agree with the FuncProvider run"""
    us = float(us_fr); al, be, ga = 0.9, 0.7, 0.3
    ex_o, ex_i = exact_SF_num(al, be, ga, us)
    Pf, uu, vv = make_g(al, be, us, ga)
    ro, ri = Pf.R
    g = lambda U, V: (U * ga).exp()
    Pb = BallProvider(dict(ao=g, ai=g), dict(mu=1.0), (ro, ri))
    S1 = Slabs.uniform(-10, us_fr, 128); S2 = Slabs.uniform(HALF, Fr(7, 2), 128)
    rf = IG.S_F(IG.Assembly(Pf, Domain(us_fr), uu, vv), S1, S2)
    rb = IG.S_F(IG.Assembly(Pb, Domain(us_fr), uu, vv), S1, S2)
    ok = rb['o'] >= ex_o and rb['i'] >= ex_i and rb['label'] == 'PROVED'
    check('Ball provider u*=%s: S_F a bound, labelled PROVED' % us_fr, ok, 'slack o %.3e i %.3e label %s' % (rb['o'] / ex_o - 1, rb['i'] / ex_i - 1, rb['label']))
    d = max(abs(rb['o'] / rf['o'] - 1), abs(rb['i'] / rf['i'] - 1))
    check('Ball provider u*=%s: agrees with the exact-enclosure provider' % us_fr, d < 1e-3, 'relative difference %.2e' % d)


def t_interval():
    rng = np.random.default_rng(1)
    a = IV(rng.uniform(0, 2, 1000)); b = IV(rng.uniform(0, 2, 1000))
    x = rng.uniform(0, 1, 1000)
    pa = a.lo + 0 * x; pb = b.lo
    ok = np.all((a * b).hi >= pa * pb) and np.all((a + b).hi >= pa + pb) and np.all(a.sqrt().hi >= np.sqrt(pa))
    check('interval arithmetic outward on point intervals', bool(ok))
    # exactness of the sum rounding: sum of 1/3-ish widths
    S = Slabs.uniform(-10, Fr(-11, 10), 7)
    v, q = slabg.iv_sum_up(S.w, [1.0] * 7)
    check('slab widths sum exactly to u* + 10 and round up', q == Fr(89, 10) and v >= 8.9 and slabg.Fr(v) >= q, repr(v))


def t_leaf():
    """the leaf is maximised AFTER a bracket is formed: two point functions with their maxima at different x nodes,
    a(x) = (1, 0) and b(x) = (0, 1) on every (u, v).  [a b] is 0 at both nodes, so with leaf='nodes' the slab maximum
    must be 0 (up to the outward step); with leaf='whole' (each function's range over the whole leaf, the first
    version's reading) it is 1, and with leaf='intervals' (one piece [x_0, x_1]) it is 1 too: both are valid bounds of
    the piecewise-linear interpolant, whose product a b = x(1 - x) peaks at 1/4 between the nodes, and only 'nodes' is
    the stub's own reading.  The control: the product of [a] and [b] taken as separate brackets is 1 in every reading."""
    from provider import GridFloatProvider
    uu = np.array([-10.0, -6.0, -2.0]); vv = np.array([0.5, 2.0, 3.5])
    a = np.zeros((3, 3, 2)); a[..., 0] = 1.0
    b = np.zeros((3, 3, 2)); b[..., 1] = 1.0
    ro = PLRate([-10.0, -2.0], [0.9, 0.9], -10); ri = PLRate([0.5, 3.5], [0.7, 0.7], 0.5)
    S1 = Slabs.uniform(-10, Fr(-2), 8)
    res = {}
    for leaf in ('nodes', 'intervals', 'whole'):
        P = GridFloatProvider(uu, vv, dict(a=a, b=b), dict(mu=1.0), (ro, ri), leaf=leaf)
        A = IG.Assembly(P, Domain(Fr(-2)), uu, vv, mode='tau')
        m = A.bracket(lambda g, o: g('a') * g('b'), S1, which=1).M
        sa = A.bracket(lambda g, o: g('a'), S1, which=1).M; sb = A.bracket(lambda g, o: g('b'), S1, which=1).M
        res[leaf] = (float(m.max()), float(m.min()), float((sa * sb).min()))
    ok = res['nodes'][0] < 1e-300 + 1e-15 and res['whole'][1] >= 1.0 and res['intervals'][1] >= 1.0
    check('leaf reading: [a b] per x node is 0, per whole leaf or per x interval >= 1', bool(ok), str(res))
    check('leaf reading control: [a][b] as separate brackets is >= 1 in every reading',
          all(r[2] >= 1.0 for r in res.values()), str({k: r[2] for k, r in res.items()}))


if __name__ == '__main__':
    t0 = time.time()
    if 'leaf' in sys.argv[1:]:                  # the leaf test alone (added after the full run of 49)
        t_leaf()
        print('selftest leaf %s in %.1f s' % ('FAILED' if FAIL else 'passed', time.time() - t0)); sys.exit(1 if FAIL else 0)
    t_leaf()
    g = slabg.selftest_geometry()
    check('geometry: exact incidence (every sampled face point lies in a cell of its slab)', g['missed'] == 0, str(g))
    check('geometry negative control: kap\' sign flipped misses face points', g['negative_control_missed'] > 0, str(g))
    t_interval()
    for us in (Fr(-2), Fr(-11, 10)):
        t_SF(us)
        t_negative(us)
        t_ball(us)
    t_SM_options(Fr(-2))
    for us in (Fr(-2), Fr(-11, 10)):
        t_Snorm(us)
    print('selftest %s in %.1f s' % ('FAILED: ' + ', '.join(FAIL) if FAIL else 'passed', time.time() - t0))
    sys.exit(1 if FAIL else 0)
