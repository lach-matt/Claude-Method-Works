#!/usr/bin/env python3
"""WP-DN2: the development g' on N1 = {u=-10} x [1/2, 7/2] x S^3 at one x, with every v-step a Taylor model.

x is either a real ball (a Chebyshev node) or a complex box (acb ball on the Bernstein ellipse).  The equations and
the stage order are WP-DN1's dev_n1.py (R-WP-DN1's fixed copy, code/base/dev_n1.py):
  r' = f(r)/2 (eq:cone-v); data W, m, n (eq:cone-data);  R'' = 2W'R' - (R/3)(P'^2+Q'^2+(P'+Q')^2);
  q' = 16 R^3 ff, s' = q e^{2W+2(P+Q)}/R^5 (eq:tl5-cip-shift);  y' = C y + S (y = d_u(g1,g2,g3), Ric_AB = 0);
  W_u' = W_uv (Ric(e3,e4) = 0, no W_u in it);  Z' = aZ Z + bZ (d_u Ric(e4,d_x) = 0), b_u' = Z.
Every stage after r is linear in its unknown (asserted symbolically in build()).

One step [v_k, v_k + h] (Lohner's scheme, all in python-flint balls):
  (a) the Taylor coefficients of every series about v_k with the state S_k: Picard in truncated series fixes one
      coefficient per iteration, so all N coefficients are enclosures of the exact ones (for every state in S_k);
  (b) an a priori box B with S_k + [0,h] F([v_k, v_k+h], B) inside B (F from the same code at the step ball, short
      series): by Picard-Lindelof the solution exists on the step and stays in B (B is a product of discs/intervals,
      hence convex; the mean value of F along the step lies in the convex hull, which covers complex x too);
  (c) the remainder: for any quantity Phi(v, state), Phi(v_k+t) - sum_{j<N} phi_j t^j = t^N * (a mean of the N-th
      Taylor coefficient of Phi at points of the step), and that coefficient is enclosed by the code run at the step
      ball with the state B.  So |remainder| <= h^N |enclosure|.  S_{k+1} = poly(h) + h^N * enclosure.
Quantities returned per step (dev minus seed; the seed is x-independent, so subtracting it keeps every x-jet):
  R, Rv, Ru, m, mv, n, nv, s, sv, su, Pu, Qu, Wu      (W, Wv: dev = seed exactly on N1, eq:cone-data)
Usage: devr.py --mode node --seed 1 --n 190 --i 0 ...   or   --mode box --seed 1 --rho 2 --nb 32 --ib 0 ...
"""
import argparse, json, os, pickle, sys, time, hashlib
from fractions import Fraction as Fr
import sympy as sp
from flint import arb, acb, arb_series, acb_series, arb_poly, acb_poly, ctx

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from xj import XJ

EQS = os.path.join(HERE, 'ricci_sym.pkl')
QUANT = ['R', 'Rv', 'Ru', 'm', 'mv', 'n', 'nv', 's', 'sv', 'su', 'Pu', 'Qu', 'Wu']
STATE = ['R', 'Rv', 'q', 's', 'y0', 'y1', 'y2', 'Wu', 'Z', 'bu']


def setup(prec):
    ctx.prec = prec
    ctx.cap = 400   # python-flint: scalars mixed into series are cut to cap terms (default 10); every series below
    #                 is also built with an explicit prec= (its length), which flint tracks through every operation


setup(256)   # at import: arbs made by a caller before Dev() would otherwise carry 53-bit radii


def load_eqs(path=EQS):
    d = pickle.load(open(path, 'rb'))
    return {k: eval(v, dict(sp.__dict__)) for k, v in d.items()}


