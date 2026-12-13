"""W-DEC: the evaluator's node values rebuilt from its own dumped choices and integrands (FLOAT, a reconstruction):
  C_S^f, C_S^h (G0r/G0v/G0w at the record's mu): per face (a, b) the chosen candidate ks (form TS, L0) at the chosen t,
     value sqrt(CSH2 exp(lW(p) + max_{q <= b, x'} [2 log lmax(form; a, q, x') + log R^-3 g(t, L0)(a, q, x') - L0 (v_b - v_q)])),
     h times rho(t);
  C_1 (n = 1) and C_1^Gamma (n = 7): the one family (TSL forms, L per face): sqrt(CSH3 exp(LWsel(p) + max_{q <= b, x'}
     [LMsel(a, b, q, x') + log(g0 + L gX)(a, q, x') - L (v_b - v_q)])), g0 = gNEW (dumped per node), gX the L cost.
mvals is levelM_dz's (P21S, P21X off at the record).  Selftest: every rebuilt array against the evaluator's own."""
import os, sys, math, glob
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__))
EV = os.path.join(HERE, 'ev')
TAGS = {1: 's1_-2.0_mu1e-05_t0.00561258_0.03_sb0.0003_th0.6875_x0.2_s1',
        2: 's2_-2.0_mu3e-05_t0.00187086_0.01_sb0.0001_th0.75_x0.25_s1'}
SEEDA = int(os.environ.get('WD_SEED', '1'))            # the D_A case: 1 = (1, D_A) (default), 2 = (2, D_A)
TAGF = TAGS[SEEDA]


