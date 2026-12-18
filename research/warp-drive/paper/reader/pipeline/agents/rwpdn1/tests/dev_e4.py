#!/usr/bin/env python3
"""WP-DN1, task B4: the development side on N1 = {u=-10} x [1/2, 7/2] x S^3, per seed, at one x.

Taylor method in v (flint arb_series, length N, steps of h) with x-jets (xjet.XJ, order K) for x-derivatives.
Stages on each step:
  data      r' = f(r)/2; W = ln(f(r)/(2f(10)))/2; m, n, P, Q of eq:cone-data (87:126-139)
  R         Raychaudhuri in v-form, eq:cone-raychaudhuri (87:96) = 0:  R'' = 2W'R' - (R/3)(P'^2+Q'^2+(P'+Q')^2)
  shift     d_v(R^5 e^{-2W-2(P+Q)} d_v s) = 16 R^3 frak_f  (eq:tl5-cip-shift, 87:1441, regular form; W_x = 0)
  transv.   (g1_u, g2_u, g3_u) from Ric_AB = 0 (fifth line of eq:tl5-cip-ricci; sympy, ricci_sym.py)
            W_u from Ric(e3,e4) = 0 (sixth line); Z = d_v d_u beta from d_u Ric(e4, d_x) = 0 (third line),
            beta_u = int Z  -- lem:tl5-cip-jets (b)
  rho       quadrature of lem:tl5-xt-rho (b) (87:2990), compared with R_u = R (g1_u+g2_u+g3_u)/6.
Initial values on S (v = 1/2): data R = r_s, R_v = f(r_s)/2, s = q = 0; transverse = the seed's
(R_u = -f(r_s)/f(10), m_u = n_u = 0, 2W_u = f'(R)R_u/f(R) + f'(10)/f(10), beta_u = Z = 0).
g1 = ln G_x, g2 = ln gamma_11, g3 = ln gamma_22 (see ricci_sym.py).

Usage: dev_n1.py --seed 1|2 --x X [--N 40 --h 0.05 --K 4 --nout 10 --amp 1 --out FILE]
--amp 0 gives the seed itself (control: transverse derivatives must equal the seed's closed form).
"""
import argparse, os, pickle, sys, time
import sympy as sp
from flint import arb, arb_series, arb_poly, ctx
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from xjet import XJ

HERE = os.path.dirname(os.path.abspath(__file__))


def load_eqs():
    d = pickle.load(open(os.path.join(HERE, '..', 'repro', 'out', 'ricci_sym.pkl'), 'rb'))
    d.update(pickle.load(open(os.path.join(HERE, 'out', 'e4.pkl'), 'rb')))  # [R-WP-DN1] E4 = Ric(e3, d_x)
    return {k: eval(v, dict(sp.__dict__)) for k, v in d.items()}


def build(E):
    S = sp.Symbol
    yu = [S('g1_u'), S('g2_u'), S('g3_u')]
    yuv = [S('g1_uv'), S('g2_uv'), S('g3_uv')]
    sol = []
    for e, t in zip([E['E5x'], E['E51'], E['E52']], yuv):
        r = sp.solve(e, t)
        assert len(r) == 1
        sol.append(sp.expand(r[0]))
    # linear in yu?
    C = [[sp.expand(sp.diff(s, y)) for y in yu] for s in sol]
    for row in C:
        for c in row:
            assert not (c.free_symbols & set(yu)), 'E5 not linear in d_u g'
    S0 = [sp.expand(s.subs({y: 0 for y in yu})) for s in sol]
    wuv = sp.solve(E['E6'], S('W_uv'))
    assert len(wuv) == 1
    wuv = sp.expand(wuv[0])
    zv = sp.solve(E['E3u'], S('b_uvv'))
    assert len(zv) == 1
    zv = sp.expand(zv[0])
    aZ = sp.expand(sp.diff(zv, S('b_uv')))
    assert S('b_uv') not in aZ.free_symbols
    bZ = sp.expand(zv.subs(S('b_uv'), 0))
    exprs = {'C%d%d' % (i, j): C[i][j] for i in range(3) for j in range(3)}
    exprs.update({'S%d' % i: S0[i] for i in range(3)})
    exprs.update({'Wuv': wuv, 'aZ': aZ, 'bZ': bZ, 'E3': E['E3'], 'E1': E['E1'], 'E4': E['E4']})
    funcs = {}
    for k, e in exprs.items():
        args = sorted(e.free_symbols, key=lambda s: s.name)
        for r in e.atoms(sp.Rational):
            if not r.is_Integer:
                q = r.q
                assert q & (q - 1) == 0, 'non-dyadic rational %s' % r
        f = sp.lambdify(args, e, modules=[{'exp': lambda a: a.exp()}], cse=True)
        funcs[k] = (f, [a.name for a in args])
    return funcs