def build(E):
    """lambdified coefficient functions; asserts the linear structure the truncation argument and lemma A use"""
    S = sp.Symbol
    yu = [S('g1_u'), S('g2_u'), S('g3_u')]
    yuv = [S('g1_uv'), S('g2_uv'), S('g3_uv')]
    sol = []
    for e, t in zip([E['E5x'], E['E51'], E['E52']], yuv):
        r = sp.solve(e, t)
        assert len(r) == 1
        sol.append(sp.expand(r[0]))
    C = [[sp.expand(sp.diff(s, y)) for y in yu] for s in sol]
    for row in C:
        for c in row:
            assert not (c.free_symbols & set(yu)), 'E5 not linear in d_u g'
    S0 = [sp.expand(s.subs({y: 0 for y in yu})) for s in sol]
    for s_ in sol:
        assert not (s_.free_symbols & {S('W_u'), S('b_u'), S('b_uv')}), 'E5 involves later unknowns'
    wuv = sp.solve(E['E6'], S('W_uv'))
    assert len(wuv) == 1
    wuv = sp.expand(wuv[0])
    assert S('W_u') not in wuv.free_symbols, 'W_uv depends on W_u'
    assert not (wuv.free_symbols & {S('b_u'), S('b_uv')})
    zv = sp.solve(E['E3u'], S('b_uvv'))
    assert len(zv) == 1
    zv = sp.expand(zv[0])
    aZ = sp.expand(sp.diff(zv, S('b_uv')))
    assert S('b_uv') not in aZ.free_symbols, 'E3u not linear in Z'
    assert S('b_u') not in zv.free_symbols, 'E3u involves b_u'
    bZ = sp.expand(zv.subs(S('b_uv'), 0))
    exprs = {'C%d%d' % (i, j): C[i][j] for i in range(3) for j in range(3)}
    exprs.update({'S%d' % i: S0[i] for i in range(3)})
    exprs.update({'Wuv': wuv, 'aZ': aZ, 'bZ': bZ})
    funcs = {}
    for k, e in exprs.items():
        args = sorted(e.free_symbols, key=lambda s: s.name)
        for r in e.atoms(sp.Rational):
            if not r.is_Integer:
                assert r.q & (r.q - 1) == 0, 'non-dyadic rational %s' % r
        f = sp.lambdify(args, e, modules=[{'exp': lambda a: a.exp()}], cse=True)
        funcs[k] = (f, [a.name for a in args])
    return funcs


def call(funcs, k, D):
    f, names = funcs[k]
    return f(*[D[n] for n in names])


def tr(q, L):
    if isinstance(q, XJ):
        return XJ([type(c)(c.coeffs()[:L], prec=L) for c in q.c])
    return type(q)(q.coeffs()[:L], prec=L)


def coef(s, j):
    c = s.coeffs()
    if j < len(c):
        return c[j]
    if j >= s.prec:
        raise ValueError('coefficient %d beyond series precision %d' % (j, s.prec))
    return type(c[0])(0) if c else arb(0)


def Q(q):
    """exact rational -> arb ball"""
    q = Fr(q)
    return arb(q.numerator) / q.denominator


def grid():
    """v-steps (exact rationals): 30 of 39/800 to 157/80, two of 3/80 over the blend [157/80, 163/80], 30 of 39/800"""
    pts = [Fr(1, 2) + k * Fr(39, 800) for k in range(31)]
    assert pts[-1] == Fr(157, 80)
    pts += [Fr(2), Fr(163, 80)]
    pts += [Fr(163, 80) + k * Fr(39, 800) for k in range(1, 31)]
    assert pts[-1] == Fr(7, 2)
    return list(zip(pts[:-1], pts[1:]))


def vofr(r):
    return 2 * (r - 10) + (11 * (r - 1) / (9 * (r + 1))).log()


def r_s_newton():
    """interval Newton for v(r) = 1/2 on X0 = [10.24, 10.26]: N(X) = m - (v(m) - 1/2)/v'(X), v' = 2/f > 0"""
    X = arb('10.25', '0.01')
    half = arb(1) / 2
    for it in range(40):
        m = arb(X.mid())
        fX = 1 - 1 / (X * X)
        Nx = m - (vofr(m) - half) / (2 / fX)
        if it == 0:
            assert X.contains(Nx), 'interval Newton: no contraction'
        X = Nx.intersection(X) if X.overlaps(Nx) else None
        assert X is not None
    return X


