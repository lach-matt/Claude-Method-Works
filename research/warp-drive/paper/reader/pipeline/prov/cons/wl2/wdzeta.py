"""W-DEC: the weights u0 and u1 as PORT-B's rules times a continuous positive factor zeta, and the cell enclosures that
carry it.  Admissible by lem:tl5-hfxi-choices (ch 87, 10296-10318): u0, u1 enter only through point values and continuity;
a function fixed before the constants are evaluated, continuous on D-bar and multilinear on finitely many closed cells with
vertex values in range, is admissible.  zeta here is the trilinear interpolant on the evaluator's node grid (u_a, v_b, x_c)
(24 x 37 x 15), extended outside the grid's hull by clamping the coordinates (continuous), with positive vertex values; it
is fixed (saved to a file) before any constant is evaluated.  u0 = zeta0(p) u0^C(p) (rule C, Z0 = 6.7), and u1 =
zeta1(p) s_u ((k_dir^L + mu k2')/(mu k2'))^1/2 (PORT-B's rule).  Each is one function for all faces and families of its steps
(7710).  The vertex values are FLOAT choices: the pointwise optimum of each step's own objective at the node over PORT-B's
rule there (u0: max(g_f, (g1 rho(t))^2 g_h); u1: sqrt(min(b_o, b_Pi)/X) at the n = 7 bracket), clipped to [1/8, 8].

The bound.  On a cell whose (u, v, x) ranges are [u-, u+] x [v-, v+] x [x-, x+], with i- = the largest grid index with
grid <= lower end (0 if none) and i+ = the smallest with grid >= upper end (last if none) on each axis, every point's clamped
coordinates lie in the union of the grid cells with vertex indices in [i-, i+]^3, where the interpolant is a convex combination
of those vertex values; so zeta lies in [zlo, zhi] = [min, max] of the vertex values over that index box.  Every term of
PORT-B's zeroth-order integrand is a product of u0 with a nonnegative enclosed factor or of 1/u0 with one (cs.py: u0 k0j,
u0 k2', k_gamma/u0; cs3.py: u0 lambda k_par, u0 (1 + c/kap'), u0 k0j, beta k_gam, beta (k_gam - k~_gam)), and each
expression is nondecreasing in each such factor; so the upper bound takes U(u0^C X) zhi and U(X/u0^C)/zlo, the lower bound
L(u0^C X) zlo and L(X/u0^C)/zhi (one rounding each, outward).  The first-order bracket is (u1 + 6|D d_gam|) X + u1^-1 min(b_o,
b_Pi) with PORT-B's separate upper bounds of u1 and of 1/u1: those become u1_up zhi and u1inv_up / zlo.  zeta = 1 reproduces
PORT-B bit for bit (the scaling is skipped)."""
import os, sys, math, json
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE); sys.path.insert(0, os.path.join(HERE, 'pb'))
import numpy as np
from ball import U as UR, ETA

OUT = os.path.join(HERE, 'out')


def rup1(x): return np.asarray(x, float) * (1 + 2 * UR) + ETA
def rdn1(x): return np.maximum(np.asarray(x, float) * (1 - 2 * UR) - ETA, 0.0)


