"""W-DEC: the node part of the proved W at (1, D_A), decomposed.  Every number here is FLOAT (point models at the
evaluator's 12,150 nodes inside D^kappa); the anchors are exact: the proved end is PORT-B's terms2 at each node as a
degenerate chart box (wdnodes.py), the evaluator end is its own node arrays (and wdev.py rebuilds them to 2e-16).

Model.  A face is the evaluator's u-row face {u = u_a, v_q <= v_b} read at its nodes (q <= b, every x); the zeroth-order
constant at node (a, b, x) is (C_E0^2 w0(form; a,b,x)^4 sup_{q<=b,x'} [v0(form; a,q,x')^4 g(a,q,x') e^{-L0 (v_b - v_q)}])^1/2,
the first-order one the same with exponent 6 and the bracket in place of g; this is the evaluator's G0r/G0v/G0w and its
first-order family (wdev.py) and the text's per-face constants read at nodes.  The choices switched (PORT-B -> evaluator):
  face     PORT-B's face tables over its cover cells (terms2) -> nodal u-row faces
  u0       rule C at the node (PORT-B) -> the pointwise optimum of max(g_f, (g1 rho)^2 g_h) under the current integrand
           (at L0 = 0.3, the evaluator's G0V_L0) -> 'un' = the evaluator's own per-node u_0
  t        y0^h = 0.01 mu^-2 (PORT-B) -> 1e-6 mu^-2 (the record's t), integrand and rho(t) together
  forms    PORT-B's SEL form of the node's piece, L0 = 0 -> the evaluator's candidate (form, L0) per face
  ingr     PORT-B's letter-free ingredients at the node (wdingr.ingredients on a degenerate box) -> the evaluator's arrays
           (kk1 = SD_KG, XS_, k2p_, kmu_, zfr, Ddg, 6 DZ1^2, DT, Kmax^2 SD_KPAR, 1 + c/KAP, and its form fields)
  u1       PORT-B's s_u ((k_dir^L + mu k2')/(mu k2'))^1/2 -> sqrt(Y/X) at the node (the bracket's own minimiser) -> u1n
  ells     PORT-B's letters/couplings at the leaf's s1, k_dir^Lambda -> the evaluator's (HMAX, SD_KDIR, its b_Pi)
  fam      PORT-B's first-order forms = SEL, l_gam = 0 -> the evaluator's first-order family (TSL forms, L per face)
  K        Kr C_1^Pi[7] (PORT-B, K_rec^r closed form at h 2e-4) -> K(upsilon_grid) C1W2(omega) (r18_K, r18_G)
  g1       1.0006 -> G1X = 1.02 (on g1 C_S^h only)
W := max over the inside nodes of mu^-2 e^{phi/2} E, phi the text's weight at the node; E = (1 - x_q)^-1 max(g1 CSh, CSf,
C1, krec).  The chain then goes to the evaluator's phi(u, v) and to all its nodes, which is the record's lsupW."""
import os, sys, json, math
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE); sys.path.insert(0, os.path.join(HERE, 'pb'))
import numpy as np
import wdev
import wdingr as GI
from entry_pi import integrand_C1

L10 = math.log(10.0)
TAG = os.environ.get('WD_TAG', 'base')
TPB = {1: 0.01, 2: 0.03}[wdev.SEEDA]                  # PORT-B's y0^h fraction (wpfrun.YF) for (SEED, D_A)


def _t_record():
    """the evaluator's t for y0^h at this case: the key of rho_all whose value is the chosen rho (levelV record)"""
    import glob
    fs = sorted(glob.glob(os.path.join(HERE, 'ev', 'levelV_s%d_4_-2.0_vq_dDK_WDEC*.json' % wdev.SEEDA)))
    r = json.load(open(fs[0]))['-2.00']['rf']['4']
    rr = list(r.values())[0]
    return float(min(rr['rho_all'], key=lambda k: abs(rr['rho_all'][k] - rr['rho'])))


TEV = float(os.environ['WD_TEV']) if 'WD_TEV' in os.environ else _t_record()


def l10(a):
    return np.log10(np.asarray(a, float))