class Dev:
    def __init__(self, seed, x0, K=4, cplx=False, prec=256):
        setup(prec)
        self.seed = seed
        self.cplx = cplx
        self.SER = acb_series if cplx else arb_series
        self.NUM = acb if cplx else arb
        self.x0 = acb(x0) if cplx else arb(x0)
        self.K = K
        self.L = K + 1
        self.lam = arb(1) if seed == 1 else 1 / arb(10).sqrt()
        self.f10 = 1 - arb(1) / 100
        self.pi = arb.pi()
        self.funcs = build(load_eqs())
        self.zero_trunc = False      # negative control: drop the truncation remainder

    # ---- one-variable helpers -------------------------------------------------------------------------------
    def safelog(self, z):
        """a log of z analytic on the ball: principal branch unless the ball sits on the negative real axis
        (only g1 enters the equations undifferentiated, through exp(g1), so the branch is immaterial)"""
        if self.cplx and z.real.mid() + z.real.rad() < 0:
            return (-z).log() + acb(0, 1) * self.pi
        return z.log()

    def xlog(self, a, NN):
        """log of an x-only jet (components constant in v): x-Taylor recurrence, constant term by safelog"""
        n = [coef(c, 0) for c in a.c]
        y = [self.safelog(n[0])]
        i0 = 1 / n[0]
        for j in range(1, len(n)):
            s = n[j] * j
            for k in range(1, j):
                s = s - y[k] * n[j - k] * k
            y.append(s * i0 / j)
        return XJ.numbers(y, NN, self.SER)

    def lift(self, vals, NN):
        return XJ.numbers(vals, NN, self.SER)

    # ---- the series of every stage about a base point V0 (number or ball) with a state (balls) ---------------
    def series_at(self, V0, st, NN):
        SER, L, funcs = self.SER, self.L, self.funcs
        X = XJ([SER([self.x0], prec=NN), SER([1], prec=NN)] + [SER([0], prec=NN)] * (L - 2))
        V = arb_series([V0, arb(1)], prec=NN)
        r0 = arb_series([st['r']], prec=NN)
        r = r0
        for it in range(NN + 1):
            rt = tr(r, min(it + 2, NN))
            r = r0 + ((1 - (rt * rt).inv()) / 2).integral()
        f = 1 - (r * r).inv()
        W = (f / (2 * self.f10)).log() / 2
        th = V / self.lam
        sn = (self.pi * (V - arb(1) / 2) / 3).sin()
        env = sn * sn * sn * sn
        rr = r.rsqrt()
        phi = (self.lam / 2) * rr * rr * rr * env
        s_, c_ = th.sin_cos()
        hx = (2 / (1 + X * X)).powr(arb(1) / 2)
        m = hx * XJ.series(phi * c_, L)
        n = hx * XJ.series(phi * s_, L)
        P = (2 * (1 + X) * m - (1 - X) * n) / 3
        Qq = (2 * (1 - X) * n - (1 + X) * m) / 3
        Pv, Qv = P.dv(), Qq.dv()
        Sdat = Pv * Pv + Qv * Qv + (Pv + Qv) * (Pv + Qv)
        Wj = XJ.series(W, L)
        Wv = Wj.dv()
        R0, Rv0 = self.lift(st['R'], NN), self.lift(st['Rv'], NN)
        R, Rv = R0, Rv0
        for it in range(NN + 1):
            Lt = min(it + 2, NN)
            Rt, Rvt = tr(R, Lt), tr(Rv, Lt)
            R, Rv = R0 + Rvt.integral(), Rv0 + (2 * Wv * Rvt - Rt * Sdat / 3).integral()
        mv, nv = m.dv(), n.dv()
        Rx = R.dx()
        ff = 2 * (Rv / R).dx() + (Pv + Qv).dx() + (mv - nv) / 2 + (Rx / R + P.dx()) * (1 + X) * mv \
            + (Rx / R + Qq.dx()) * (1 - X) * nv
        q = self.lift(st['q'], NN) + (16 * R * R * R * ff).integral()
        ePQ = (2 * Wj + 2 * (P + Qq)).exp()
        R5i = (R * R * R * R * R).inv()
        sv = q * ePQ * R5i
        sh = self.lift(st['s'], NN) + sv.integral()
        beta = (1 - X * X) * sh
        lnR = R.log()
        g1 = 2 * lnR - 2 * (P + Qq) - self.xlog(4 * (1 - X * X), NN)
        g2 = 2 * lnR + self.xlog((1 + X) / 2, NN) + 2 * P
        g3 = 2 * lnR + self.xlog((1 - X) / 2, NN) + 2 * Qq
        D = {}
        for nm, g in (('g1', g1), ('g2', g2), ('g3', g3), ('b', beta), ('W', Wj)):
            gv, gx = g.dv(), g.dx()
            D[nm], D[nm + '_v'], D[nm + '_x'] = g, gv, gx
            D[nm + '_vx'], D[nm + '_xx'], D[nm + '_vv'] = gv.dx(), gx.dx(), gv.dv()
        Cm = [[call(funcs, 'C%d%d' % (i, j), D) for j in range(3)] for i in range(3)]
        Sv = [call(funcs, 'S%d' % i, D) for i in range(3)]
        y0 = [self.lift(st['y%d' % i], NN) for i in range(3)]
        y = y0
        for it in range(NN + 1):
            Lt = min(it + 2, NN)
            yt = [tr(t, Lt) for t in y]
            y = [y0[i] + (Sv[i] + Cm[i][0] * yt[0] + Cm[i][1] * yt[1] + Cm[i][2] * yt[2]).integral() for i in range(3)]
        yuv = [Sv[i] + Cm[i][0] * y[0] + Cm[i][1] * y[1] + Cm[i][2] * y[2] for i in range(3)]
        for i, nm in enumerate(('g1', 'g2', 'g3')):
            D[nm + '_u'], D[nm + '_uv'], D[nm + '_ux'], D[nm + '_uvx'] = y[i], yuv[i], y[i].dx(), yuv[i].dx()
        Wuv = call(funcs, 'Wuv', D)
        Wu = self.lift(st['Wu'], NN) + Wuv.integral()
        D['W_uv'], D['W_u'], D['W_ux'], D['W_uvx'] = Wuv, Wu, Wu.dx(), Wuv.dx()
        aZ, bZ = call(funcs, 'aZ', D), call(funcs, 'bZ', D)
        Z0 = self.lift(st['Z'], NN)
        Z = Z0
        for it in range(NN + 1):
            Z = Z0 + (aZ * tr(Z, min(it + 2, NN)) + bZ).integral()
        bu = self.lift(st['bu'], NN) + Z.integral()
        Ru = R * (y[0] + y[1] + y[2]) / 6
        r3i = (r * r * r).inv()
        quant = {'R': R - r, 'Rv': Rv - f / 2, 'Ru': Ru + f / self.f10, 'm': m, 'mv': mv, 'n': n, 'nv': nv,
                 's': sh, 'sv': sv, 'su': bu / (1 - X * X), 'Pu': y[1] / 2 - Ru / R, 'Qu': y[2] / 2 - Ru / R,
                 'Wu': Wu - (arb(1) / 1000 - r3i) / self.f10}
        state = {'R': R, 'Rv': Rv, 'q': q, 's': sh, 'y0': y[0], 'y1': y[1], 'y2': y[2], 'Wu': Wu, 'Z': Z, 'bu': bu}
        return r, state, quant

    # ---- initial state on S (v = 1/2): the seed's (WP-DN1 dev_n1.py, lem:tl5-cip-jets) ------------------------
    def initial(self, rs):
        L = self.L
        f = 1 - 1 / (rs * rs)
        z = [self.NUM(0)] * L
        c = lambda a: [self.NUM(a)] + [self.NUM(0)] * (L - 1)
        Ru0 = -f / self.f10
        gu0 = 2 * Ru0 / rs
        return {'r': rs, 'R': c(rs), 'Rv': c(f / 2), 'q': list(z), 's': list(z), 'y0': c(gu0), 'y1': c(gu0),
                'y2': c(gu0), 'Wu': c((arb(1) / 1000 - 1 / (rs * rs * rs)) / self.f10), 'Z': list(z), 'bu': list(z)}

    # ---- ball helpers ---------------------------------------------------------------------------------------
    def U(self):
        return acb(arb(0, 1), arb(0, 1)) if self.cplx else arb(0, 1)

    def widen(self, z, w):
        return z + w * self.U()

    @staticmethod
    def size(z):
        """upper bound of |z|"""
        a = abs(z)
        return a.mid() + a.rad()

    def poly_eval(self, cs, t):
        P = acb_poly(cs) if self.cplx else arb_poly(cs)
        return P(acb(t) if self.cplx else t)

    # ---- one step -------------------------------------------------------------------------------------------
    def step(self, a, b, S, N, want_coeffs=True, maxit=30):
        NN = N + 4
        va, h = Q(a), Q(b - a)
        TAU = (arb(0, 1) + 1) * (Q(b - a) / 2)          # contains [0, h]
        TAU = TAU.union(arb(0)).union(h)
        VB = va + TAU                                    # the step ball
        rA, stA, qA = self.series_at(va, S, NN)          # (a)
        # (b) a priori box
        B = {'r': arb_poly([coef(rA, j) for j in range(N)])(TAU)}   # r is real (a function of v)
        for k in STATE:
            B[k] = [self.poly_eval([coef(c, j) for j in range(N)], TAU) for c in stA[k].c]
        B['r'] = B['r'] + (self.size(B['r']) * arb('1e-30') + arb('1e-60')) * arb(0, 1)
        for k in STATE:
            B[k] = [self.widen(z, self.size(z) * arb('1e-30') + arb('1e-60')) for z in B[k]]
        ok = False
        for it in range(maxit):
            rB, stB, qB = self.series_at(VB, B, 4)
            I = {'r': S['r'] + TAU * coef(rB, 1)}
            for k in STATE:
                I[k] = [S[k][j] + TAU * coef(stB[k].c[j], 1) for j in range(min(len(S[k]), len(stB[k].c)))]
            ok = B['r'].contains(I['r']) and all(B[k][j].contains(I[k][j]) for k in STATE for j in range(len(I[k])))
            if ok:
                break
            nb = {'r': B['r'].union(I['r'])}
            nb['r'] = nb['r'] + (nb['r'].rad() + arb('1e-60')) * arb(0, 1)
            for k in STATE:
                L = min(len(B[k]), len(I[k]))
                nb[k] = []
                for j in range(L):
                    u = B[k][j].union(I[k][j])
                    nb[k].append(self.widen(u, (abs(u - I[k][j]).rad() + self.size(u - I[k][j])) * arb('0.5') + arb('1e-60')))
            B = nb
        if not ok:
            raise RuntimeError('a priori enclosure failed on [%s, %s]' % (a, b))
        # quantities over the whole step (complex boxes use this)
        qsup = {k: [self.size(coef(c, 0)) for c in qB[k].c] for k in QUANT}
        # (c) remainder
        rC, stC, qC = self.series_at(VB, B, NN)
        hN = h ** N
        z = (lambda w: w * 0) if self.zero_trunc else (lambda w: w)
        Sn = {'r': arb_poly([coef(rA, j) for j in range(N)])(h) + z(hN * coef(rC, N))}
        for k in STATE:
            L = min(len(stA[k].c), len(stC[k].c))
            Sn[k] = [self.poly_eval([coef(stA[k].c[j], i) for i in range(N)], h) + z(hN * coef(stC[k].c[j], N))
                     for j in range(L)]
        out = {'qsup': qsup, 'Bsize': {k: [self.size(t) for t in B[k]] for k in STATE}, 'apriori_it': it}
        out['Bsize']['r'] = [self.size(B['r'])]
        if want_coeffs:
            out['coeffs'] = {k: [[coef(c, j) for j in range(N)] for c in qA[k].c] for k in QUANT}
            L = {k: min(len(qA[k].c), len(qC[k].c)) for k in QUANT}
            out['rem'] = {k: [z(coef(qC[k].c[j], N)) for j in range(L[k])] for k in QUANT}
            out['r'] = [coef(rA, j) for j in range(N)]
            out['r_rem'] = z(coef(rC, N))
            out['rB'] = B['r']
        return Sn, out