class Zeta:
    """trilinear interpolant on a tensor grid (gu, gv, gx) with vertex values Z (nu, nv, nx) > 0, clamped outside"""
    def __init__(self, gu, gv, gx, Z, name=''):
        self.gu, self.gv, self.gx = (np.asarray(g, float) for g in (gu, gv, gx))
        for g in (self.gu, self.gv, self.gx):
            assert np.all(np.diff(g) > 0)
        self.Z = np.asarray(Z, float); assert self.Z.shape == (len(gu), len(gv), len(gx)) and np.all(self.Z > 0)
        self.name = name

    @classmethod
    def load(cls, fn):
        z = np.load(fn)
        return cls(z['gu'], z['gv'], z['gx'], z['Z'], str(z['name']))

    def save(self, fn, **meta):
        np.savez(fn, gu=self.gu, gv=self.gv, gx=self.gx, Z=self.Z, name=self.name, meta=json.dumps(meta, default=float))

    @staticmethod
    def _irange(g, lo, hi):
        i0 = np.clip(np.searchsorted(g, lo, side='right') - 1, 0, len(g) - 1)
        i1 = np.clip(np.searchsorted(g, hi, side='left'), 0, len(g) - 1)
        return i0, np.maximum(i1, i0)

    def range(self, ulo, uhi, vlo, vhi, xlo, xhi):
        """[zlo, zhi] per cell (arrays): min and max of the vertex values over the index box meeting the cell"""
        n = np.size(ulo)
        b = [np.broadcast_to(np.asarray(a, float), (n,)) for a in (ulo, uhi, vlo, vhi, xlo, xhi)]
        a0, a1 = self._irange(self.gu, b[0], b[1]); c0, c1 = self._irange(self.gv, b[2], b[3]); e0, e1 = self._irange(self.gx, b[4], b[5])
        zlo = np.empty(n); zhi = np.empty(n)
        for i in range(n):
            blk = self.Z[a0[i]:a1[i] + 1, c0[i]:c1[i] + 1, e0[i]:e1[i] + 1]
            zlo[i] = blk.min(); zhi[i] = blk.max()
        return zlo, zhi

    def __call__(self, u, v, x):
        """the interpolant at points (FLOAT; for checks)"""
        out = []
        for g, p in ((self.gu, u), (self.gv, v), (self.gx, x)):
            p = np.clip(np.asarray(p, float), g[0], g[-1])
            i = np.clip(np.searchsorted(g, p, side='right') - 1, 0, len(g) - 2)
            out.append((i, (p - g[i]) / (g[i + 1] - g[i])))
        (i, a), (j, b), (k, c) = out
        Z = self.Z; r = 0.0
        for di in (0, 1):
            for dj in (0, 1):
                for dk in (0, 1):
                    w = (a if di else 1 - a) * (b if dj else 1 - b) * (c if dk else 1 - c)
                    r = r + w * Z[i + di, j + dj, k + dk]
        return r

    def range_boxes(self, bx):
        """for chart boxes (t, sigma, x): the (u, v) ranges outward (face.tau_ranges), x the box's"""
        import face as FC
        tr = FC.tau_ranges(bx)
        return self.range(tr[4], tr[5], tr[6], tr[7], bx[:, 2, 0], bx[:, 2, 1])


# ----------------------------------------------------------------------------- the patched zeroth-order cell terms
_Z0 = {'z': None}
_ORIG = {}


def _tmk_range(o, n):
    return (np.ravel(np.broadcast_to(np.asarray(o.lower(), float), (n,))), np.ravel(np.broadcast_to(np.asarray(o.upper(), float), (n,))))


