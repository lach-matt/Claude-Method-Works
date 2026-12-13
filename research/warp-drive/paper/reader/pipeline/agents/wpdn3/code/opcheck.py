#!/usr/bin/env python3
"""WP-DN3: checks of the operator E = -2 Ric^W for the eight-function G-invariant class (ricw.py), each with negative
controls that must fail.
  T0 sympy: the second-derivative part of -2 Ric^W(g) for a general eight-function g is g^{ls} d_l d_s g_ab exactly
     (eq:tl5-wg-form), so on N1 with G^{uu} = 0 the transversal part is 2 G^{u a} d_a d_u = 2 L d_u.
  T1 exact (Fractions): -2 Ric^W(g) = -2 Ric-hat + L-hat h + N(h) (eq:tl5-hf-n) at random rational jets, for a general
     background and for a double-null background; controls: each of the 6 q-groups and 5 c-terms dropped in turn.
  T2 exact: principal symbol, E(g + t m e_cd) - E(g) = t g^{ls} d_l d_s m delta for quadratic monomials m.
  T3 exact: c(ghat^-1) h = -R-cal h (the step of lem:tl5-hf-reduced's proof) and E(ghat) = -2 Ric-hat (lem:tl5-wg-linear
     (a)); N(t h) = O(t^2) (lem:tl5-wg-linear (b)).
  T4 arb: Ric of the double-null class from ricw.py equals WP-DN1's symbolic Ricci (ricci_full.pkl, the expressions the
     reader checked with symcheck.py against dev_n1's forms) at random field jets.
  T5 arb: the seed (an exact vacuum solution) has E = 0 at a point of N1; control: g_11 (1 + 10^-3 du^2) does not.
Usage: opcheck.py [--out FILE]
"""
import os, sys, json, hashlib, random, time
from fractions import Fraction as Fr
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path[:0] = [HERE, os.path.join(HERE, 'base'), os.path.join(HERE, 'base', 'b1')]
import ricw
from ricw import Jet, JetRing as JR, R5, COMP8, NAMES8, add, mul, val, sym8

LINES = []
OK = [True]


def chk(name, cond, info=''):
    LINES.append(('PASS ' if cond else 'FAIL ') + name + ('  ' + info if info else ''))
    if not cond:
        OK[0] = False


def nchk(name, cond, info=''):
    """negative control: the check must FAIL on the wrong input (cond is the would-be pass)"""
    LINES.append(('PASS ' if not cond else 'FAIL ') + 'control: ' + name + ' fails as it must' + ('  ' + info if info else ''))
    if cond:
        OK[0] = False


def zero8(T):
    return all(val(T[a][b]) == 0 for a, b in COMP8)


def diff8(A, B):
    return [val(A[a][b]) - val(B[a][b]) for a, b in COMP8]


# ------------------------------------------------------------------ T0 (sympy)
def t0_sympy():
    import sympy as sp
    g = sp.Matrix(5, 5, lambda i, j: 0)
    syms = {}
    for (a, b), n in zip(COMP8, NAMES8):
        syms[(a, b)] = sp.Symbol('g_' + n)
        g[a, b] = g[b, a] = syms[(a, b)]
    gi = sp.zeros(5, 5)
    gi[:3, :3] = g[:3, :3].inv()
    gi[3, 3], gi[4, 4] = 1 / g[3, 3], 1 / g[4, 4]
    # second derivatives as symbols d2[(c, l, s)] = d_l d_s g_c, l <= s in (0, 1, 2)
    pairs = [(l, s) for l in range(3) for s in range(l, 3)]
    d2 = {}
    for (a, b), n in zip(COMP8, NAMES8):
        for (l, s) in pairs:
            d2[(a, b, l, s)] = sp.Symbol('g_%s_%d%d' % (n, l, s))

    def D2(a, b, l, s):
        if l > 2 or s > 2:
            return 0
        if (a, b) not in syms:
            a, b = b, a
        if (a, b) not in syms:
            return 0
        l, s = min(l, s), max(l, s)
        return d2[(a, b, l, s)]
    # principal part (terms with second derivatives): gi frozen, Gamma's derivative d_k Gamma^m_ab = 1/2 gi^{mn}
    # (d_k d_a g_nb + d_k d_b g_na - d_k d_n g_ab)
    def dGam(k, m, a, b):
        return sum(gi[m, n] * (D2(n, b, k, a) + D2(n, a, k, b) - D2(a, b, k, n)) for n in R5) / 2
    E = sp.zeros(5, 5)
    dU = [[sum(gi[a, b] * dGam(k, l, a, b) for a in R5 for b in R5) for l in R5] for k in R5]   # d_k Upsilon^l
    for a in R5:
        for b in R5:
            ric = sum(dGam(m, m, a, b) for m in R5) - sum(dGam(b, m, m, a) for m in R5)
            gauge = sum(g[a, l] * dU[b][l] + g[b, l] * dU[a][l] for l in R5) / 2
            E[a, b] = -2 * (ric - gauge)
    bad = 0
    for (a, b) in COMP8:
        target = sum(gi[l, s] * D2(a, b, l, s) for l in R5 for s in R5)
        r = sp.simplify(sp.together(E[a, b] - target))
        bad += (r != 0)
    # also the off-class components (u p1 etc.) must have no second-derivative part
    off = sum(1 for a in R5 for b in R5 if (a, b) not in syms and (b, a) not in syms and sp.simplify(E[a, b]) != 0)
    # control: drop the gauge term -> not diagonal
    a, b = 0, 1
    ric = sum(dGam(m, m, a, b) for m in R5) - sum(dGam(b, m, m, a) for m in R5)
    r_ctrl = sp.simplify(sp.together(-2 * ric - sum(gi[l, s] * D2(a, b, l, s) for l in R5 for s in R5)))
    return bad, off, r_ctrl != 0


