"""PORT-B items 2 (Lambda2) and 4 (Pi1), one case per run, on RIG-S3-A2's EntryPi (entry_pi2.py, c598e160, unaltered) with
the same cover, the same refinement rule, the same per-piece forms SEL and the same FLOAT stub providers.

Item 4 (Pi1): cs3.py (the third way of lem:tl5-hfomega-zero, 87:11086-11101) replaces cs.py inside entry_p0 (module
globals EP.CS, EP.T2), so every cover cell carries If3/Ih3 = R^-3 min(way 1, way 2, way 3) beside cs.py's If/Ih
(= R^-3 min(way 1, way 2), unchanged).  The face tables, SEL and the refinement are formed from If/Ih exactly as in
RIG-S3-A2 (so the old numbers are reproduced); the new face tables FTf3/FTh3 are formed from If3/Ih3 on the same cover
with the same SEL (any form per piece is valid).  C_S^(f,Omega), C_S^(h,Omega) <= the new C_S; C_P^0 = max(g1 C_S^h, C_S^f).

Item 2 (Lambda2): k_dir^Lambda (kdirL.item3L, item 1) in place of k_dir in b_Pi (eq:tl5-hfpi-c1, 87:10823), in Sigma^Pi and
s_Pi (87:10843-10846), so in C_1^Pi, C_1^(u0,Pi)(Gamma), k_rec^Pi, the entry and C_(1,rho)^Pi.  Two readings of "in place
of": (L) k_dir^Lambda in b_Pi only, the weight u1 unchanged (u1 = s_u ((k_dir + mu k2')/(mu k2'))^1/2, RIG-S3-A2's stated
choice); (L2) k_dir^Lambda also in the u1 rule, s_u rescanned by the same float scan.  Both are valid (u1 is a free
positive continuous weight).  C_(1,rho)^Pi is C_(1,rho)^j with s_Pi^2 in place of |d_gam|^2 (eq:tl5-hfa-c1 8839:
43 C_(E,0)^2 T^2 w0^6 sup(v0^6 R^-3 u1^-1 |d_gam|^2 (k2^z)^2/(1 - x^z)^2) int ...); k2^z = (1 - s1^v)^-1 q1 and x^z are
numbers (def:tl5-hfz-constants 6620, q1 at 4486), so the letter-free part is Crho := (C_(E,0)^2 w0^6 sup v0^6 R^-3
u1^-1 s^2)^1/2 and the ratio of C_(1,rho)^Pi to C_(1,rho)^j is the ratio of their Crho.  Per cover cell, s_Pi^2 <=
(d_gam^1)^2 where b_Pi <= b_o is proved on the whole cell for both families (n = 1 and Gamma at u0), else <=
max(|d_gam|, d_gam^1)^2.  b_o is bounded below with z', r_sharp >= 0 dropped and the providers' lower values.

usage: portrun.py SEED DOM   (mu, y0h fraction by case; rule C, Z0 6.7, face 64,32,8, nref 12, maxcells 60000, sflat 3e-4,
       xpsi 0.12, alpha 1, varpi 1e-6, tab sup_sSEED_S_o2.npz, as RIG-S3-A2's (2, S) run)"""
import sys, os, time, json, math
import numpy as np
import cells as CL, cells3 as C3, tmk as TK, face as FC, phi as PH, lf3, pw, rnew as RN
import entry_p0 as EP, entry_pi as EPI, entry_pi2 as EP2, tier2g as TG
import cs3, kdirL as KL, progx as PXF
import bnbW3 as BW
from ball import U as UR

U53 = 2.0 ** -53
CASES = {(1, 'A'): ('1e-05', 0.01), (2, 'A'): ('3e-05', 0.03), (1, 'S'): ('1e-06', 0.001), (2, 'S'): ('3e-06', 0.003)}
rup, rdn = EP2.rup, EP2.rdn
A2_TOP = dict(CSf=0.00466, CSh_g1=0.00598, C1=0.0132, C1G=0.0360, krec=0.0366, entry=0.04155)   # RIG-S3-A2 (2, S)


def _bc(a, n): return np.ravel(np.broadcast_to(np.asarray(a, float), (n,)))