def tr(q, L):
    """truncate every series of an XJ (or an arb_series) to length L"""
    if isinstance(q, XJ):
        return XJ([arb_series(c.coeffs()[:L], prec=L) for c in q.c])
    return arb_series(q.coeffs()[:L], prec=L)


def call(funcs, k, D):
    f, names = funcs[k]
    return f(*[D[n] for n in names])


class Run:
    def __init__(self, seed, x0, N=40, h='0.05', K=4, nout=10, amp=1, prec=256):
        ctx.prec = prec
        ctx.cap = 400  # flint series cap: scalars mixed into arb_series are truncated to cap terms (default 10)
        self.N, self.NN = N, N + 3
        self.h = arb(h)
        self.K = K
        self.L = K + 1
        self.nout = nout
        self.lam = arb(1) if seed == 1 else 1 / arb(10).sqrt()
        self.amp = arb(amp)
        self.x0 = arb(x0)
        self.pi = arb.pi()
        self.f10 = 1 - arb(1) / 100

    def f(self, r):
        return 1 - 1 / (r * r)

    def vofr(self, r):
        return 2 * (r - 10) + (11 * (r - 1) / (9 * (r + 1))).log()

    def r_of_v(self, v):
        r = arb(10) + v / 2
        for _ in range(60):
            r = r - (self.vofr(r) - v) / (2 / self.f(r))
        return arb(r.mid())

    def run(self, funcs, vend='3.5'):
        N, NN, L = self.N, self.NN, self.L
        h = self.h
        nsteps = int(round(float((arb(vend) - arb('0.5')) / h)))
        rs = self.r_of_v(arb('0.5'))
        # initial values
        z = lambda: XJ.const(0, L, NN)
        st = {}
        st['r'] = rs
        st['R'] = XJ.const(rs, L, NN)
        st['Rv'] = XJ.const(self.f(rs) / 2, L, NN)
        st['q'] = z()
        st['s'] = z()
        Ru0 = -self.f(rs) / self.f10
        gu0 = 2 * Ru0 / rs
        st['y'] = [XJ.const(gu0, L, NN) for _ in range(3)]
        st['Wu'] = XJ.const((arb(1) / 1000 - 1 / rs**3) / self.f10 * arb(os.environ.get('WU_SCALE', '1')), L, NN)  # [R-WP-DN1] control
        st['Z'] = z()
        st['bu'] = z()
        st['Irho'] = z()
        self.rs = rs
        out = []
        t0 = time.time()
        for k in range(nsteps):
            vk = arb('0.5') + k * h
            series, st = self.step(funcs, vk, st)
            pts = [h * j / self.nout for j in range(self.nout)]
            if k == nsteps - 1:
                pts.append(h)
            for dv in pts:
                rec = {'v': vk + dv}
                for name, q in series.items():
                    rec[name] = [arb_poly(c.coeffs())(dv) for c in q.c]
                out.append(rec)
        self.cpu = time.time() - t0
        return out

    def step(self, funcs, vk, st):
        N, NN, L = self.N, self.NN, self.L
        X = XJ([arb_series([self.x0], prec=NN), arb_series([arb(1)], prec=NN)] +
               [arb_series([arb(0)], prec=NN)] * (L - 2))
        V = arb_series([vk, arb(1)], prec=NN)
        # r(v) by Picard
        r = arb_series([st['r']], prec=NN)
        r0 = arb_series([st['r']], prec=NN)
        for it in range(NN + 1):
            rt = tr(r, min(it + 2, NN))
            r = r0 + ((1 - (rt * rt).inv()) / 2).integral()
        f = 1 - (r * r).inv()
        W = (f / (2 * self.f10)).log() / 2
        th = V / self.lam
        env = (self.pi * (V - arb('0.5')) / 3).sin() ** 4
        phi = self.amp * (self.lam / 2) * r.rsqrt() ** 3 * env
        s_, c_ = th.sin_cos()
        hx = (2 / (1 + X * X)).powr(arb('0.5'))
        m = hx * XJ.series(phi * c_, L)
        n = hx * XJ.series(phi * s_, L)
        P = (2 * (1 + X) * m - (1 - X) * n) / 3
        Q = (2 * (1 - X) * n - (1 + X) * m) / 3
        Pv, Qv = P.dv(), Q.dv()
        Sdat = Pv * Pv + Qv * Qv + (Pv + Qv) * (Pv + Qv)
        Wj = XJ.series(W, L)
        Wv = Wj.dv()
        # Raychaudhuri, Picard
        R0, Rv0 = st['R'], st['Rv']
        R, Rv = R0, Rv0
        for it in range(NN + 1):
            Lt = min(it + 2, NN)
            Rt, Rvt = tr(R, Lt), tr(Rv, Lt)
            Rn = R0 + Rvt.integral()
            Rvn = Rv0 + (2 * Wv * Rvt - Rt * Sdat / 3).integral()
            R, Rv = Rn, Rvn
        # shift (regular form)
        mv, nv = m.dv(), n.dv()
        Rx = R.dx()
        ff = 2 * (Rv / R).dx() + (Pv + Qv).dx() + (mv - nv) / 2 + (Rx / R + P.dx()) * (1 + X) * mv \
            + (Rx / R + Q.dx()) * (1 - X) * nv
        q = st['q'] + (16 * R ** 3 * ff).integral()
        sh = st['s'] + (q * (2 * Wj + 2 * (P + Q)).exp() / R ** 5).integral()
        beta = (1 - X * X) * sh
        # metric logs and their derivatives
        lnR = R.log()
        g1 = 2 * lnR - 2 * (P + Q) - (4 * (1 - X * X)).log()
        g2 = 2 * lnR + ((1 + X) / 2).log() + 2 * P
        g3 = 2 * lnR + ((1 - X) / 2).log() + 2 * Q
        D = {}
        for nm, g in (('g1', g1), ('g2', g2), ('g3', g3), ('b', beta), ('W', Wj)):
            D[nm] = g
            D[nm + '_v'] = g.dv()
            D[nm + '_x'] = g.dx()
            D[nm + '_vx'] = g.dv().dx()
            D[nm + '_xx'] = g.dx().dx()
            D[nm + '_vv'] = g.dv().dv()
        # transverse (g1_u, g2_u, g3_u): y' = C y + S
        Cm = [[call(funcs, 'C%d%d' % (i, j), D) for j in range(3)] for i in range(3)]
        Sv = [call(funcs, 'S%d' % i, D) for i in range(3)]
        y0 = st['y']
        y = y0
        for it in range(NN + 1):
            Lt = min(it + 2, NN)
            yt = [tr(t, Lt) for t in y]
            yn = []
            for i in range(3):
                acc = Sv[i] + Cm[i][0] * yt[0] + Cm[i][1] * yt[1] + Cm[i][2] * yt[2]
                yn.append(y0[i] + acc.integral())
            y = yn
        yuv = [Sv[i] + Cm[i][0] * y[0] + Cm[i][1] * y[1] + Cm[i][2] * y[2] for i in range(3)]
        for i, nm in enumerate(('g1', 'g2', 'g3')):
            D[nm + '_u'] = y[i]
            D[nm + '_uv'] = yuv[i]
            D[nm + '_ux'] = y[i].dx()
            D[nm + '_uvx'] = yuv[i].dx()
        Wuv = call(funcs, 'Wuv', D) * arb(os.environ.get('WUV_SCALE', '1'))  # [R-WP-DN1] control 2: breaks the W_u solve (not a gauge mode)
        Wu = st['Wu'] + Wuv.integral()
        D['W_uv'], D['W_u'], D['W_ux'], D['W_uvx'] = Wuv, Wu, Wu.dx(), Wuv.dx()
        aZ = call(funcs, 'aZ', D)
        bZ = call(funcs, 'bZ', D) * arb(os.environ.get('BZ_SCALE', '1'))  # [R-WP-DN1] control 3: breaks the d_u b solve
        Z0 = st['Z']
        Z = Z0
        for it in range(NN + 1):
            Z = Z0 + (aZ * tr(Z, min(it + 2, NN)) + bZ).integral()
        bu = st['bu'] + Z.integral()
        # [R-WP-DN1] the transverse b-derivatives E4 needs
        D['b_u'], D['b_uv'], D['b_ux'], D['b_uvx'] = bu, Z, bu.dx(), Z.dx()
        # rho quadrature (lem:tl5-xt-rho (b))
        Gx = g1.exp()
        bv = D['b_v']
        zeta2 = (-4 * Wj).exp() * Gx * bv * bv / 16
        k1, k2, k3 = g1 / 2, g2 / 2, g3 / 2
        k1x, k2x, k3x = k1.dx(), k2.dx(), k3.dx()
        Rsl = -2 * (-2 * k1).exp() * (k2x.dx() + k3x.dx() + k2x * k2x + k3x * k3x + k2x * k3x - k1x * (k2x + k3x))
        divb = beta.dx() + 3 * beta * Rx / R
        Gq = (R ** 3 / 3) * (2 * Wj).exp() * (2 * zeta2 - Rsl) \
            - (R ** 3 / 6) * (divb.dv() + 3 * beta * (Rv / R).dx() + 6 * (Rv / R) * divb)
        Irho = st['Irho'] + Gq.integral()
        Ru = R * (y[0] + y[1] + y[2]) / 6
        rho = (-(self.rs ** 2) * self.f(self.rs) / self.f10 + Irho) / (R * R)
        # checks: Ric_vx (E3) and Ric_vv (E1) on the data
        E3 = call(funcs, 'E3', D)
        E1 = call(funcs, 'E1', D)
        E4 = call(funcs, 'E4', D)  # [R-WP-DN1] Ric(e3, d_x), not used by the construction
        # r-form check (eq:cone-ricvv / eq:cone-w): d_r^2 R + w R with d_r = (2/f) d_v
        fj = XJ.series(f, L)
        Rr = 2 * Rv / fj
        Rrr = 2 * Rr.dv() / fj
        A = XJ.series((2 / f) * (phi * c_).derivative(), L)
        B = XJ.series((2 / f) * (phi * s_).derivative(), L)
        H = (1 + X) ** 2 * A * A - (1 - X * X) * A * B + (1 - X) ** 2 * B * B
        w = 4 * H / (9 * (1 + X * X))
        rform = Rrr + w * R
        sv = q * (2 * Wj + 2 * (P + Q)).exp() / R ** 5
        series = {'R': R, 'Rv': Rv, 's': sh, 'q': q, 'sv': sv, 'mv': mv, 'nv': nv, 'beta': beta, 'g1u': y[0], 'g2u': y[1], 'g3u': y[2],
                  'Wu': Wu, 'Wuv': Wuv, 'Z': Z, 'bu': bu, 'Ru': Ru, 'rho': rho, 'E3': E3, 'E1': E1, 'E4': E4,
                  'rform': rform, 'm': m, 'n': n, 'W': Wj, 'r': XJ.series(r, 1)}
        h = self.h
        ev = lambda q: XJ([arb_series([arb_poly(c.coeffs())(h)], prec=NN) for c in q.c])
        stn = {'r': arb_poly(r.coeffs())(h), 'R': ev(R), 'Rv': ev(Rv), 'q': ev(q), 's': ev(sh),
               'y': [ev(t) for t in y], 'Wu': ev(Wu), 'Z': ev(Z), 'bu': ev(bu), 'Irho': ev(Irho)}
        # restore jet lengths of the state (the evolved jets keep length L for R, Rv, s, q, y?)
        return series, stn


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--seed', type=int, default=1)
    ap.add_argument('--x', default='0.3')
    ap.add_argument('--N', type=int, default=40)
    ap.add_argument('--h', default='0.05')
    ap.add_argument('--K', type=int, default=4)
    ap.add_argument('--nout', type=int, default=10)
    ap.add_argument('--amp', default='1')
    ap.add_argument('--vend', default='3.5')
    ap.add_argument('--prec', type=int, default=256)
    ap.add_argument('--out', default=None)
    a = ap.parse_args()
    E = load_eqs()
    funcs = build(E)
    run = Run(a.seed, a.x, a.N, a.h, a.K, a.nout, a.amp, a.prec)
    t = time.time()
    out = run.run(funcs, a.vend)
    meta = dict(vars(a))
    meta['cpu_steps'] = run.cpu
    meta['rs'] = run.rs.str(60)
    ser = []
    for rec in out:
        ser.append({k: (v.str(70) if not isinstance(v, list) else [c.str(70) for c in v]) for k, v in rec.items()})
    if a.out:
        with open(a.out, 'wb') as fh:
            pickle.dump({'meta': meta, 'rows': ser}, fh)
    last = out[-1]
    print('seed', a.seed, 'x', a.x, 'steps cpu %.1f s' % run.cpu, 'rows', len(out))
    for k in ['R', 'Ru', 'rho', 'Wu', 'bu', 'E3', 'E1', 'rform']:
        print(k, [c.str(12, radius=False) for c in last[k]])
    # [R-WP-DN1] max over all rows of each x-jet coefficient of E4 (upper ends) and, for scale, of zeta-type terms
    for k in ['E4', 'E3', 'E1', 'Wu', 'Z', 'bu']:
        L = max(len(r[k]) for r in out)
        mx = []
        for j in range(L):
            m = arb(0)
            for r in out:
                if j < len(r[k]):
                    a = abs(r[k][j]); u = a.mid() + a.rad()
                    if u > m: m = u
            mx.append(m.str(3, radius=False))
        print('max over rows', k, mx)


if __name__ == '__main__':
    main()