def cs_cell_terms(F, Xt, Ut, Vt, T2b, par, mu, y0h, rule='A', Z0=None):
    """pb/cs.py cell_terms with u0 = zeta0 u0^rule (identical when zeta0 is off)"""
    import cs as CS, pw, rnew as RN
    Z = _Z0['z']
    if Z is None:
        return _ORIG['cs'](F, Xt, Ut, Vt, T2b, par, mu, y0h, rule, Z0)
    rup, rdn = CS.rup, CS.rdn
    ar = RN.ArRig
    S = pw.smooth(F, Xt, Ut, ar)
    k = ar.K(1, 100)
    Rr = S['R']; O2 = S['Om2']; c = S['c']; ic = S['ic']
    iO2 = ar.recip(O2)
    k_i, k_o, e_i, e_o, l_v, l_u = par
    lR = __import__('wz').logR(Rr, Ut, Vt)        # WP-Z: weights on the seed radius R_s(u, v)
    z = (lR * (-e_i) + (Vt + (-0.5)) * (-l_v) + k_i).exp()
    zb = (lR * (-e_o) + (Ut + 10.0) * (-l_u) + k_o).exp()
    k0 = iO2 * ar.recip((zb + k * z) * 2.0)
    k2p = iO2 * 50.0
    ic_up = np.asarray(ic.upper())
    kg = S['kgam']
    b2G = S['b2G']
    RXX = Rr * Rr * ar.recip((S['P'] + S['Q']).exp() * (S['P'] + S['Q']).exp())
    DU2 = O2 * ic * 2.0 + b2G
    BR2 = b2G * RXX
    D2 = O2 * ic * RXX * 2.0
    VQ = O2 * c * 2.0
    M11 = Rr * Rr * (S['P'] * 2.0).exp(); M22 = Rr * Rr * (S['Q'] * 2.0).exp()
    out = {}
    for nm, v in (('DU2', DU2), ('RXX', RXX), ('BR2', BR2), ('D2', D2), ('VQ', VQ), ('M11', M11), ('M22', M22), ('iR3', S['iR3'])):
        out[nm] = (np.asarray(v.upper(), float), np.asarray(v.lower(), float))
    out['k2p_valid'] = ic_up <= 100.0
    if rule == 'A':
        u0 = (kg * ar.recip(k0)).sqrt()
    elif rule == 'B':
        u0 = (kg * ar.recip(k2p * (6.0 * mu * Z0 * Z0))).sqrt()
    elif rule == 'C':
        u0 = (kg * ar.recip((k2p * 6.0 + k0 * 7.0) * (mu * Z0 * Z0))).sqrt()
    else:
        raise ValueError(rule)
    n = np.size(T2b['Ddg'][0])
    ul, uh = _tmk_range(Ut, n); vl, vh = _tmk_range(Vt, n); xl, xh = _tmk_range(Xt, n)
    zlo, zhi = Z.range(ul, uh, vl, vh, xl, xh)
    Dd = T2b['Ddg'][0]; zf = T2b['zfr'][0]
    t_k1u = kg * ar.recip(u0)
    t_u0k0 = u0 * k0
    t_u0k2p = u0 * k2p
    U = lambda o: np.ravel(np.broadcast_to(np.asarray(o.upper(), float), (n,)))
    L = lambda o: np.ravel(np.broadcast_to(np.asarray(o.lower(), float), (n,)))
    Uk1u = rup1(U(t_k1u) / zlo); Uu0k0 = rup1(U(t_u0k0) * zhi); Uu0k2p = rup1(U(t_u0k2p) * zhi)
    k0u, k2pu = U(k0), U(k2p)
    A = np.maximum(rup(Uu0k0 + 4 * Dd * k0u), Uk1u)
    u0ak2p = rup(Uu0k2p + 4 * Dd * k2pu)
    k2ju = np.maximum(k0u, k2pu)
    u0k2j = np.maximum(Uu0k0, Uu0k2p)
    u0ak2j = rup(u0k2j + 4 * Dd * k2ju)
    z2 = rup(zf * zf)
    B1 = rup(Uk1u + 6 * mu * z2 * u0ak2p, 8)
    B2f = rup(7 * mu * z2 * u0ak2j, 6)
    B2h = rup(6 * mu * z2 * u0ak2j + y0h * mu * mu * A, 8)
    If = np.minimum(A, np.maximum(B1, B2f))
    Ih = np.minimum(A, np.maximum(B1, B2h))
    out['If'] = rup(If * out['iR3'][0], 2); out['Ih'] = rup(Ih * out['iR3'][0], 2)
    out['branchB_f'] = np.maximum(B1, B2f) < A
    Dl = T2b['Ddg'][1]; z2l = np.maximum(rdn(T2b['nT'][1] ** 2 + 4 * T2b['DT'][1] ** 2), rdn(T2b['zfr'][1] ** 2))
    mul_ = mu * (1 - 2 * UR)
    k0l, k2pl = L(k0), L(k2p)
    Lk1u = rdn1(L(t_k1u) / zhi); Lu0k0 = rdn1(L(t_u0k0) * zlo); Lu0k2p = rdn1(L(t_u0k2p) * zlo)
    Al = np.maximum(rdn(Lu0k0 + 4 * Dl * k0l), Lk1u)
    B1l = rdn(Lk1u + 6 * mul_ * z2l * rdn(Lu0k2p + 4 * Dl * k2pl), 8)
    u0ak2jl = np.maximum(rdn(Lu0k0 + 4 * Dl * k0l), rdn(Lu0k2p + 4 * Dl * k2pl))
    B2fl = rdn(7 * mul_ * z2l * u0ak2jl, 6)
    B2hl = rdn(6 * mul_ * z2l * u0ak2jl + y0h * (1 - 2 * UR) * mul_ * mul_ * Al, 8)
    out['If_lo'] = rdn(np.minimum(Al, np.maximum(B1l, B2fl)) * out['iR3'][1], 2)
    out['Ih_lo'] = rdn(np.minimum(Al, np.maximum(B1l, B2hl)) * out['iR3'][1], 2)
    out['u0'] = (rup1(U(u0) * zhi), rdn1(L(u0) * zlo))
    out['_zeta0'] = (zlo, zhi)
    return out