# ------------------------------------------------------------------ random backgrounds
def bg_general(rng):
    base = {(0, 0): Fr(1, 3), (0, 1): -2, (1, 1): Fr(1, 5), (0, 2): Fr(1, 7), (1, 2): Fr(-1, 6), (2, 2): 1,
            (3, 3): Fr(3, 2), (4, 4): Fr(2, 3)}
    return sym8([ricw.rand_jet(rng, Fr(1, 6), base[c]) for c in COMP8])


def bg_doublenull(rng):
    X = ricw.rand_jet(rng, Fr(1, 6), Fr(5, 4))
    Y = ricw.rand_jet(rng, Fr(1, 6), Fr(1))
    b = ricw.rand_jet(rng, Fr(1, 6), Fr(1, 5))
    vals = [b * b * X, Y * (-2), None, (b * X) * (-1), None, X,
            ricw.rand_jet(rng, Fr(1, 6), Fr(3, 2)), ricw.rand_jet(rng, Fr(1, 6), Fr(2, 3))]
    return sym8(vals)


def pert(rng, s=Fr(1, 20)):
    return sym8([ricw.rand_jet(rng, s) for _ in COMP8])


def t1(rng, bg):
    gh = bg(rng)
    h = pert(rng)
    g = ricw.tadd(gh, h)
    E = ricw.E_reduced(g, gh, JR)
    P = ricw.chapter_pieces(gh, h, JR)
    rhs = [[add(ricw.sc(-2, P['Rich'][a][b]), P['Lh'][a][b], P['Nh'][a][b]) for b in R5] for a in R5]
    d = diff8(E, rhs)
    ok = all(q == 0 for q in d)
    drops = {}
    # dropping a group from N(h) = ... - 2 sum c - 2 sum q adds 2 x (its contribution) to the right side
    for dr, T in list(P['qg'].items()) + list(P['cg'].items()):
        rd = [[add(rhs[a][b], ricw.sc(2, T[a][b])) for b in R5] for a in R5]
        drops[dr] = all(q == 0 for q in diff8(E, rd))
    return ok, drops, gh, h, P


def t2(rng):
    gh = bg_general(rng)
    h = pert(rng)
    g = ricw.tadd(gh, h)
    E0 = ricw.E_reduced(g, gh, JR)
    gi = ricw.inverse(g, JR)
    # E is linear in the second derivatives: perturb all 8 x 6 second-order coefficients at once with distinct random
    # weights; a diagonal principal part g^{ls} d_l d_s predicts each component's change from its own weights only
    monos = [(2, 0, 0), (1, 1, 0), (1, 0, 1), (0, 2, 0), (0, 1, 1), (0, 0, 2)]
    gp = [[g[a][b] for b in R5] for a in R5]
    want, want_hat = {}, {}

    def sorted_e(l, s):
        e = [0, 0, 0]
        e[l] += 1
        e[s] += 1
        return e
    for k, (c, d) in enumerate(COMP8):
        wts = {mo: Fr(rng.randint(1, 997), 101) for mo in monos}
        m = Jet(dict(wts))
        gp[c][d] = add(gp[c][d], m)
        if c != d:
            gp[d][c] = gp[c][d]
        lap = 0
        for l in range(3):
            for s in range(3):
                e = [0, 0, 0]
                e[l] += 1
                e[s] += 1
                f = 2 if 2 in e else 1          # d_l d_s of the monomial du^e
                lap += val(gi[l][s]) * wts[tuple(e)] * f
        want[(c, d)] = lap
        ghi_ = ricw.inverse(gh, JR)
        want_hat[(c, d)] = sum(val(ghi_[l][s]) * wts[tuple(sorted_e(l, s))] * (2 if l == s else 1)
                               for l in range(3) for s in range(3))
    E1 = ricw.E_reduced(gp, gh, JR)
    bad = sum(1 for a, b in COMP8 if val(E1[a][b]) - val(E0[a][b]) != want[(a, b)])
    # control: the prediction with g^{ls} replaced by ghat^{ls} (H dropped) must fail
    ghi = ricw.inverse(gh, JR)
    global t2_hat_ok
    t2_hat_ok = all(val(E1[a][b]) - val(E0[a][b]) == want_hat[(a, b)] for a, b in COMP8)
    return bad, len(COMP8), want, E0, E1, gi, ghi