def node_x(n, i):
    """first-kind Chebyshev node x_i = cos((2i+1) pi/(2n)), i = 0..n-1"""
    return ((2 * i + 1) * arb.pi() / (2 * n)).cos()


def box_center_radius(rho, nb, ib):
    """box ib of nb covering the upper half of dE_rho: theta in [ib, ib+1] pi/nb; z(theta) = (rho e^{i theta} +
    e^{-i theta}/rho)/2; radius = (dtheta/2) max|z'| = (dtheta/2)(rho + 1/rho)/2, times 1 + 2^-20"""
    rho = Q(rho)
    th = (2 * ib + 1) * arb.pi() / (2 * nb)
    c = (rho * acb(th.cos(), th.sin()) + acb(th.cos(), -th.sin()) / rho) / 2
    rad = (arb.pi() / (2 * nb)) * (rho + 1 / rho) / 2 * (1 + arb(2) ** -20)
    rad = rad.mid() + rad.rad()
    return c, rad


def run(dev, N, steps=None, hat=None, log=None, vstop=None):
    """develop over the grid; returns the per-step outputs and the end state"""
    rs = r_s_newton()
    S = dev.initial(rs)
    res = []
    for k, (a, b) in enumerate(steps or grid()):
        if vstop is not None and a >= vstop:
            break
        t0 = time.process_time()
        S, out = dev.step(a, b, S, N, want_coeffs=hat is not None)
        out['k'], out['a'], out['b'] = k, str(a), str(b)
        if hat is not None:
            out['e'] = hat.erange(k, a, b, out, dev)
            del out['coeffs'], out['rem'], out['r']
        out['cpu'] = time.process_time() - t0
        res.append(out)
        if log:
            log('step %d [%s,%s] it %d cpu %.1f r %s' % (k, a, b, out['apriori_it'], out['cpu'], S['r'].str(12)))
    return rs, S, res