class NM:
    def __init__(self, tag=TAG):
        self.E = E = wdev.Ev()
        self.d, self.w = E.d, E.w
        self.nf = lambda k: np.ravel(self.d['n|' + k])
        self.N = N = np.load(os.path.join(HERE, 'out', 'wdnodes_s%d_A_%s.npz' % (wdev.SEEDA, tag)))
        self.sh = E.sh; self.nn = int(np.prod(self.sh))
        self.sel = N['sel']; self.ins = np.zeros(self.nn, bool); self.ins[self.sel] = True
        self.mu = E.mu; self.qm = E.qm; self.mu_up = float(N['s_mu_up'])
        self.CE = float(np.ravel(N['s_CE0f'])[-1]); self.CEh = float(np.ravel(N['s_CE0h'])[-1])
        self.g1 = float(N['s_g1']); self.xq = float(N['s_xpsiq']); self.i1q = 1.0 / (1.0 - self.xq)
        self.phi = np.full(self.nn, np.nan); self.phi[self.sel] = N['phi']
        self.phi_ev = np.repeat(self.w['w_phi'].ravel(), self.sh[2])
        G = {k[2:]: np.asarray(N[k], float) for k in N.files if k.startswith('g_')}
        if G['lamk'].shape[0] == self.nn:
            G['lamk'] = G['lamk'].T
        self.Gpb = G
        d = self.d
        nf = self.nf
        KAP = 0.01
        c = nf('c')
        self.Gev = dict(kg=nf('SD_KG'), t3=np.maximum(nf('SD_KG') - 1 - KAP / c, 0.0), lamk=(nf('Kmax') ** 2 * nf('SD_KPAR'))[None],
                        onepc=1 + c / KAP, k0=nf('XS_'), k2p=nf('k2p_'), k2j=nf('kmu_'), iR3=nf('R') ** -3.0, Dd=nf('Ddg'),
                        zf=nf('zfr'), dK2=6 * nf('DZ1') ** 2, sdz=6 * nf('DZ1') ** 2 + nf('ex_DT') ** 2, DT=nf('ex_DT'))
        self.rho = lambda t: float(d['z|rho|%r' % t])
        self.L0ORD = [float(d['z|L0ORD|%d' % i]) for i in range(4)]
        self.TS = np.stack([d['z|TS|%d' % i] for i in range(12)])
        # PORT-B's form per face: SEL at the piece of the face's nodes (first piece; the same for every x)
        nu, nv, nx = self.sh
        pk = N['pieces']                                                     # (n_ins, 2, 3): (k, j, c)
        cand = N['cands']
        a_, b_ = np.unravel_index(self.sel, self.sh)[:2]
        self.Fsel = self.TS[0].copy()                                        # outside faces: unused (no inside node reads them)
        self.csel = np.full((nu, nv), -1, int)
        for m in range(len(self.sel)):
            cc_ = int(pk[m, 0, 2]); self.csel[a_[m], b_[m]] = cc_; self.Fsel[a_[m], b_[m]] = cand[cc_]
        self.face_in = self.csel >= 0
        self.log = []; self._own = {}

    def famLM(self, F, k, ingr):
        """the forms' log v0, log w0 with PORT-B's form fields (ingr 'pb') or the evaluator's"""
        if ingr != 'pb':
            return self.E.famLM(F, k)
        names = (('DU2', 'DU2'), ('RXX', 'RXX'), ('BR2', 'BR2'), ('DV2', 'VQ'), ('M11', 'M11'), ('M22', 'M22'))
        save = {a: getattr(self.E, a) for a, _ in names}
        try:
            for a, g in names: setattr(self.E, a, self.Gpb[g].reshape(self.sh))
            return self.E.famLM(F, k)
        finally:
            for a, v in save.items(): setattr(self.E, a, v)

    # ------------------------------------------------------------------ zeroth order
    def ev_cand(self, t):
        ks = self.d['z|ks|%r' % t].astype(int)
        F = np.take_along_axis(self.TS, ks[None, :, :, None], axis=0)[0]
        return F, np.array(self.L0ORD)[ks // 3]

    def lg_model(self, ingr, u0, t, L0):
        """log R^-3 g_f, g_h at the nodes (flat) with L0 a per-face array or scalar"""
        G = self.Gpb if ingr == 'pb' else self.Gev
        mu = self.mu_up if ingr == 'pb' else self.mu
        L0n = np.repeat(np.broadcast_to(np.asarray(L0, float), self.sh[:2]).ravel(), self.sh[2])
        gf, gh = GI.integrand(G, u0, mu, t, L0n)
        return np.log(gf), np.log(gh)

    def u0_of(self, spec, ingr, t, L0=0.3):
        if spec == 'C':
            return self.Gpb['u0C']
        if spec == 'un':
            return self.d['z|un|%r' % t]
        if spec == 'opt':                                                     # the pointwise optimum (G0V's objective)
            G = self.Gpb if ingr == 'pb' else self.Gev
            mu = self.mu_up if ingr == 'pb' else self.mu
            g1 = self.g1 if ingr == 'pb' else float(self.d['z|G1X'])
            u, _, _ = GI.u0_opt(G, mu, t, (g1 * self.rho(t)) ** 2, L0)
            return u
        raise ValueError(spec)

    def zeroth(self, u0='C', t=TPB, forms='sel', ingr='pb', alg='model'):
        """nodal-face C_S^f, C_S^h (flat arrays, PORT-B's scale). forms: 'sel' (PORT-B, L0 0), 'ev' (evaluator candidate at t),
        'evform' (its form, L0 0), 'evL0' (SEL form, its L0). alg 'dump' takes the evaluator's own integrand (its un, t, L0)."""
        if forms == 'sel':
            F, L0 = self.Fsel, np.zeros(self.sh[:2])
        else:
            Fe, Le = self.ev_cand(t)
            F, L0 = {'ev': (Fe, Le), 'evform': (Fe, np.zeros(self.sh[:2])), 'evL0': (self.Fsel, Le)}[forms]
        LM, LW = self.famLM(F, 4, ingr)
        out = []
        Ls = sorted(set(float(v) for v in np.unique(L0)))
        L0ref = 0.3 if forms in ('ev', 'evL0') else 0.0                      # u0 is one function for all faces (7710)
        u0c = None if alg == 'dump' else self.u0_of(u0, ingr, t, L0ref)
        lgs = {}
        for L in Ls:
            if alg == 'dump':
                lgs[L] = (np.ravel(self.d['z|gfh|%r|f|%r' % (t, L)]), np.ravel(self.d['z|gfh|%r|h|%r' % (t, L)]))
            else:
                lgs[L] = self.lg_model(ingr, u0c, t, L)
        for i, k in enumerate('fh'):
            lF = np.full(self.sh[:2], -np.inf)
            for L in Ls:                                                      # each face reads g at its own L0 along the whole face
                lFL = self.E.face_sup(LM, lgs[L][i].reshape(self.sh), np.full(self.sh[:2], L))
                lF = np.where(L0 == L, lFL, lF)
            out.append(np.sqrt(self.CE * np.exp(LW + lF[:, :, None])).ravel())
        return out[0], self.rho(t) * out[1]

    # ------------------------------------------------------------------ first order
    def J_pb(self, n):
        N = self.N; c = lambda k: np.full(self.nn, np.nan) if False else None
        J = {}
        e = 'e1' if n == 1 else 'e7'
        J = dict(iR3=N['c_iR3'], Ddg=N['c_Ddg'], dgam=N['c_dgam'], varpi=N['c_varpi'], kdir=N['c_kdirL'], k2p=N['c_k2p'],
                 k2j=N['c_k2j'], lD=N['c_%s_lD' % e], lJ=N['c_%s_lJ' % e], lDd=N['c_%s_lDP' % e], lJd=N['c_%s_lJP' % e])
        return J

    def J_ev(self, n):
        d, w = self.d, self.w
        nf = self.nf
        s = self.sel
        k2p = nf('k2p_')[s]; kmu = nf('kmu_')[s]; dg = w['w_dgam'].ravel()[s] if np.size(w['w_dgam']) == self.nn else nf('dgam')[s]
        wp = np.broadcast_to(np.asarray(w['w_wpr'], float), (self.nn,))[s] if np.size(w['w_wpr']) in (1, self.nn) else None
        a_ = w['w_sdYa%d' % n].ravel()[s] if np.size(w['w_sdYa%d' % n]) == self.nn else np.full(len(s), float(np.ravel(w['w_sdYa%d' % n])[0]))
        b_ = w['w_sdYb%d' % n].ravel()[s]; c_ = w['w_sdYc%d' % n].ravel()[s]
        lD = np.broadcast_to(np.asarray(w['w_lD%d' % n], float), (self.nn,))[s] if np.size(w['w_lD%d' % n]) in (1, self.nn) else None
        lJ = np.broadcast_to(np.asarray(w['w_lJ%d' % n], float), (self.nn,))[s] if np.size(w['w_lJ%d' % n]) in (1, self.nn) else None
        return dict(iR3=nf('R')[s] ** -3.0, Ddg=nf('Ddg')[s], dgam=dg, varpi=wp, kdir=a_ ** 2, k2p=k2p, k2j=kmu, lD=lD, lJ=lJ,
                    lDd=b_ / np.sqrt(k2p), lJd=c_ / np.sqrt(kmu) - dg * np.sqrt(2 * wp))

    def u1_of(self, spec, J, mu):
        N = self.N
        if spec == 'pb':
            return N['c_u1'], N['c_u1inv']
        if spec == 'u1n':
            u = self.w['w_u1n'].ravel()[self.sel]; return u, 1.0 / u
        if spec == 'opt':                                                     # minimiser of (u + 6 Ddg) X + Y / u
            X = (np.sqrt(mu * J['k2p']) + np.sqrt(J['varpi'] * J['k2j'])) ** 2
            lJp = J['lJ'] + np.sqrt(2 * J['varpi']); lJdp = J['lJd'] + J['dgam'] * np.sqrt(2 * J['varpi'])
            bo = J['dgam'] ** 2 * (J['lD'] * np.sqrt(J['k2p']) + lJp * np.sqrt(J['k2j'])) ** 2
            bP = (np.sqrt(J['kdir']) + J['lDd'] * np.sqrt(J['k2p']) + lJdp * np.sqrt(J['k2j'])) ** 2
            u = np.sqrt(np.minimum(bo, bP) / X); return u, 1.0 / u
        raise ValueError(spec)

    MIX = dict(pb=(), ev=('iR3', 'Ddg', 'dgam', 'varpi', 'kdir', 'k2p', 'k2j', 'lD', 'lJ', 'lDd', 'lJd'),
               ev_lJ=('lJ', 'lJd'), ev_lDd=('lDd',), ev_lD=('lD',), ev_geo=('Ddg', 'dgam', 'varpi', 'kdir', 'k2p', 'k2j', 'iR3'))

    def Jmix(self, n, ingr):
        """PORT-B's first-order ingredients with the keys of MIX[ingr] taken from the evaluator's"""
        J = dict(self.J_pb(n))
        if ingr != 'pb':
            Je = self.J_ev(n)
            for k in self.MIX[ingr]: J[k] = Je[k]
        return J

    def bracket(self, n, u1='pb', ingr='pb'):
        J = self.Jmix(n, ingr)
        mu = self.mu_up if ingr == 'pb' else self.mu
        u, ui = self.u1_of(u1, J, mu)
        J = dict(J); J.update(u1=u, u1inv=ui, v0=1.0, lgam=0.0)
        return integrand_C1(J, mu)

    def fam_sup(self, F, L, g, gX, fld):
        """the first-order family at nodal faces: sqrt(C_E0^2 exp(LW + max_{q<=b,x'} [LM + log(g + L gX) - L (v_b - v_q)]))"""
        LM, LW = self.famLM(F, 6, fld)
        gr = g.reshape(self.sh); gXr = gX.reshape(self.sh)
        T = LM + np.log(np.maximum(gr[:, None, :, :] + L[:, :, None, None] * gXr[:, None, :, :], 1e-300))
        T = np.where(self.E.QM[None, :, :, None], T - L[:, :, None, None] * self.E.DV[None, :, :, None], -np.inf)
        lF = T.max(axis=(2, 3))
        return np.sqrt(self.CE * np.exp(LW + lF[:, :, None])).ravel()

    def first(self, n, u1='pb', ingr='pb', fam='sel', alg='model'):
        """C_1 (n = 1) or C_1^Pi[n = 7] at every node (flat, PORT-B's scale; 0 brackets outside D^kappa, which no inside face
        reads). fam: 'sel' (PORT-B: the zeroth-order forms, constant), 'ev' (the evaluator's family: its forms and L),
        'evform' (its forms, L = 0), 'evL' (PORT-B's forms with its L), 'pbown' (per face the best of PORT-B's 169
        candidates for the n = 7 constant, L = 0: SEL1 'own' read at nodes)"""
        J = self.Jmix(n, ingr)
        mu = self.mu_up if ingr == 'pb' else self.mu
        fld = 'pb' if ingr == 'pb' else 'ev'
        if alg == 'dump':
            g = self.w['w_gNEW%d' % n].ravel(); gX = self.E.gX().ravel()
        else:
            g = np.zeros(self.nn); g[self.sel] = self.bracket(n, u1, ingr)
            gX = np.zeros(self.nn); gX[self.sel] = J['iR3'] * (np.sqrt(mu * J['k2p']) + np.sqrt(J['varpi'] * J['k2j'])) ** 2
        Z = np.zeros(self.sh[:2]); Lev = self.d['o|Lsel']
        if fam == 'sel':
            return self.fam_sup(self.Fsel, Z, g, gX, fld)
        if fam in ('ev', 'evform'):
            d = self.d
            cs = d['o|cs'].astype(int)
            TSL = np.stack([d['o|TSL|%d' % i] for i in range(4)])
            F = np.take_along_axis(TSL, cs[None, :, :, None], axis=0)[0]
            return self.fam_sup(F, Lev if fam == 'ev' else Z, g, gX, fld)
        if fam == 'evL':
            return self.fam_sup(self.Fsel, Lev, g, gX, fld)
        if fam == 'pbown':
            key = ('own', u1, ingr, alg)
            if key not in self._own:
                g7 = np.zeros(self.nn)
                if alg == 'dump':
                    g7 = self.w['w_gNEW7'].ravel()
                else:
                    g7[self.sel] = self.bracket(7, u1, ingr)
                best = np.full(self.sh[:2], np.inf); Fb = self.Fsel.copy()
                for c in self.N['cands']:
                    F = np.broadcast_to(np.asarray(c, float), self.sh[:2] + (2,)).copy()
                    C = self.fam_sup(F, Z, g7, gX * 0, fld).reshape(self.sh).max(axis=2)
                    b_ = C < best; best[b_] = C[b_]; Fb[b_] = c
                self._own[key] = Fb
            return self.fam_sup(self._own[key], Z, g, gX, fld)
        raise ValueError(fam)

    # ------------------------------------------------------------------ krec, entry, W
    def zcoef(self):
        """PORT-B's z1u, z2u, rsharp at the inside nodes (its lookup table, h 2e-4) and the evaluator's z1, z2, RS"""
        if not hasattr(self, '_zc'):
            import entry_pi2 as EP2
            T = EP2.Table(os.path.join(HERE, 'pb', 'sup_s%d_S_o2.npz' % wdev.SEEDA))
            P = T.upper(self.N['pts'][self.sel], ['z1u', 'z2u', 'rsharp'])
            s1 = float(self.N['s_s1']); i1s = 1.0 / (1.0 - s1)
            w = self.w
            bc = lambda a: np.broadcast_to(np.asarray(a, float).ravel(), (self.nn,)) if np.size(a) in (1, self.nn) else None
            self._zc = dict(pb=(P['z1u'], P['z2u'] + i1s * P['rsharp'], T.h),
                            ev=(bc(w['r18_z1'])[self.sel], bc(w['r18_z2'])[self.sel] + bc(w['w_RS'])[self.sel]))
        return self._zc

    def krec(self, C1, C1G7, CSh, K='pb', z='pb'):
        """at the inside nodes (arrays over sel): K 'pb' = PORT-B's K_rec^r times C1G7 (its C_1^Pi[n = 7]);
        K 'ev' = the evaluator's K(upsilon) times its G = C1W2(omega) (r18_K, r18_G, PORT-B scale)"""
        N = self.N
        if K == 'pb':
            KG = (N['n_C1G_Pi1L2'] / N['n_C1GL2']) * C1G7
        elif K == 'evK':
            KG = self.w['r18_K'].ravel()[self.sel] * C1G7
        else:
            KG = self.w['r18_K'].ravel()[self.sel] * self.w['r18_G'].ravel()[self.sel] * self.qm
        z1, z2 = self.zcoef()[z][:2]
        mu = self.mu_up if z == 'pb' else self.mu
        return KG + z1 * math.sqrt(mu) * C1 + z2 * mu * CSh

    def entry(self, CSf, CSh, C1, kr, g1=None):
        g1 = self.g1 if g1 is None else g1
        return self.i1q * np.maximum.reduce([g1 * CSh, CSf, C1, kr])

    def W(self, ent, phi=None, allnodes=False):
        phi = self.phi if phi is None else phi
        m = np.ones(self.nn, bool) if allnodes else self.ins
        lw = np.log(ent) - 2 * math.log(self.mu) + phi / 2
        lw = np.where(m & np.isfinite(lw), lw, -np.inf)
        i = int(np.argmax(lw))
        return lw[i] / L10, i


# ====================================================================== the decomposition
BASE = dict(face='nod', u0='C', t=TPB, forms='sel', ingr='pb', alg0='model', u1='pb', ingr1='pb', fam='sel', alg1='model',
            K='pb', z='pb', g1='pb')
EVEND = dict(face='nod', u0='un', t=TEV, forms='ev', ingr='ev', alg0='dump', u1='u1n', ingr1='ev', fam='ev', alg1='dump',
             K='ev', z='ev', g1='ev')


def evaluate(M, st, cache):
    """quantities at the inside nodes for a state; returns dict CSf, CSh, C1, C1G7, krec, entry (arrays over sel), W, at"""
    s = M.sel
    if st['face'] == 'tab':
        N = M.N
        q = dict(CSf=N['n_CSf3'], CSh=N['n_CSh3'], C1=N['n_C1L2'], C1G7=N['n_C1GL2'], krec=N['n_krec_Pi1L2'])
    else:
        k0 = ('z', st['u0'], st['t'], st['forms'], st['ingr'], st['alg0'])
        if k0 not in cache:
            cache[k0] = M.zeroth(st['u0'], st['t'], st['forms'], st['ingr'], st['alg0'])
        CSf, CSh = cache[k0]
        out = {}
        for n in (1, 7):
            k1 = ('c', n, st['u1'], st['ingr1'], st['fam'], st['alg1'])
            if k1 not in cache:
                cache[k1] = M.first(n, st['u1'], st['ingr1'], st['fam'], st['alg1'])
            out[n] = cache[k1]
        q = dict(CSf=CSf[s], CSh=CSh[s], C1=out[1][s], C1G7=out[7][s])
        q['krec'] = M.krec(q['C1'], q['C1G7'], q['CSh'], st['K'], st['z'])
    g1 = M.g1 if st['g1'] == 'pb' else float(M.d['z|G1X'])
    q['g1CSh'] = g1 * q['CSh']
    q['entry'] = M.i1q * np.maximum.reduce([q['g1CSh'], q['CSf'], q['C1'], q['krec']])
    lw = np.log(q['entry']) - 2 * math.log(M.mu) + M.N['phi'] / 2
    i = int(np.argmax(np.where(np.isfinite(lw), lw, -np.inf)))
    q['W'] = lw[i] / L10; q['at'] = i
    return q


QK = ('CSf', 'CSh', 'g1CSh', 'C1', 'C1G7', 'krec', 'entry')


def shift(qa, qb):
    """log10(qb/qa) per quantity: median, min, max over the inside nodes; and the W shift"""
    r = {}
    for k in QK:
        x = l10(qb[k]) - l10(qa[k]); x = x[np.isfinite(x)]
        r[k] = [float(np.median(x)), float(x.min()), float(x.max())] if len(x) else None
    r['W'] = qb['W'] - qa['W']
    return r


def lead_at(M, q):
    i = q['at']; v = {k: float(q[k][i]) for k in ('g1CSh', 'CSf', 'C1', 'krec')}
    u, vv, x = np.unravel_index(M.sel[i], M.sh)
    return dict(node=[int(u), int(vv), int(x)], lead=max(v, key=v.get), **{k: round(val, 7) for k, val in v.items()})


def validations(M):
    V = {}
    rel = lambda a, b: float(np.nanmax(np.abs(np.log10(np.asarray(a, float) / np.asarray(b, float)))))
    G = M.Gpb; s = M.sel; nf = M.nf
    gf, gh = GI.integrand(G, G['u0C'], M.mu_up, TPB, 0.0)
    V['integrand_pb_vs_cs3_If3'] = rel(gf, G['If3']); V['integrand_pb_vs_cs3_Ih3'] = rel(gh, G['Ih3'])
    # the two ingredient sets at the nodes (inside)
    d = M.d
    pairs = dict(kg=(G['kg'], nf('SD_KG')), k0=(G['k0'], nf('XS_')), k2p=(G['k2p'], nf('k2p_')), zf=(G['zf'], nf('zfr')),
                 Dd=(G['Dd'], nf('Ddg')), dK2=(G['dK2'], 6 * nf('DZ1') ** 2), DT=(G['DT'], nf('ex_DT')),
                 lamk=(G['lamk'].max(axis=0), nf('Kmax') ** 2 * nf('SD_KPAR')), t3=(G['t3'], M.Gev['t3']), iR3=(G['iR3'], nf('R') ** -3.0),
                 c=(G['c'], nf('c')), O2=(G['O2'], nf('O2')), DU2=(G['DU2'], nf('DU2')), RXX=(G['RXX'], nf('RXX')),
                 BR2=(G['BR2'], nf('BR2')), VQ=(G['VQ'], nf('DV2')), M11=(G['M11'], nf('M11')), M22=(G['M22'], nf('M22')))
    fld = {}
    for k, (a, b) in pairs.items():
        x = np.log10(np.maximum(a[s], 1e-300) / np.maximum(b[s], 1e-300)); x = x[np.isfinite(x)]
        fld[k] = [float(np.median(x)), float(x.min()), float(x.max())]
    V['fields_l10_pb_over_ev(med,min,max)'] = fld
    # the evaluator's integrand reproduced by the text's algebra with its ingredients, at its own u, t, L0
    for t in (TEV, TPB):
        for L in M.L0ORD:
            gf, gh = GI.integrand(M.Gev, d['z|un|%r' % t], M.mu, t, L)
            V['ev_integrand_t%g_L%g' % (t, L)] = [rel(np.log(gf) * 0 + gf, np.exp(np.ravel(d['z|gfh|%r|f|%r' % (t, L)]))),
                                                  rel(gh, np.exp(np.ravel(d['z|gfh|%r|h|%r' % (t, L)])))]
    u, _, _ = GI.u0_opt(M.Gev, M.mu, TEV, (float(d['z|G1X']) * M.rho(TEV)) ** 2, 0.3)
    x = np.log10(u / d['z|un|%r' % TEV])
    V['u0opt_ev_vs_un_l10(med,min,max)'] = [float(np.median(x)), float(x.min()), float(x.max())]
    V['rhoTPB_vs_CE0h/CE0f'] = rel(M.rho(TPB) ** 2, M.CEh / M.CE)
    V['CE0f_vs_CSH2_qm2'] = rel(M.CE, M.E.CSH2 * M.qm ** 2)
    # the first-order bracket: PORT-B's at its u1 against its own c_b; the evaluator's from its components against gNEW
    for n, key in ((1, 'c_b1L2'), (7, 'c_b7L2')):
        V['bracket_pb_n%d' % n] = rel(M.bracket(n, 'pb', 'pb'), M.N[key])
        V['bracket_ev_n%d' % n] = rel(M.bracket(n, 'u1n', 'ev'), M.w['w_gNEW%d' % n].ravel()[s])
    # the P-end from the tables at the node's piece (the read of terms2) and krec, entry
    N = M.N
    used = list(N['used']); pk = N['pieces']
    CSf = np.zeros(len(s))
    for m in range(len(s)):
        for q in range(2):
            k, j, c = pk[m, q]
            if k < 0: continue
            w2 = GI.form_v0w0({kk: G[kk][s[m]:s[m] + 1] for kk in ('DU2', 'RXX', 'BR2', 'D2', 'VQ', 'M11', 'M22')}, *N['cands'][c])[1][0]
            CSf[m] = max(CSf[m], math.sqrt(M.CE * w2 ** 2 * N['T_FTf3'][used.index(c)][k, j]))
    V['P_CSf3_from_tables'] = rel(CSf, N['n_CSf3'])
    kr = M.krec(N['n_C1L2'], N['n_C1GL2'], N['n_CSh3'], 'pb', 'pb')
    V['P_krec'] = rel(kr, N['n_krec_Pi1L2'])
    w = M.w; qm = M.qm
    kre = M.krec(w['x_C1'].ravel()[s] * qm, None, w['x_CShm'].ravel()[s] * qm, 'ev', 'ev')
    V['E_krec'] = rel(kre, w['x_krec'].ravel()[s] * qm)
    V['z_h_table'] = M.zcoef()['pb'][2]
    return V


def main():
    M = NM()
    res = dict(tag=TAG, mu=M.mu, qm=M.qm, g1=M.g1, xq=M.xq, nodes_inside=int(len(M.sel)))
    res['validations'] = validations(M)
    print(json.dumps(res['validations'], indent=1, default=float), flush=True)
    cache = {}
    # anchors
    P = evaluate(M, dict(BASE, face='tab'), cache)
    B = evaluate(M, BASE, cache)
    Ee = evaluate(M, EVEND, cache)
    w = M.w; qm = M.qm; s = M.sel
    Eev = dict(CSf=w['x_CSfm'].ravel()[s] * qm, CSh=w['x_CShm'].ravel()[s] * qm, C1=w['x_C1'].ravel()[s] * qm, krec=w['x_krec'].ravel()[s] * qm)
    res['evend_vs_evaluator_arrays'] = {k: float(np.max(np.abs(l10(Ee[k]) - l10(Eev[k])))) for k in Eev}
    res['evend_entry_vs_x_CP'] = float(np.max(np.abs(l10(Ee['entry']) - l10(w['x_CP'].ravel()[s] * qm))))
    lw_rec = np.log(w['x_CP'].ravel() * qm) - 2 * math.log(M.mu) + M.phi_ev / 2
    res['W_anchor'] = dict(proved_query={1: 11.928497971430184, 2: 10.711045}[wdev.SEEDA], P_nodes=P['W'], B_nodal_pb=B['W'], E_nodal_textphi=Ee['W'],
                           E_inside_evphi=float(np.max(np.where(M.ins, lw_rec, -np.inf)) / L10), record_all=float(lw_rec.max() / L10))
    res['lead'] = dict(P=lead_at(M, P), B=lead_at(M, B), E=lead_at(M, Ee))
    # one at a time from PORT-B's nodal base
    one = dict(face_tab_to_nod=('face', 'tab')) if False else {}
    SW = [('u0', 'opt'), ('u0', 'un'), ('t', TEV), ('forms', 'evform'), ('forms', 'evL0'), ('forms', 'ev'), ('ingr', 'ev'),
          ('u1', 'opt'), ('u1', 'u1n'), ('ingr1', 'ev'), ('ingr1', 'ev_lJ'), ('ingr1', 'ev_lDd'), ('ingr1', 'ev_lD'), ('ingr1', 'ev_geo'),
          ('fam', 'ev'), ('fam', 'evform'), ('fam', 'evL'), ('fam', 'pbown'), ('K', 'evK'), ('K', 'ev'), ('z', 'ev'), ('g1', 'ev')]
    res['from_PORT-B'] = {'face: tables -> nodal': shift(P, B)}
    for k, v in SW:
        q = evaluate(M, dict(BASE, **{k: v}), cache)
        res['from_PORT-B']['%s: %s -> %s' % (k, BASE[k], v)] = shift(B, q)
        print(k, v, round(q['W'] - B['W'], 4), flush=True)
    # one at a time from the evaluator's end (model with its ingredients, validated against its own integrand)
    EM = dict(EVEND, alg0='model', alg1='model')
    Em = evaluate(M, EM, cache)
    res['evmodel_vs_evend_W'] = Em['W'] - Ee['W']
    res['from_evaluator'] = {}
    for k in ('u0', 't', 'forms', 'ingr', 'u1', 'ingr1', 'fam', 'K', 'z', 'g1'):
        st = dict(EM, **{k: BASE[k]})
        if k == 'u0': st['u0'] = 'opt'
        q = evaluate(M, st, cache)
        res['from_evaluator']['%s: %s -> %s' % (k, EM[k], st[k])] = shift(Em, q)
    # cumulative, PORT-B -> evaluator
    order = [('face', 'nod'), ('u0', 'opt'), ('t', TEV), ('forms', 'ev'), ('ingr', 'ev'), ('u0', 'un'), ('alg0', 'dump'),
             ('u1', 'opt'), ('ingr1', 'ev'), ('u1', 'u1n'), ('fam', 'ev'), ('alg1', 'dump'), ('K', 'ev'), ('z', 'ev'), ('g1', 'ev')]
    st = dict(BASE, face='tab'); prev = P; cum = []
    for k, v in order:
        st = dict(st, **{k: v}); q = evaluate(M, st, cache)
        cum.append(dict(step='%s -> %s' % (k, v), W=q['W'], dW=q['W'] - prev['W'], lead=lead_at(M, q),
                        med={kk: float(np.median(l10(q[kk]) - l10(prev[kk]))) for kk in QK}))
        prev = q
    res['cumulative'] = cum
    # the admissible path: PORT-B's nodal base, then only choices the text lets a proved evaluation make
    adm = [('u1', 'opt'), ('fam', 'pbown'), ('fam', 'ev'), ('t', TEV), ('u0', 'opt'), ('forms', 'ev'), ('ingr1', 'ev_lJ')]
    st = dict(BASE); prev = B; cum2 = []
    for k, v in adm:
        st = dict(st, **{k: v}); q = evaluate(M, st, cache)
        cum2.append(dict(step='%s -> %s' % (k, v), W=q['W'], dW=q['W'] - prev['W'], lead=lead_at(M, q),
                         med={kk: float(np.median(l10(q[kk]) - l10(prev[kk]))) for kk in QK}))
        prev = q
    res['admissible_path'] = cum2
    res['tail'] = [dict(step='phi text -> phi(u, v) of the evaluator, inside nodes', W=res['W_anchor']['E_inside_evphi'],
                        dW=res['W_anchor']['E_inside_evphi'] - prev['W']),
                   dict(step='inside nodes -> all nodes (the record)', W=res['W_anchor']['record_all'],
                        dW=res['W_anchor']['record_all'] - res['W_anchor']['E_inside_evphi'])]
    fn = os.path.join(HERE, 'out', 'wdnm_%s.json' % (TAG if wdev.SEEDA == 1 else 's%d_%s' % (wdev.SEEDA, TAG)))
    json.dump(res, open(fn, 'w'), indent=1, default=float)
    print(json.dumps(dict(W_anchor=res['W_anchor'], lead=res['lead'], cumulative=[(c['step'], round(c['W'], 4), round(c['dW'], 4), c['lead']['lead']) for c in cum],
                          tail=res['tail'], evend=res['evend_vs_evaluator_arrays']), indent=1, default=float))
    print('wrote', fn)


if __name__ == '__main__':
    main()