def t3(rng, gh, h, P):
    ok_c = all(add(P['cghi'][a][b], P['Rcal'][a][b]) is None or val(add(P['cghi'][a][b], P['Rcal'][a][b])) == 0
               for a, b in COMP8)
    Eg = ricw.E_reduced(gh, gh, JR)
    ok_a = all(val(Eg[a][b]) == val(ricw.sc(-2, P['Rich'][a][b])) for a, b in COMP8)
    # N(t h) / t^2 for t = 1e-3 and 1e-6: converge (difference O(t))
    out = []
    for t in (Fr(1, 1000), Fr(1, 10 ** 6)):
        ht = [[ricw.sc(t, h[a][b]) for b in R5] for a in R5]
        Pt = ricw.chapter_pieces(gh, ht, JR)
        out.append([val(Pt['Nh'][a][b]) / t ** 2 for a, b in COMP8])
    rel = max(abs(float(x - y)) for x, y in zip(*out)) / max(1e-300, max(abs(float(y)) for y in out[1]))
    return ok_c, ok_a, rel


# ------------------------------------------------------------------ T4 (against WP-DN1's symbolic Ricci)
def t4(seedv=7):
    from flint import arb, ctx
    ctx.prec = 256
    ctx.cap = max(ctx.cap, 400)
    import source
    from b7 import DERS
    fs = source.ricci_funcs()
    rng = random.Random(seedv)
    flds = {}
    for n, base in zip(ricw.FN if hasattr(ricw, 'FN') else ['g1', 'g2', 'g3', 'W', 'b'],
                       [Fr(1, 3), Fr(-1, 4), Fr(1, 5), Fr(1, 7), Fr(1, 9)]):
        j = ricw.rand_jet(rng, Fr(1, 3), base)
        flds[n] = Jet({k: arb(v.numerator) / v.denominator for k, v in j.c.items()})
    ex = {n: JR.exp(flds[n]) for n in flds}
    b = flds['b']
    e2W = JR.exp(flds['W'] * 2)
    g = sym8([ex['g1'] * b * b, e2W * (-2), None, (ex['g1'] * b) * (-1), None, ex['g1'], ex['g2'], ex['g3']])
    gi = ricw.inverse(g, JR)
    Gm = ricw.christoffel(g, gi, JR)
    Ric = ricw.ricci(Gm, JR)
    fact = lambda dd: (2 if 2 in dd else 1)
    args = []
    for n in ['g1', 'g2', 'g3', 'W', 'b']:
        for dd in DERS:
            args.append(flds[n].c.get(dd, arb(0)) * fact(dd))
    worst = 0
    for (a, bb) in COMP8:
        mine = val(Ric[a][bb])
        theirs = fs[(a, bb)](*args)
        dif = abs(float((mine - theirs).mid()))
        worst = max(worst, dif)
    # control: perturb one field's second derivative in WP-DN1's arguments only
    args2 = list(args)
    args2[DERS.index((0, 0, 2))] = args2[DERS.index((0, 0, 2))] + arb('1e-6')     # g1_xx
    wc = max(abs(float((val(Ric[a][bb]) - fs[(a, bb)](*args2)).mid())) for a, bb in COMP8)
    return worst, wc