def ser(o):
    """serialise arbs/acbs as strings (enclosures)"""
    if isinstance(o, (arb, acb)):
        return o.str(30, radius=True) if isinstance(o, arb) else str(o)
    if isinstance(o, dict):
        return {str(k): ser(v) for k, v in o.items()}
    if isinstance(o, (list, tuple)):
        return [ser(v) for v in o]
    return o


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--mode', choices=['node', 'box'], required=True)
    ap.add_argument('--seed', type=int, default=1)
    ap.add_argument('--n', type=int, default=190)
    ap.add_argument('--i', type=int, default=0)
    ap.add_argument('--rho', default='2')
    ap.add_argument('--nb', type=int, default=32)
    ap.add_argument('--ib', type=int, default=0)
    ap.add_argument('--N', type=int, default=40)
    ap.add_argument('--K', type=int, default=4)
    ap.add_argument('--prec', type=int, default=256)
    ap.add_argument('--hat', default=None, help='hat prep pickle (node mode)')
    ap.add_argument('--vstop', default=None)
    ap.add_argument('--zero-trunc', action='store_true', help='negative control: truncation remainder set to zero')
    ap.add_argument('--out', required=True)
    a = ap.parse_args()
    setup(a.prec)
    t0 = time.process_time()
    if a.mode == 'node':
        x = node_x(a.n, a.i)
        dev = Dev(a.seed, x, a.K, cplx=False, prec=a.prec)
        meta = {'mode': 'node', 'n': a.n, 'i': a.i, 'x': x.str(40, radius=True)}
    else:
        c, rad = box_center_radius(a.rho, a.nb, a.ib)
        x = acb(arb(c.real.mid(), rad), arb(c.imag.mid(), rad))
        dev = Dev(a.seed, x, a.K, cplx=True, prec=a.prec)
        meta = {'mode': 'box', 'rho': a.rho, 'nb': a.nb, 'ib': a.ib, 'x': str(x)}
    dev.zero_trunc = a.zero_trunc
    hat = None
    if a.hat:
        import ghatr
        hat = ghatr.HatNode(a.hat, x, a.K)
        meta['hat'] = hat.meta
    log = lambda s: print(s, flush=True)
    vstop = Fr(a.vstop) if a.vstop else None
    rs, S, res = run(dev, a.N, hat=hat, log=log, vstop=vstop)
    meta.update({'seed': a.seed, 'N': a.N, 'K': a.K, 'prec': a.prec, 'zero_trunc': a.zero_trunc,
                 'rs': rs.str(40, radius=True), 'cpu': time.process_time() - t0,
                 'code_md5': hashlib.md5(open(os.path.abspath(__file__), 'rb').read()).hexdigest(),
                 'eqs_md5': hashlib.md5(open(EQS, 'rb').read()).hexdigest()})
    if res and res[-1]['b'] == '7/2':
        meta['r_e'] = S['r'].str(40, radius=True)
    tmp = a.out + '.tmp'
    with open(tmp, 'w') as fh:
        json.dump({'meta': meta, 'steps': ser(res)}, fh)
    os.replace(tmp, a.out)
    print('done cpu %.1f' % meta['cpu'])


if __name__ == '__main__':
    main()