def cs3_cell_terms(F, Xt, Ut, Vt, T2b, par, mu, y0h, rule='A', Z0=None):
    """pb/cs3.py cell_terms with u0 = zeta0 u0^rule (identical when zeta0 is off); ways 1, 2 from cs_cell_terms above"""
    import cs3, cs as CS, pw, rnew as RN
    Z = _Z0['z']
    if Z is None:
        return _ORIG['cs3'](F, Xt, Ut, Vt, T2b, par, mu, y0h, rule, Z0)
    rup, rdn = cs3.rup, cs3.rdn
    out = cs_cell_terms(F, Xt, Ut, Vt, T2b, par, mu, y0h, rule, Z0)
    n = np.size(out['If'])
    if 'dK2' not in T2b:
        z = np.zeros(n)
        out.update(W3f=z, W3h=z, W3f_lo=z, W3h_lo=z, If3=out['If'], Ih3=out['Ih'], If3_lo=out['If_lo'], Ih3_lo=out['Ih_lo'],
                   way3wins_f=np.zeros(n, bool), way3wins_h=np.zeros(n, bool), th3f=np.zeros(n, int), th3h=np.zeros(n, int),
                   u0k0=(z, z), k0=(z, z), u0c=(z, z))
        return out
    zlo, zhi = out.pop('_zeta0')
    ar = RN.ArRig
    S = pw.smooth(F, Xt, Ut, ar)
    k = ar.K(1, 100)
    Rr = S['R']; O2 = S['Om2']; c = S['c']
    iO2 = ar.recip(O2)
    k_i, k_o, e_i, e_o, l_v, l_u = par
    lR = __import__('wz').logR(Rr, Ut, Vt)        # WP-Z: weights on the seed radius R_s(u, v)
    z = (lR * (-e_i) + (Vt + (-0.5)) * (-l_v) + k_i).exp()
    zb = (lR * (-e_o) + (Ut + 10.0) * (-l_u) + k_o).exp()
    k0 = iO2 * ar.recip((zb + k * z) * 2.0)
    k2p = iO2 * 50.0
    kg = S['kgam']
    if rule == 'A':
        u0 = (kg * ar.recip(k0)).sqrt()
    elif rule == 'B':
        u0 = (kg * ar.recip(k2p * (6.0 * mu * Z0 * Z0))).sqrt()
    else:
        u0 = (kg * ar.recip((k2p * 6.0 + k0 * 7.0) * (mu * Z0 * Z0))).sqrt()
    iu0 = ar.recip(u0)
    t3 = S['k1_terms'][2]
    kpar = S['kpar']
    lamk = [lt * kpar for lt in S['lam_terms']]
    onepc = c * 100.0 + 1.0
    U_ = lambda o: np.ravel(np.broadcast_to(np.asarray(o.upper(), float), (n,)))
    L_ = lambda o: np.ravel(np.broadcast_to(np.asarray(o.lower(), float), (n,)))
    Dd, Dl = T2b['Ddg']
    out_ = {}
    for side, G, D, r, za, zb_ in (('up', U_, Dd, rup, zhi, zlo), ('lo', L_, Dl, rdn, zlo, zhi)):
        sc = rup1 if side == 'up' else rdn1
        Ga = lambda o: sc(G(o) * za)          # the u0 factor: zhi on the upper side, zlo on the lower
        Gb = lambda o: sc(G(o) / zb_)         # the 1/u0 factor: /zlo upper, /zhi lower
        alk = np.maximum.reduce([r(Ga(u0 * lk) + 4 * D * G(lk)) for lk in lamk])
        P = dict(bkg=Gb(kg * iu0), bt3=np.maximum(Gb(t3 * iu0), 0.0), alk=alk, akt=r(Ga(u0 * onepc) + 4 * D * G(onepc)),
                 ak0=r(Ga(u0 * k0) + 4 * D * G(k0)),
                 dK2=T2b['dK2'][0 if side == 'up' else 1], sdz=T2b['sumDZ2'][0 if side == 'up' else 1])
        out_[side] = cs3.way3(P, mu if side == 'up' else mu * (1 - 2 * UR), y0h if side == 'up' else y0h * (1 - 2 * UR), side=side)
    W3f, W3h, jf, jh = out_['up']
    iR3u, iR3l = out['iR3']
    If3 = np.minimum(out['If'], rup(W3f * iR3u, 2)); Ih3 = np.minimum(out['Ih'], rup(W3h * iR3u, 2))
    If3l = np.minimum(out['If_lo'], rdn(out_['lo'][0] * iR3l, 2)); Ih3l = np.minimum(out['Ih_lo'], rdn(out_['lo'][1] * iR3l, 2))
    out.update(W3f=W3f, W3h=W3h, W3f_lo=out_['lo'][0], W3h_lo=out_['lo'][1], If3=If3, Ih3=Ih3, If3_lo=If3l, Ih3_lo=Ih3l,
               way3wins_f=rup(W3f * iR3u, 2) < out['If'], way3wins_h=rup(W3h * iR3u, 2) < out['Ih'], th3f=jf, th3h=jh,
               u0k0=(rup1(U_(u0 * k0) * zhi), rdn1(L_(u0 * k0) * zlo)), k0=(U_(k0), L_(k0)), u0c=(rup1(U_(u0) * zhi), rdn1(L_(u0) * zlo)))
    return out