class Ev:
    def __init__(self, tag=TAGF):
        self.d = np.load(os.path.join(EV, 'wdecdump_%s.npz' % tag))
        self.w = np.load(os.path.join(EV, 'wpfdump_%s.npz' % tag))
        d = self.d
        self.sh = tuple(int(v) for v in d['n|sh'])
        self.uu, self.vv = d['n|uu'], d['n|vv']
        for k in ('DU2', 'RXX', 'BR2', 'DV2', 'M11', 'M22', 'SEED1', 'SEED2'):
            setattr(self, k, d['n|' + k].reshape(self.sh))
        self.mu = float(self.w['k_mu']); self.qm = float(d['n|qm_'])
        self.CSH2 = float(d['n|CSH2']); self.CSH3 = float(d['n|CSH3'])
        nv = self.sh[1]
        self.DV = self.vv[:, None] - self.vv[None, :]          # DV[b, q] = v_b - v_q
        self.QM = np.arange(nv)[None, :] <= np.arange(nv)[:, None]   # q <= b

    def mvals(self, t1, t2, a):
        """t1, t2 arrays (m,); returns log lmax, log lmin (m, nv, nx) on row a"""
        A2 = np.exp(t1)[:, None, None]; B2 = np.exp(t2)[:, None, None]
        aa = self.DU2[a][None] / A2; dd = self.RXX[a][None]; off2 = self.BR2[a][None] / A2
        vq = self.DV2[a][None] / B2; mm1 = self.M11[a][None]; mm2 = self.M22[a][None]
        hm = 0.5 * (aa + dd); disc = np.sqrt((0.5 * (aa - dd)) ** 2 + off2)
        lo = np.maximum(hm - disc, 1e-300)
        lmax = np.maximum(np.maximum(hm + disc, vq), np.maximum(mm1, mm2))
        lmin = np.minimum(np.minimum(lo, vq), np.minimum(mm1, mm2))
        return np.log(lmax), np.log(lmin)

    def famLM(self, TS, k):
        """per face (a, b) with form TS[a, b]: LM[a, b, q, x] = (k/2) log lmax at leaf q, LW[a, b, x] = -(k/2) log lmin at b"""
        nu, nv, nx = self.sh
        LM = np.empty((nu, nv, nv, nx)); LW = np.empty((nu, nv, nx)); ib = np.arange(nv)
        for a in range(nu):
            lmx, lmn = self.mvals(TS[a, :, 0], TS[a, :, 1], a)
            LM[a] = (k / 2) * lmx; LW[a] = -(k / 2) * lmn[ib, ib, :]
        return LM, LW

    def face_sup(self, LM, lg, L=None):
        """lF[a, b] = max_{q <= b, x} LM[a, b, q, x] + lg[a, q, x] - L[a, b] (v_b - v_q)"""
        T = LM + lg[:, None, :, :]
        if L is not None:
            T = T - L[:, :, None, None] * self.DV[None, :, :, None]
        T = np.where(self.QM[None, :, :, None], T, -np.inf)
        return T.max(axis=(2, 3))

    def val(self, C, LW, lF):
        return np.sqrt(C * np.exp(LW + lF[:, :, None]))

    # ---------------------------------------------------------------- zeroth order
    def zeroth(self, t=None, ks=None, forms=None, L0=None, gfh=None, rho=None):
        """(C_S^f, C_S^h) at choice t (default the record's), per-face candidate ks (default the record's at t); any of the
        pieces can be overridden: forms (nu, nv, 2) with L0 (nu, nv) replaces the candidate; gfh = {'f': lg, 'h': lg}
        replaces the integrands (log R^-3 g at nodes, sh)"""
        d = self.d
        t = float(d['z|tbest']) if t is None else t
        ks = d['z|ks|%r' % t].astype(int) if ks is None else ks
        L0ORD = [float(d['z|L0ORD|%d' % i]) for i in range(4)]
        if forms is None:
            TS = np.stack([d['z|TS|%d' % c] for c in range(12)])          # (12, nu, nv, 2)
            forms = np.take_along_axis(TS, ks[None, :, :, None], axis=0)[0]
            L0 = np.array(L0ORD)[ks // 3]
        LM, LW = self.famLM(forms, 4)
        out = {}
        for k in 'fh':
            if gfh is not None and k in gfh:
                lg = gfh[k]
            else:
                lg = np.empty(self.sh)
                for i, L in enumerate(L0ORD):
                    m = (L0 == L) if np.ndim(L0) else np.full(self.sh[:2], L == L0)
                    if not m.any(): continue
                    g = d['z|gfh|%r|%s|%r' % (t, k, L)].reshape(self.sh)
                    lg[m] = g[m]
                lg = None if False else lg
            if gfh is None or k not in gfh:
                # the integrand at each face's own L0 differs per face: rebuild the face sup per L0 block
                lF = np.full(self.sh[:2], -np.inf)
                for L in L0ORD:
                    m = (L0 == L)
                    if not np.any(m): continue
                    g = d['z|gfh|%r|%s|%r' % (t, k, L)].reshape(self.sh)
                    lFL = self.face_sup(LM, g, np.full(self.sh[:2], L))
                    lF = np.where(m, lFL, lF)
            else:
                lF = self.face_sup(LM, lg, L0 if np.ndim(L0) else np.full(self.sh[:2], float(L0)))
            out[k] = self.val(self.CSH2, LW, lF)
        r = float(d['z|rho|%r' % t]) if rho is None else rho
        return out['f'].ravel(), (r * out['h']).ravel()

    # ---------------------------------------------------------------- first order
    def gX(self):
        d, w = self.d, self.w
        R = d['n|R']; k2p = d['n|k2p_']; kmu = d['n|kmu_']; wp = w['w_wpr']
        return R ** -3 * (math.sqrt(self.mu) * np.sqrt(k2p) + np.sqrt(wp * kmu)) ** 2

    def first(self, g0, LM=None, LW=None, L=None, gX=None):
        d = self.d
        LM = d['o|LMsel'] if LM is None else LM
        LW = d['o|LWsel'] if LW is None else LW
        L = d['o|Lsel'] if L is None else L
        gX = self.gX() if gX is None else gX
        g0r = np.asarray(g0).reshape(self.sh); gXr = np.asarray(gX).reshape(self.sh)
        T = LM + np.log(g0r[:, None, :, :] + L[:, :, None, None] * gXr[:, None, :, :])
        T = np.where(self.QM[None, :, :, None], T - L[:, :, None, None] * self.DV[None, :, :, None], -np.inf)
        lF = T.max(axis=(2, 3))
        return (float(d['o|C1S']) * float(d['o|U_KAP1']) * self.val(self.CSH3, LW, lF)).ravel()


def selftest():
    E = Ev()
    w = E.w
    rel = lambda a, b: float(np.max(np.abs(np.log(np.asarray(a) / np.asarray(b)))))
    out = {}
    # the forms' w0 terms: LW of the chosen candidate equals -2 log lmin at the chosen form
    CSf, CSh = E.zeroth()
    out['CSf'] = rel(CSf, E.d['z|CSf']); out['CSh'] = rel(CSh, E.d['z|CSh'])
    out['CSfm'] = rel(CSf, w['x_CSfm']); out['CShm'] = rel(CSh, w['x_CShm'])
    for n in (1, 7):
        C = E.first(w['w_gNEW%d' % n])
        out['C1W%d' % n] = rel(C, w['w_C1W%d' % n])
    # negative controls: a wrong rho, a shifted L, the forms of another candidate must NOT reproduce
    _, CSh_bad = E.zeroth(rho=1.2574617741780851)
    out['ctl_rho'] = rel(CSh_bad, E.d['z|CSh'])
    C_bad = E.first(w['w_gNEW7'], L=E.d['o|Lsel'] * 0.0)
    out['ctl_L0'] = rel(C_bad, w['w_C1W7'])
    return out


if __name__ == '__main__':
    import json
    print(json.dumps(selftest(), indent=1))