class EntryPi3(EP2.EntryPi):
    TUPK = EP.EntryP0.TUPK + ('u0k0', 'k0', 'u0c')
    ARRK = EP.EntryP0.ARRK + ('W3f', 'W3h', 'W3f_lo', 'W3h_lo', 'If3', 'Ih3', 'If3_lo', 'Ih3_lo', 'way3wins_f', 'way3wins_h',
                              'th3f', 'th3h')

    def __init__(self, *a, **kw):
        EP.CS = cs3; EP.T2 = cs3.T2shim
        EP2.EntryPi.__init__(self, *a, **kw)

    def _face_terms(self, bx):
        """entry_pi2's face terms (same computation) plus lower bounds of K_rec^r, k_X, |d_gam|, d_gam^1, k0j and the
        enclosure of k_dir^Lambda (kdirL.item3L on the same order-1 jets)"""
        n = len(bx)
        try:
            F, (Ut, Vt, Xt) = C3.cell_jets_tmk_shared(self.bg, bx, 1)
            T2b = TG.cell_bounds(self.bg, bx, N=1, F=(F, (Ut, Vt, Xt)))
            I3 = lf3.item3(F, Xt, Ut)
            I4 = lf3.item4(I3, self._dummy(n), self.h, 1.0)
            IL = KL.item3L(F, Xt, Ut)
            ar = RN.ArRig
            S = pw.smooth(F, Xt, Ut, ar)
            k = ar.K(1, 100)
            iO2 = ar.recip(S['Om2'])
            k_i, k_o, e_i, e_o, l_v, l_u = self.par
            lR = __import__('wz').logR(S['R'], Ut, Vt)        # WP-Z: weights on the seed radius R_s(u, v)
            z = (lR * (-e_i) + (Vt + (-0.5)) * (-l_v) + k_i).exp()
            zb = (lR * (-e_o) + (Ut + 10.0) * (-l_u) + k_o).exp()
            k0 = iO2 * ar.recip((zb + k * z) * 2.0); k2p = iO2 * 50.0
            assert np.all(np.asarray(S['ic'].upper()) <= 100.0), "k2' = 50/Om^2 needs 1/c <= 100"
            U_ = lambda o: _bc(o.upper(), n)
            L_ = lambda o: _bc(o.lower(), n)
            bc = lambda a: _bc(a, n)
            return dict(K=bc(I4['Krecr'][0]), kX=bc(I3['kX'][0]), dgam=bc(I3['dgam'][0]), dg1=bc(I3['dg1'][0]),
                        kdir=(bc(I3['kdir'][0]), bc(I3['kdir'][1])), Ddg=bc(T2b['Ddg'][0]), iR3=U_(S['iR3']),
                        k2p=(U_(k2p), L_(k2p)), k2j=np.maximum(U_(k0), U_(k2p)),
                        K_lo=np.maximum(bc(I4['Krecr'][1]), 0.0), kX_lo=np.maximum(bc(I3['kX'][1]), 0.0),
                        dgam_lo=np.maximum(bc(I3['dgam'][1]), 0.0), dg1_lo=np.maximum(bc(I3['dg1'][1]), 0.0),
                        k0_lo=np.maximum(L_(k0), 0.0), kdirL=(bc(IL['kdirL'][0]), bc(IL['kdirL'][1])))
        except AssertionError:
            if n == 1:
                inf, zr = np.array([np.inf]), np.array([0.0])
                return dict(K=inf, kX=inf, dgam=inf, dg1=inf, kdir=(inf, zr), Ddg=inf, iR3=inf, k2p=(inf, zr), k2j=inf,
                            K_lo=zr, kX_lo=zr, dgam_lo=zr, dg1_lo=zr, k0_lo=zr, kdirL=(inf, zr))
            h_ = n // 2
            A, B = self._face_terms(bx[:h_]), self._face_terms(bx[h_:])
            return {k_: (tuple(np.concatenate([a, b]) for a, b in zip(A[k_], B[k_])) if isinstance(A[k_], tuple)
                         else np.concatenate([A[k_], B[k_]])) for k_ in A}

    # ------------------------------------------------------------------ the ported tables
    def _ells(self, I, lower=False):
        """(e1, e7): the four ells for n = 1 and for Gamma at u0, upper (entry_pi2's) or lower (z', r_sharp dropped)"""
        prov, bx, mu = self.prov, self.cover if I is self.Iface else None, self.mu_up
        n = len(I['K'])
        if not lower:
            xp, s1 = prov['xpsi'].up(), prov['s1'].up(); al = np.full(n, prov['alphaA'].up())
            a1, a7 = rup(math.sqrt(43 / 2) * al, 2), rup(math.sqrt(301 / 2) * al, 2)
            r7 = math.sqrt(7.0) * (1 + 2 * UR)
            e1 = EP2.ells(I['K'], I['zp'], I['rs'], a1, I['kX'], I['dgam'], I['dg1'], xp, s1, al, mu, 1.0)
            e7 = EP2.ells(I['K'], I['zp'], I['rs'], a7, I['kX'], I['dgam'], I['dg1'], xp, s1, al, mu, r7)
            return e1, e7
        xp, s1 = prov['xpsi'].lo(), prov['s1'].lo(); al = np.full(n, prov['alphaA'].lo())
        a1, a7 = rdn(math.sqrt(43 / 2) * al, 2), rdn(math.sqrt(301 / 2) * al, 2)
        z0 = np.zeros(n)
        e1 = EP2.ells(I['K_lo'], z0, z0, a1, I['kX_lo'], I['dgam_lo'], I['dg1_lo'], xp, s1, al, self.mu * (1 - 2 * UR), 1.0)
        e7 = EP2.ells(I['K_lo'], z0, z0, a7, I['kX_lo'], I['dgam_lo'], I['dg1_lo'], xp, s1, al, self.mu * (1 - 2 * UR),
                      math.sqrt(7.0) * (1 - 2 * UR))
        return tuple(rdn(v, 64) for v in e1), tuple(rdn(v, 64) for v in e7)

    def _bo_lo(self, I, el):
        lD, lJ, _, _ = el
        vp = self.prov['varpi'].lo()
        k2j = np.maximum(I['k0_lo'], I['k2p'][1])
        return rdn(I['dgam_lo'] ** 2 * (lD * np.sqrt(I['k2p'][1]) + (lJ + math.sqrt(2 * vp)) * np.sqrt(k2j)) ** 2, 16)

    def _bP_up(self, I, eu, kd):
        _, _, lDP, lJP = eu
        lJdp = lJP + I['dgam'] * np.sqrt(2 * I['varpi'])
        return rup((np.sqrt(kd) + lDP * np.sqrt(I['k2p'][0]) + lJdp * np.sqrt(I['k2j'])) ** 2, 16)

    def _u1(self, I, kd, su):
        mu = self.mu_up
        rat_up = rup((kd[0] + mu * I['k2p'][0]) / rdn(mu * I['k2p'][1]), 4)
        rat_lo = rdn((kd[1] + mu * (1 - 2 * UR) * I['k2p'][1]) / rup(mu * I['k2p'][0]), 4)
        return rup(su * np.sqrt(rat_up), 2), rup(1.0 / (su * np.sqrt(rat_lo)), 2)

    def _br(self, I, kd_b, kd_u, su, ee):
        u1, u1i = self._u1(I, kd_u, su)
        J = dict(iR3=I['iR3'], Ddg=I['Ddg'], dgam=I['dgam'], varpi=I['varpi'], kdir=kd_b, k2p=I['k2p'][0], k2j=I['k2j'],
                 u1=u1, u1inv=u1i)
        return EP2.bracket_C1(J, self.mu_up, ee)

    def _scan(self, I, kd_u, e7):
        sc = {}
        for e_ in range(-6, 13):
            sv = 2.0 ** e_
            sc[sv] = float(np.max(np.log(np.maximum(self._br(I, I['kdir'][0], kd_u, sv, e7), 1e-300))))
        return min(sc, key=sc.get)

    def port(self, log=print):
        T = time.time()
        I, bx, Q = self.Iface, self.cover, self.Qcover
        e1, e7 = self._ells(I)
        l1, l7 = self._ells(I, lower=True)
        su = self.su
        kd, kL = I['kdir'], I['kdirL']
        # b brackets of C_1^Pi (n = 1) and C_1^Pi[n = 7] (Gamma at u0)
        chk = self._br(I, kd[0], kd, su, e1)
        assert np.array_equal(chk, self.b1), 'the old bracket is not reproduced'
        self.b1L, self.b7L = self._br(I, kL[0], kd, su, e1), self._br(I, kL[0], kd, su, e7)
        self.su2 = self._scan(I, kL, e7)
        self.b1L2, self.b7L2 = self._br(I, kL[0], kL, self.su2, e1), self._br(I, kL[0], kL, self.su2, e7)
        # Sigma^Pi per cell (proved on the whole cell for both families), s_Pi^2
        bo1, bo7 = self._bo_lo(I, l1), self._bo_lo(I, l7)
        inP = (self._bP_up(I, e1, kd[0]) <= bo1) & (self._bP_up(I, e7, kd[0]) <= bo7)
        inL = (self._bP_up(I, e1, kL[0]) <= bo1) & (self._bP_up(I, e7, kL[0]) <= bo7)
        sj = rup(I['dgam'] ** 2, 1); sm_ = rup(np.maximum(I['dgam'], I['dg1']) ** 2, 1); s1_ = rup(I['dg1'] ** 2, 1)
        sP, sL = np.where(inP, s1_, sm_), np.where(inL, s1_, sm_)
        _, u1i = self._u1(I, kd, su); _, u1i2 = self._u1(I, kL, self.su2)
        rr = lambda ui, s2: rup(I['iR3'] * ui * s2, 4)
        self.inP, self.inL = inP, inL
        K_, J_ = self.SEL.shape
        used = [int(c) for c in np.unique(self.SEL)]
        self.T3 = {nm: {} for nm in ('FTf3', 'FTh3', 'FT1L', 'FT7L', 'FT1L2', 'FT7L2', 'FTrj', 'FTrP', 'FTrL', 'FTrL2')}
        vals = dict(FT1L=self.b1L, FT7L=self.b7L, FT1L2=self.b1L2, FT7L2=self.b7L2, FTrj=rr(u1i, sj), FTrP=rr(u1i, sP),
                    FTrL=rr(u1i, sL), FTrL2=rr(u1i2, sL))
        for c in used:
            v0sq = cs3.form_v0w0(Q, *self.cands[c])[0]
            v4 = rup(v0sq * v0sq, 2); v6 = rup(v0sq * v0sq * v0sq, 3)
            self.T3['FTf3'][c] = FC.FaceTable(bx, rup(v4 * Q['If3'], 2), self.slabs, self.bgrid).FT
            self.T3['FTh3'][c] = FC.FaceTable(bx, rup(v4 * Q['Ih3'], 2), self.slabs, self.bgrid).FT
            for nm, v in vals.items():
                self.T3[nm][c] = FC.FaceTable(bx, rup(v6 * v, 2), self.slabs, self.bgrid).FT
        log('ported tables: %d forms, s_u %g (k_dir) / %g (k_dir^Lambda in the u1 rule), Sigma^Pi proved on %.1f%% (k_dir) / '
            '%.1f%% (k_dir^Lambda) of %d cover cells; %.0fs' % (len(used), su, self.su2, 100 * inP.mean(), 100 * inL.mean(),
                                                                  len(bx), time.time() - T))

    # ------------------------------------------------------------------ per query cell
    def terms2(self, bx):
        tr = FC.tau_ranges(bx)
        t1lo, t1hi, t2lo, t2hi = tr[:4]
        self._want_k = True
        Q = self.cellbounds(bx, soft=True)
        self._want_k = False
        P = self.tab2.upper(bx, ['z1u', 'z2u', 'rsharp'])
        n = len(bx)
        spec = dict(CSf=(self.CE0f, 4, self.FTf), CSh=(self.CE0h, 4, self.FTh), CSf3=(self.CE0f, 4, self.T3['FTf3']),
                    CSh3=(self.CE0h, 4, self.T3['FTh3']), C1=(self.CE0f, 6, self.FT1), C1G=(self.CE0f, 6, self.FT7),
                    C1L=(self.CE0f, 6, self.T3['FT1L']), C1GL=(self.CE0f, 6, self.T3['FT7L']),
                    C1L2=(self.CE0f, 6, self.T3['FT1L2']), C1GL2=(self.CE0f, 6, self.T3['FT7L2']),
                    Crj=(self.CE0f, 6, self.T3['FTrj']), CrP=(self.CE0f, 6, self.T3['FTrP']),
                    CrL=(self.CE0f, 6, self.T3['FTrL']), CrL2=(self.CE0f, 6, self.T3['FTrL2']))
        o = {k: np.zeros(n) for k in spec}
        cache = {}
        for i in range(n):
            if Q['fail'][i]:
                for k in o: o[k][i] = np.inf
                continue
            for (k, j) in self._pieces(t1lo[i], t1hi[i], t2lo[i], t2hi[i]):
                c = int(self.SEL[k, j])
                if c not in cache:
                    cache[c] = cs3.form_v0w0(Q, *self.cands[c])[1]
                w2 = cache[c][i]
                wp = {4: w2 ** 2 * (1 + 4 * U53), 6: w2 ** 3 * (1 + 6 * U53)}
                for key, (ce, p, ft) in spec.items():
                    v = ce[1] * wp[p] * ft[c][k, j]
                    s = math.sqrt(v) * (1 + 4 * U53) if v >= 0 else np.inf
                    o[key][i] = max(o[key][i], s)
        mu = self.mu_up; sm = math.sqrt(mu) * (1 + 2 * UR)
        s1 = self.prov['s1'].up(); xq = self.prov['xpsiq'].up()
        i1s = 1.0 / rdn(1.0 - s1, 1)
        xPq = xq + s1 * (1 - xq)
        Kr = Q['Krecr'][0]
        def krec(C1, C1G, CSh):
            return rup(rup(Kr * C1G, 2) + P['z1u'] * sm * C1 + P['z2u'] * mu * CSh + i1s * mu * P['rsharp'] * CSh, 8)
        def ent(CSf, CSh, C1, kr):
            return rup(np.maximum.reduce([rup(self.g1 * CSh, 1), CSf, C1, kr]) / rdn(1.0 - xPq, 2), 2)
        var = dict(old=('CSf', 'CSh', 'C1', 'C1G'), Pi1=('CSf3', 'CSh3', 'C1', 'C1G'), L=('CSf', 'CSh', 'C1L', 'C1GL'),
                   L2=('CSf', 'CSh', 'C1L2', 'C1GL2'), Pi1L=('CSf3', 'CSh3', 'C1L', 'C1GL'), Pi1L2=('CSf3', 'CSh3', 'C1L2', 'C1GL2'))
        for v, (f, h, c1, cg) in var.items():
            o['krec_' + v] = krec(o[c1], o[cg], o[h])
            o['C1G_' + v] = rup(Kr * o[cg], 2)
            o['entry_' + v] = ent(o[f], o[h], o[c1], o['krec_' + v])
        o['CP0_old'] = np.maximum(rup(self.g1 * o['CSh'], 1), o['CSf'])
        o['CP0_Pi1'] = np.maximum(rup(self.g1 * o['CSh3'], 1), o['CSf3'])
        o['CSh_g1'] = rup(self.g1 * o['CSh'], 1); o['CSh3_g1'] = rup(self.g1 * o['CSh3'], 1)
        return o, tr

    def node_terms(self, pts, batch=256):
        """thin enclosures at points (degenerate boxes): cs3's If3, Ih3, W3f, W3h (upper and lower), the way-3 ingredients
        (upper side) for the evaluator's form, and the face terms with b_Pi(k_dir^Lambda) for both families"""
        out = []
        for b0 in range(0, len(pts), batch):
            p = pts[b0:b0 + batch]
            F, (Ut, Vt, Xt) = C3.cell_jets_tmk_shared(self.bg, p, 1)
            T2b = cs3.T2shim.cell_bounds(self.bg, p, N=1, F=(F, (Ut, Vt, Xt)))
            Qp = cs3.cell_terms(F, Xt, Ut, Vt, T2b, self.par, self.mu_up, self.y0h * (1 + 2 * UR), self.rule, self.Z0)
            n = len(p)
            r = {k: _bc(Qp[k], n) for k in ('If', 'Ih', 'If_lo', 'Ih_lo', 'If3', 'Ih3', 'If3_lo', 'Ih3_lo', 'W3f', 'W3h',
                                            'W3f_lo', 'W3h_lo')}
            r['DZmax'] = _bc(T2b['DZmax'][0], n); r['dK2'] = _bc(T2b['dK2'][0], n); r['sumDZ2'] = _bc(T2b['sumDZ2'][0], n)
            r['Ddg'] = _bc(T2b['Ddg'][0], n); r['u0'] = _bc(Qp['u0c'][0], n); r['k0'] = _bc(Qp['k0'][0], n)
            out.append(r)
        R = {k: np.concatenate([o[k] for o in out]) for k in out[0]}
        I = self.face_terms(pts)
        e1, e7 = self._ells(I)
        R['bP1L'] = self._bP_up(I, e1, I['kdirL'][0]); R['bP7L'] = self._bP_up(I, e7, I['kdirL'][0])
        R['bP1'] = self._bP_up(I, e1, I['kdir'][0]); R['bP7'] = self._bP_up(I, e7, I['kdir'][0])
        return R