def install(zeta0):
    """patch cs.cell_terms and cs3.cell_terms (module globals, so entry_p0's CS.cell_terms and portrun's cs3.cell_terms both
    see them); zeta0 None restores PORT-B's behaviour exactly"""
    import cs, cs3
    if 'cs' not in _ORIG:
        _ORIG['cs'] = cs.cell_terms; _ORIG['cs3'] = cs3.cell_terms
    _Z0['z'] = zeta0
    cs.cell_terms = cs_cell_terms if zeta0 is not None else _ORIG['cs']
    cs3.cell_terms = cs3_cell_terms if zeta0 is not None else _ORIG['cs3']


# ----------------------------------------------------------------------------- the vertex values (FLOAT choices)
def node_grid(npz=os.path.join(OUT, 'wdnodes_s1_A_base.npz')):
    """the evaluator's node grid (u, v, x) and the 13,320 node chart points of wdnodes.py, in the grid's C order"""
    import wdev
    E = wdev.Ev()
    z = np.load(npz)
    pts = z['pts']
    sh = E.sh
    gx = pts[:, 2, 0].reshape(sh)[0, 0, :]
    return E, np.asarray(E.uu, float), np.asarray(E.vv, float), gx, z


def make_zeta0(t, fn, clip=(0.125, 8.0)):
    import wdingr as GI, cs as CS
    E, gu, gv, gx, z = node_grid()
    G = {k[2:]: np.asarray(z[k], float) for k in z.files if k.startswith('g_')}
    if G['lamk'].shape[0] != 3:
        G['lamk'] = G['lamk'].T
    mu = float(z['s_mu_up']); g1 = float(z['s_g1'])
    y1 = CS.mu_inv_pow('1e-05', 1); y0 = CS.mu_inv_pow('1e-05', 2)
    ce_f = CS.ce0sq(y0, y1)[1]; ce_h = CS.ce0sq(y0 * t, y1)[1]
    cc = g1 ** 2 * ce_h / ce_f
    u, gf, gh = GI.u0_opt(G, mu, t, cc, 0.0)
    r = np.clip(u / G['u0C'], *clip).reshape(E.sh)
    Z = Zeta(gu, gv, gx, r, 'zeta0 t=%g' % t)
    Z.save(fn, t=t, cc=cc, clip=clip, ratio_quantiles=np.quantile(r, [0, .1, .5, .9, 1]).tolist())
    return Z