# ------------------------------------------------------------------ T5 (exact vacuum solution: the seed)
def seed_metric(v0, x0, pert11=None):
    from flint import arb, arb_series, ctx
    import b7
    b7.LB = 7
    Rj, Wj, _ = b7.seed_series(arb(v0))

    def uvjet(J2):
        c = {}
        for (i, j) in [(0, 0), (1, 0), (2, 0)]:
            cs = J2.c[(i, 0)].coeffs()
            for k in range(3 - i):
                if k < len(cs):
                    c[(k, i, 0)] = cs[k]
        return Jet(c)
    R = uvjet(Rj)
    W = uvjet(Wj)
    X = arb_series([arb(x0), arb(1)], prec=3)

    def xjet(s):
        return Jet({(0, 0, k): q for k, q in enumerate(s.coeffs()[:3])})
    R2 = R * R
    g11 = R2 * xjet((1 + X) / 2)
    if pert11:
        g11 = g11 + g11 * Jet({(2, 0, 0): arb(pert11)})
    g = sym8([None, JR.exp(W * 2) * (-2), None, None, None, R2 * xjet((4 * (1 - X * X)).inv()), g11,
              R2 * xjet((1 - X) / 2)])
    return g


def t5():
    from flint import arb, ctx
    ctx.prec = 256
    g = seed_metric('1.7', '0.3')
    E = ricw.E_reduced(g, g, JR)
    w = max(abs(float(val(E[a][b]).mid())) + float(val(E[a][b]).rad()) for a, b in COMP8)
    gp = seed_metric('1.7', '0.3', pert11='1e-3')
    Ep = ricw.E_reduced(gp, gp, JR)
    wp = max(abs(float(val(Ep[a][b]).mid())) for a, b in COMP8)
    # and with a different background (the perturbed seed as g-hat): E(g; ghat) = -2Ric(g) + gauge; Ric(g) = 0 still,
    # Upsilon != 0 -> E != 0 in general; the gauge-invariant check is Ric itself
    return w, wp


def main():
    t00 = time.process_time()
    rng = random.Random(20261213)
    bad, off, ctrl = t0_sympy()
    chk('T0 sympy: second-derivative part of -2Ric^W = g^{ls} d_l d_s g_ab for all 8 components', bad == 0 and off == 0,
        'nonzero differences %d, off-class %d' % (bad, off))
    nchk('T0 without the gauge term (Ric alone) the uv component is not g^{ls} d_l d_s g_uv', not ctrl)
    for nm, bg in (('general', bg_general), ('double-null', bg_doublenull)):
        ok, drops, gh, h, P = t1(rng, bg)
        chk('T1 eq:tl5-hf-n exact, %s background' % nm, ok)
        for dr, okd in drops.items():
            nchk('T1 %s background with %s dropped' % (nm, dr), okd)
        if nm == 'general':
            ok_c, ok_a, rel = t3(rng, gh, h, P)
            chk('T3 c(ghat^-1)h = -Rcal h exact', ok_c)
            chk('T3 E(ghat) = -2 Ric-hat exact (Upsilon(ghat) = 0)', ok_a)
            chk('T3 N(t h)/t^2 converges as t -> 0 (N quadratic)', rel < 1e-2, 'rel diff %.2e' % rel)
    bad, n, want, E0, E1, gi, ghi = t2(rng)
    chk('T2 principal symbol exact: E(g + m) - E(g) = g^{ls} d_l d_s m componentwise (48 weights)', bad == 0,
        '%d of %d components differ' % (bad, n))
    # control: the same prediction with ghat^{ls} in place of g^{ls} (the principal part of L-hat alone) must fail
    nchk('T2 prediction with ghat^{ls} in place of g^{ls}', t2_hat_ok)
    w, wc = t4()
    chk('T4 Ric of the double-null class = WP-DN1 ricci_full (random field jets)', w < 1e-60, 'max diff %.2e' % w)
    nchk('T4 a perturbed g1_xx argument agrees', wc < 1e-60, 'max diff %.2e' % wc)
    w, wp = t5()
    chk('T5 the seed is vacuum: |E| at (u, v, x) = (-10, 1.7, 0.3)', w < 1e-60, 'max %.2e' % w)
    nchk('T5 seed with g_11 (1 + 1e-3 du^2) is vacuum', wp < 1e-60, 'max %.2e' % wp)
    cpu = time.process_time() - t00
    print('\n'.join(LINES))
    print('OPCHECK', 'PASS' if OK[0] else 'FAIL', 'cpu %.1f s' % cpu)
    if len(sys.argv) > 2 and sys.argv[1] == '--out':
        md5 = lambda p: hashlib.md5(open(p, 'rb').read()).hexdigest()
        json.dump({'pass': OK[0], 'lines': LINES, 'cpu': cpu,
                   'code': {f: md5(os.path.join(HERE, f)) for f in ('opcheck.py', 'ricw.py', 'source.py')},
                   'inputs': {'ricci_full.pkl': md5(source.PKL) if 'source' in sys.modules else None}},
                  open(sys.argv[2], 'w'), indent=1)
    sys.exit(0 if OK[0] else 1)


if __name__ == '__main__':
    import source
    main()