def stats(a):
    a = np.asarray(a, float); a = a[np.isfinite(a)]
    return [float(a.min()), float(np.median(a)), float(a.max())] if len(a) else None


def main():
    SEED, DOM = int(sys.argv[1]), sys.argv[2]
    MUD, YF = CASES[(SEED, DOM)]
    nnodes = int(os.environ.get('PORT_NODES', '1200'))
    TK.set_order(3)
    T0 = time.time()
    TAG = os.environ.get('PORT_TAG', '')
    lg = open('portrun_s%d_%s%s.log' % (SEED, DOM, TAG), 'a')
    def log(s):
        print(s, flush=True); lg.write(s + '\n'); lg.flush()
    bg = CL.Background(SEED); dom = FC.Domain(DOM)
    MU = float(MUD)
    uu, ao, vv, ai, rrec = BW.g0c_rates(SEED, dom.ustar, MU)
    wt = PH.Weight(PH.PLRate(uu, ao, -10.0), PH.PLRate(vv, ai, 0.5), dom.ustar if DOM == 'A' else -1.1, 3.5)
    if DOM == 'S': wt.us = PH._fr(dom.US_HI)
    prov = EP2.stub_providers(SEED, DOM, alpha=1.0, varpi=1e-6, xpsi=0.12)
    tab = 'sup_s%d_S_o2.npz' % SEED
    log('case (%d, %s): mu %s, y0h %g mu^-2, tab %s, rates %s' % (SEED, DOM, MUD, YF, tab, json.dumps(rrec)))
    FG = tuple(int(z) for z in os.environ.get('PORT_FACE', '64,32,8').split(','))      # smoke tests only
    NREF = int(os.environ.get('PORT_NREF', '12')); QG = int(os.environ.get('PORT_QG', '8'))
    if FG != (64, 32, 8) or NREF != 12: log('SMOKE settings: face %s nref %d query grid %d' % (FG, NREF, QG))
    E = EntryPi3(bg, dom, FG, SEED, MUD, 3e-4, prov, tab, h='2e-4', rule='C', Z0=6.7, y0h_frac=YF,
                 phi_sup=lambda a_, b_: wt.sup_arr(a_, b_), nref=NREF, rtol=0.02, max_cells=60000, log=log)
    log('EntryPi built: %d cover cells, %.0fs' % (len(E.cover), time.time() - T0))
    E.port(log)
    Q, I = E.Qcover, E.Iface
    res = dict(case=[SEED, DOM], mu=MUD, y0h_frac=YF, tab=tab, cover_cells=len(E.cover), su=E.su, su2=E.su2,
               status=E.status, rates='FLOAT placeholder: ' + json.dumps(rrec))
    # cover level (Pi1)
    r3f, r3h = Q['If3'] / Q['If'], Q['Ih3'] / Q['Ih']
    res['cover_Pi1'] = dict(If3_over_If=stats(r3f), Ih3_over_Ih=stats(r3h), way3wins_f=float(np.mean(Q['way3wins_f'])),
                            way3wins_h=float(np.mean(Q['way3wins_h'])),
                            theta_f=np.bincount(Q['th3f'][Q['way3wins_f']].astype(int), minlength=8).tolist(),
                            theta_h=np.bincount(Q['th3h'][Q['way3wins_h']].astype(int), minlength=8).tolist(),
                            If_lo_le_If3=bool(np.all(Q['If3_lo'] <= Q['If3'])), Ih_lo_le_Ih3=bool(np.all(Q['Ih3_lo'] <= Q['Ih3'])),
                            If3_le_If=bool(np.all(Q['If3'] <= Q['If'])), Ih3_le_Ih=bool(np.all(Q['Ih3'] <= Q['Ih'])))
    res['cover_Lambda2'] = dict(kdirL_over_kdir=stats(I['kdirL'][0] / I['kdir'][0]), sup_kdir=float(np.max(I['kdir'][0])),
                                sup_kdirL=float(np.max(I['kdirL'][0])), b1L_over_b1=stats(E.b1L / E.b1), b7L_over_b7=stats(E.b7L / E.b7),
                                b1L2_over_b1=stats(E.b1L2 / E.b1), b7L2_over_b7=stats(E.b7L2 / E.b7),
                                sigmaPi_kdir=float(E.inP.mean()), sigmaPi_kdirL=float(E.inL.mean()),
                                b_le=bool(np.all(E.b1L <= E.b1) and np.all(E.b7L <= E.b7)))
    log('cover Pi1: %s' % json.dumps(res['cover_Pi1']))
    log('cover Lambda2: %s' % json.dumps(res['cover_Lambda2']))
    # consistency: the old variant reproduces entry_pi2's terms_upper
    pref = 1.0 / (MU * MU) * (1 + 6 * U53)
    t0, t1 = dom.t_range()
    boxes = FC.grid_boxes(t0, t1, QG, QG, QG)
    may, _ = dom.flags(boxes); boxes = boxes[may]
    o, tr = E.terms2(boxes[:12])
    ref = E.terms_upper(boxes[:12], tr)
    for k in ('CSf', 'CSh', 'C1', 'C1G', 'krec', 'entry'):
        a_ = o[k] if k in ('CSf', 'CSh', 'C1') else o[k + '_old']
        assert np.allclose(a_, ref[k], rtol=1e-15, atol=0), k
    log('old variant = entry_pi2.terms_upper on 12 cells (CSf, CSh, C1, C1G, krec, entry), exactly')
    def W(o_, tr_, key):
        ph = wt.sup_arr(tr_[1], tr_[3])
        return pref * np.exp(0.5 * ph) * (1 + 4 * U53) * o_[key] * (1 + 4 * U53)
    # query cells: the QGxQGxQG start grid, then bisect every cell whose bound is not finite (failed enclosure) and the top 16
    # finite cells (by the larger of the old and new W), until 3 levels are done and no cell is infinite (at most 8 levels)
    o, tr = E.terms2(boxes)
    hist = []
    for lev in range(9):
        wo, wn = W(o, tr, 'entry_old'), W(o, tr, 'entry_Pi1L')
        wm = np.maximum(wo, wn); fin = np.isfinite(wm)
        fmax = lambda key: float(np.max(W(o, tr, key))) if fin.all() else float('inf')
        hist.append(dict(level=lev, cells=len(boxes), infinite=int((~fin).sum()), W_old=fmax('entry_old'), W_Pi1=fmax('entry_Pi1'),
                         W_L=fmax('entry_L'), W_L2=fmax('entry_L2'), W_Pi1L=fmax('entry_Pi1L'), W_Pi1L2=fmax('entry_Pi1L2')))
        log('query level %d: %s' % (lev, json.dumps(hist[-1])))
        if (lev >= 3 and fin.all()) or lev == 8: break
        hot = ~fin
        fi = np.nonzero(fin)[0]
        hot[fi[np.argsort(-wm[fi])[:16]]] = True
        top = np.nonzero(hot)[0][:1024]
        hb = boxes[top]; m = CL.snap(0.5 * (hb[:, :, 0] + hb[:, :, 1]))
        kids = []
        for bits in range(8):
            c_ = hb.copy()
            for ax in range(3):
                if (bits >> ax) & 1: c_[:, ax, 0] = m[:, ax]
                else: c_[:, ax, 1] = m[:, ax]
            kids.append(c_)
        kids = np.concatenate(kids); mk, _ = dom.flags(kids); kids = kids[mk]
        ok_, tk_ = E.terms2(kids)
        keep = np.ones(len(boxes), bool); keep[top] = False
        boxes = np.concatenate([boxes[keep], kids])
        o = {k: np.concatenate([o[k][keep], ok_[k]]) for k in o}
        tr = tuple(np.concatenate([a[keep], b]) for a, b in zip(tr, tk_))
    res['query_levels'] = hist
    keys = [k for k in o]
    res['query_sup'] = {k: (float(np.max(o[k])) if np.all(np.isfinite(o[k])) else float('inf')) for k in keys}
    res['query_W_sup'] = {v: float(W(o, tr, 'entry_' + v).max()) for v in ('old', 'Pi1', 'L', 'L2', 'Pi1L', 'Pi1L2')}
    rat = {}
    for a_, b_ in (('CSf3', 'CSf'), ('CSh3', 'CSh'), ('CP0_Pi1', 'CP0_old'), ('C1L', 'C1'), ('C1GL', 'C1G'), ('C1L2', 'C1'),
                   ('C1GL2', 'C1G'), ('krec_Pi1', 'krec_old'), ('krec_L', 'krec_old'), ('krec_Pi1L', 'krec_old'),
                   ('entry_Pi1', 'entry_old'), ('entry_L', 'entry_old'), ('entry_L2', 'entry_old'), ('entry_Pi1L', 'entry_old'),
                   ('entry_Pi1L2', 'entry_old'), ('CrP', 'Crj'), ('CrL', 'Crj'), ('CrL2', 'Crj')):
        rat[a_ + '/' + b_] = stats(o[a_] / o[b_])
    res['query_ratios'] = rat
    wq = W(o, tr, 'entry_old'); wq = np.where(np.isfinite(wq), wq, -1.0)
    top = np.argsort(-wq)[:16]
    res['top_cells_old'] = {k: float(np.max(o[k][top])) for k in ('CSf', 'CSh_g1', 'C1', 'C1G_old', 'krec_old', 'entry_old', 'CSf3',
                                                               'CSh3_g1', 'C1L', 'C1G_L', 'krec_Pi1L', 'entry_Pi1L')}
    res['A2_top_terms_recorded'] = A2_TOP if (SEED, DOM) == (2, 'S') else None
    log('query sup: %s' % json.dumps(res['query_sup']))
    log('query W sup: %s' % json.dumps(res['query_W_sup']))
    log('query ratios: %s' % json.dumps(rat))
    np.savez_compressed('portrun_s%d_%s%s_cells.npz' % (SEED, DOM, TAG), boxes=boxes, **{k: o[k] for k in keys})
    json.dump(res, open('portrun_s%d_%s%s.json' % (SEED, DOM, TAG), 'w'), indent=1, default=float)
    # nodes: the evaluator's grid nodes inside cover cells
    T = time.time()
    tg, sg, xg = PXF.egrid()
    cg = PXF.cell_grid(E.cover, tg, sg, xg)
    allnodes = np.unique(np.concatenate([c for c in cg if len(c)])) if any(len(c) for c in cg) else np.zeros(0, int)
    rng = np.random.default_rng(11)
    pick = np.sort(rng.choice(allnodes, size=min(nnodes, len(allnodes)), replace=False))
    pairs = [(i, nd) for i, c in enumerate(cg) for nd in np.intersect1d(c, pick, assume_unique=True)]
    ci = np.array([p[0] for p in pairs]); ni = np.array([p[1] for p in pairs])
    it, isg, ix = np.unravel_index(pick, (len(tg), len(sg), len(xg)))
    pts = np.stack([np.stack([tg[it], tg[it]], 1), np.stack([sg[isg], sg[isg]], 1), np.stack([xg[ix], xg[ix]], 1)], 1)
    R = E.node_terms(pts)
    pos = np.searchsorted(pick, ni)
    nd = {}
    for key, cellv in (('If3', Q['If3']), ('Ih3', Q['Ih3']), ('W3f', Q['W3f']), ('W3h', Q['W3h']), ('If', Q['If']), ('Ih', Q['Ih'])):
        cu = cellv[ci]; pu = R[key][pos]; pl = R[key + '_lo'][pos]
        nd[key] = dict(pairs=len(ci), viol_vs_point_upper=int(np.sum(cu < pu)), viol_vs_point_lower=int(np.sum(cu < pl)),
                       cell_over_point=stats(cu / (0.5 * (pu + pl))), point_rel_width=float(np.max((pu - pl) / np.maximum(pu, 1e-300))))
    # Lambda2 at nodes: the cell's b_Pi(k_dir^Lambda) against the point's (both upper bounds; the point's >= the value)
    bP1L_c = E._bP_up(I, E._ells(I)[0], I['kdirL'][0]); bP7L_c = E._bP_up(I, E._ells(I)[1], I['kdirL'][0])
    for key, cv in (('bP1L', bP1L_c), ('bP7L', bP7L_c)):
        cu = cv[ci]; pu = R[key][pos]
        nd[key] = dict(pairs=len(ci), viol=int(np.sum(cu < pu)), cell_over_point=stats(cu / pu))
    nd['bPL_over_bP_at_nodes'] = dict(n1=stats(R['bP1L'] / R['bP1']), n7=stats(R['bP7L'] / R['bP7']))
    # the text's way 3 in floats at the nodes (progx.way3 with the evaluator's float fields, DD2 = d_K^2, L = 0) and the
    # evaluator's form (DD2 = 6 DZ1^2 with DZ1 := DZmax, L = 0.3; its P21LG term not included) at the same weight u0
    q = PXF.nodes(SEED, tg, sg, xg)
    qs = {k: np.asarray(q[k])[pick] for k in ('Kmax2', 'SD_KPAR', 'c', 'DT', 'SD_KG')}
    t_ = E.y0h * MU * MU
    dK2m = R['dK2']; DT2 = np.maximum(R['sumDZ2'] - R['dK2'], 0.0)
    qs['DT'] = np.sqrt(DT2)
    tf, th_ = PXF.way3(qs, R['u0'], R['Ddg'], R['k0'], MU, t_, dK2m, L=0.0)
    ef, eh = PXF.way3(qs, R['u0'], R['Ddg'], R['k0'], MU, t_, 6 * R['DZmax'] ** 2, L=0.3)
    nd['text_float_way3'] = dict(f_over_point=stats(tf / R['W3f']), h_over_point=stats(th_ / R['W3h']),
                                 viol_cell_lt_text_float=int(np.sum(Q['W3f'][ci] < tf[pos]) + np.sum(Q['W3h'][ci] < th_[pos])))
    nd['evaluator_form_over_text'] = dict(f=stats(ef / tf), h=stats(eh / th_))
    nd['nodes'] = int(len(pick)); nd['time_s'] = time.time() - T
    res['nodes'] = nd
    log('nodes: %s' % json.dumps(nd))
    res['total_s'] = time.time() - T0
    json.dump(res, open('portrun_s%d_%s%s.json' % (SEED, DOM, TAG), 'w'), indent=1, default=float)
    log('DONE (%d, %s) %.0fs' % (SEED, DOM, time.time() - T0))


if __name__ == '__main__':
    main()