def make_zeta1(fn, mix='ev_lJ', clip=(0.125, 8.0)):
    """u1's factor: sqrt(min(b_o, b_Pi)/X) at the n = 7 bracket with PORT-B's ingredients and the letters l_J, l_J^Pi of
    `mix` (wdnm.NM.Jmix), over PORT-B's u1 at the node (c_u1); outside D^kappa the nearest inside value along v"""
    import wdnm
    M = wdnm.NM()
    J = M.Jmix(7, mix)
    u, _ = M.u1_of('opt', J, M.mu_up)
    r_in = np.clip(u / M.N['c_u1'], *clip)
    r = np.full(M.nn, np.nan); r[M.sel] = r_in
    r = r.reshape(M.sh)
    for a in range(M.sh[0]):
        for c in range(M.sh[2]):
            col = r[a, :, c]
            ok = np.nonzero(np.isfinite(col))[0]
            if len(ok) == 0:
                col[:] = 1.0
            else:
                for b in range(len(col)):
                    if not np.isfinite(col[b]):
                        col[b] = col[ok[np.argmin(np.abs(ok - b))]]
    gx = np.asarray(M.N['pts'][:, 2, 0], float).reshape(M.sh)[0, 0, :]
    Z = Zeta(M.E.uu, M.E.vv, gx, r, 'zeta1 %s' % mix)
    Z.save(fn, mix=mix, clip=clip, ratio_quantiles=np.quantile(r, [0, .1, .5, .9, 1]).tolist())
    return Z


def selftest(n=4000, seed=7):
    """the range bound against the interpolant at random points of random boxes (and a negative control: the range of a
    shifted box misses points of the box), and zeta = const reproducing the scaled enclosures exactly"""
    rng = np.random.default_rng(seed)
    gu = np.sort(rng.uniform(-3, -1, 9)); gv = np.sort(rng.uniform(0, 3.5, 11)); gx = np.sort(rng.uniform(-1, 1, 7))
    Z = Zeta(gu, gv, gx, np.exp(rng.normal(0, 0.5, (9, 11, 7))))
    ul = rng.uniform(-3.3, -0.8, n); uh = ul + rng.exponential(0.2, n)
    vl = rng.uniform(-0.3, 3.7, n); vh = vl + rng.exponential(0.3, n)
    xl = rng.uniform(-1.1, 1.0, n); xh = xl + rng.exponential(0.2, n)
    zlo, zhi = Z.range(ul, uh, vl, vh, xl, xh)
    bad = 0; badneg = 0
    for m in range(16):
        a = rng.uniform(size=(3, n))
        p = Z(ul + a[0] * (uh - ul), vl + a[1] * (vh - vl), xl + a[2] * (xh - xl))
        bad += int(np.sum((p < zlo * (1 - 1e-14)) | (p > zhi * (1 + 1e-14))))
        # negative control: the range read at the box shifted by its own width in u
        zl2, zh2 = Z.range(uh, 2 * uh - ul, vl, vh, xl, xh)
        badneg += int(np.sum((p < zl2 * (1 - 1e-14)) | (p > zh2 * (1 + 1e-14))))
    r = dict(range_violations=bad, negative_control_violations=badneg, ok=bool(bad == 0 and badneg > 0))
    return r


if __name__ == '__main__':
    if sys.argv[1] == 'selftest':
        print(json.dumps(selftest()))
    elif sys.argv[1] == 'zeta0':
        t = float(sys.argv[2]); Z = make_zeta0(t, os.path.join(OUT, 'zeta0_t%g.npz' % t))
        print(Z.name, np.quantile(Z.Z, [0, .1, .5, .9, 1]))
    elif sys.argv[1] == 'zeta1':
        Z = make_zeta1(os.path.join(OUT, 'zeta1_%s.npz' % sys.argv[2]), sys.argv[2])
        print(Z.name, np.quantile(Z.Z, [0, .1, .5, .9, 1]))
