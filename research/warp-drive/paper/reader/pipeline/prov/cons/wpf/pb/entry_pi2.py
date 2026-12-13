"""RIG-S3-A2, item 5: the entry of C_P^v with index Pi, (1 - x^Pi_q)^-1 max(g1 C_S^(h,Pi), C_S^(f,Pi), C_1^Pi, k_rec^Pi),
on top of builder A's EntryP0 (same cover, same per-piece forms SEL, same face-table machinery), with every
letter-dependent number taken from a Provider, so that RIG-LIE's enclosures plug in without touching this file.

Definitions (chapter 87 at HEAD, line numbers of ch87_HEAD.md):
  C_1^Pi[l_D, l_J; l_D^d, l_J^d](p)^2 = C_(E,0)(y)^2 w0(p)^6 sup_(Sigma_1(a,b)) v0^6 R^-3 ((u1^a + 6 l_gam)(mu^1/2 k2'^1/2 +
      varpi'^1/2 k2j^1/2)^2 + u1^-1 min(b_o, b_Pi))                                              (eq:tl5-hfpi-c1 10820-10829)
  l_D^Theta(W) = k1^(D,r) (1 + (43n)^1/2 x^psi/(1 - x^psi)),
  l_J^Theta(W) = mu^1/2 (k1^(D,r) z' + (1 - s1)^-1 r_sharp) + (1 - s1)^-1 a_A(W) + (43n)^1/2 x^psi (k1^r - k1^(D,r) + 2)/(1 - x^psi)
                                                                                                  (10833-10838)
  l_D^Pi(W) = d_gam^1 (43n)^1/2 x^Pi k1^(D,r)/(1 - x^psi),  x^Pi = x^psi + s1 (1 - x^psi)        (eq:tl5-hfpi-l 10779-10781)
  l_J^Pi(W) = mu^1/2 (k_X z' + |d_gam| r_sharp) + d_gam^1 a_A(W) + d_gam^1 (43n)^1/2 (x^Pi (k1^r - k1^(D,r)) + 2 x^psi)/(1 - x^psi)
  k1^(D,r) = K_rec^r, k1^r = K_rec^r (1 + mu^1/2 z') + (1 - s1^v)^-1 (mu^1/2 r_sharp + alpha_A^(N-1,mu))  (lem:tl5-hfr-face 8501-8502)
  a_A(W) <= (43n/2)^1/2 alpha_A^(N-1,mu)                                                         (87:6909)
  C_1^Pi = the largest C_1^Pi({B}), |B| <= N - 3: n = 1, and with the bound of a_A the integrand does not depend on B.
  C_1^(u,Pi)(Gamma) = K_sharp^u(p) C_1^Pi[l~...] with 43^1/2 k_Gam^u/K_sharp^u(p) for (43 7)^1/2 and a_A^u(Gamma)/K_sharp^u(p)
      for a_A(Gamma) (10838-10843, lem:tl5-hfr-fam 8546-8556).  Choice here: u = u0(p), the equaliser of lem:tl5-hfr-rec
      (lf3.item4 'opt'), at which k_T |T|^-1 = k_R lam_M^-1/2 = K_sharp = K_rec^r; then k_Gam^u = 7^1/2 K_rec^r exactly, and
      a_A^u(Gamma) = K_rec^r(p) a_A(Gamma) (both weights equal), so the replacements are 301^1/2 and a_A(Gamma) <= (301/2)^1/2
      alpha_A: C_1^(u0,Pi)(Gamma)(p) = K_rec^r(p) C_1^Pi[n = 7](p).
  k_rec^Pi = C_1^(u,Pi) + z1^u mu^1/2 C_1^Pi + z2^u mu C_S^(h,Pi) + (1 - s1)^-1 mu r_sharp C_S^(h,Pi)   (eq:tl5-hfr-krec 8640
      with index Pi through def:tl5-hfpi-constants 10914; z1^u, z2^u, r_sharp at p, with u = u0(p))
  entry = (1 - x^Pi_q)^-1 max(g1 C_S^(h,Pi), C_S^(f,Pi), C_1^Pi, k_rec^Pi), x^Pi_q = x^psi_q + s1 (1 - x^psi_q).
The stated choices beyond builder A's: l_gam = 0 (constant forms), u1 := s_u ((k_dir + mu k2')/(mu k2'))^1/2 (a positive
continuous function; the number s_u is picked by a float scan, any value is valid), u = u0(p), h = H (the h = s1^v of
lem:tl5-hfr-rec; every K_rec^r, z^u is nondecreasing in h, so the bounds hold for every s1^v <= H).
Letter-free ingredients and their source: d_gam, d_gam^1, k_dir, k_X, K_rec^r (lf3.py, order-0/1 jets), |D d_gam| (tier2g),
k0j, k2' (cs.py's formulas), z', r_sharp at face points and z1^u, z2^u, r_sharp at p (order2.py + lf3.item4 through the
lookup table sup_sSEED_S_o2.npz of supbb.py; the D* table covers D_A, a subset).
Letter-dependent ingredients (Providers): x^psi, x^psi_q, s1 (numbers), alpha_A^(N-1,mu) and varpi' (functions; a scalar
provider stands for a constant function).  The entry's status is PROVED only if every provider is PROVED; otherwise FLOAT.
Every formula is nondecreasing in each enclosed ingredient (selftest()), so upper bounds compose.
For the Omega constants: cs_upper() returns the per-cell upper bounds of C_S^(f,Pi), C_S^(h,Pi) (the brief: proved Pi upper
bounds also bound C_S^(f,Omega), C_S^(h,Omega))."""
import math, time
import numpy as np
import cells3 as C3, cs as CS, face as FC, lf3, pw, rnew as RN, entry_p0 as EP, entry_pi as EPI, tier2g as TG
from ball import U as UR

EP.T2 = TG                                   # the Gram bound of frak z (item 1)
U53 = 2.0 ** -53
SQ43_UP = math.sqrt(43.0) * (1 + 2 * UR)
SQ301_UP = math.sqrt(301.0) * (1 + 2 * UR)


class Provider:
    """a letter-dependent ingredient: status 'PROVED' or 'FLOAT', its source, and either scalar = (upper, lower) or
    cells = a function bx -> (upper, lower) arrays (bounds over each cell; RIG-LIE's per-cell delivery format)"""
    def __init__(self, name, status, source, scalar=None, cells=None):
        assert status in ('PROVED', 'FLOAT') and (scalar is None) != (cells is None)
        self.name, self.status, self.source, self.scalar, self.cells = name, status, source, scalar, cells

    def up(self, bx=None):
        if self.scalar is not None:
            return self.scalar[0] if bx is None else np.full(len(bx), float(self.scalar[0]))
        return np.asarray(self.cells(bx)[0], float)

    def lo(self, bx=None):
        if self.scalar is not None:
            return self.scalar[1] if bx is None else np.full(len(bx), float(self.scalar[1]))
        return np.asarray(self.cells(bx)[1], float)


# FLOAT stand-ins for the wiring test (NOT estimates of the letters, except where the source says so)
_S1CAP = {(1, 'A'): 7.4998945327e-5, (2, 'A'): 2.2499683598e-5, (1, 'S'): 1.7355358832e-4, (2, 'S'): 5.2066076496e-5}
_XZ_G0X = {(1, 'A'): 0.1200, (2, 'A'): 0.1200, (1, 'S'): 0.6097, (2, 'S'): 0.8000}


def stub_providers(seed, dom, alpha=1.0, varpi=1e-6, xpsi=None):
    x = _XZ_G0X[(seed, dom)] if xpsi is None else xpsi
    s = _S1CAP[(seed, dom)]
    return dict(
        s1=Provider('s1', 'FLOAT', 'RIG-LIE §4 cap (s1 = cap iff a proved k3^Xi < K*; no proved k3^Xi)', scalar=(s, s)),
        xpsi=Provider('xpsi', 'FLOAT', "G0x's x^z at its s1 (RIG-LIE §4 table), standing for x^psi <= x^z", scalar=(x, x)),
        xpsiq=Provider('xpsiq', 'FLOAT', "G0x's x^z at its s1, standing for x^psi_q", scalar=(x, x)),
        alphaA=Provider('alphaA', 'FLOAT', 'stand-in constant %g (no estimate held)' % alpha, scalar=(alpha, alpha)),
        varpi=Provider('varpi', 'FLOAT', "stand-in constant %g for varpi' = 6 rho1'^2 + 36 rho2'^2 (Lambda_1, Lambda_2 not held)" % varpi,
                       scalar=(varpi, varpi)))


class Table:
    """per-cell proved bounds over a cover (supbb.py's npz): upper(bx, name) = max over the table cells meeting each query
    cell (closed boxes), +inf where none meets it"""
    def __init__(self, fn):
        z = np.load(fn)
        self.fn, self.bx = fn, z['boxes']
        self.names = [str(n) for n in z['names']]
        self.up_ = {n: z['up'][i] for i, n in enumerate(self.names)}
        self.h = str(z['h'])

    def upper(self, bx, names, chunk=256):
        T = self.bx
        out = {n: np.full(len(bx), np.inf) for n in names}
        for i0 in range(0, len(bx), chunk):
            q = bx[i0:i0 + chunk]
            m = np.ones((len(q), len(T)), bool)
            for ax in range(3):
                m &= (T[None, :, ax, 0] <= q[:, None, ax, 1]) & (T[None, :, ax, 1] >= q[:, None, ax, 0])
            hit = m.any(axis=1)
            for n in names:
                v = np.where(m, self.up_[n][None, :], -np.inf).max(axis=1)
                out[n][i0:i0 + chunk] = np.where(hit, v, np.inf)
        return out


def rup(x, k=4): return np.asarray(x, float) * (1 + k * UR) + 1e-300
def rdn(x, k=4): return np.maximum(np.asarray(x, float) * (1 - k * UR) - 1e-300, 0.0)


def ells(K, zp, rs, aA, kX, dgam, dg1, xp, s1, alpha, mu, rho):
    """(l_D^Theta, l_J^Theta, l_D^Pi, l_J^Pi) from upper bounds (each nondecreasing in every argument); rho = (n)^1/2 or its
    replacement k_Gam^u/K_sharp^u; aA the a_A in use"""
    sm = math.sqrt(mu)
    i1x = 1.0 / rdn(1.0 - xp, 1); i1s = 1.0 / rdn(1.0 - s1, 1)
    xPi = xp + s1 * (1 - xp)
    k1d = K * sm * zp + (sm * rs + alpha) * i1s                 # k1^r - k1^(D,r) >= 0
    c = SQ43_UP * rho
    lD = K * (1 + c * xp * i1x)
    lJ = sm * (K * zp + rs * i1s) + aA * i1s + c * xp * (k1d + 2) * i1x
    lDP = dg1 * c * xPi * K * i1x
    lJP = sm * (kX * zp + dgam * rs) + dg1 * aA + dg1 * c * (xPi * k1d + 2 * xp) * i1x
    return lD, lJ, lDP, lJP


def bracket_C1(I, mu, ells_):
    """R^-3 ((u1 + 6|D d_gam|)(mu^1/2 k2'^1/2 + varpi^1/2 k2j^1/2)^2 + u1^-1 min(b_o, b_Pi)) through entry_pi.integrand_C1 with
    v0 = 1 (the form's v0^6 multiplies outside); upper bounds in, upper bound out (64U covers the float chain)"""
    lD, lJ, lDP, lJP = ells_
    J = dict(I); J.update(v0=1.0, lgam=0.0, lD=lD, lJ=lJ, lDd=lDP, lJd=lJP)
    return rup(EPI.integrand_C1(J, mu), 64)


class EntryPi(EP.EntryP0):
    def __init__(self, bg, dom, face_grid, seed, mu_dec, sflat, prov, tab2, h='2e-4', su=None, log=print, **kw):
        self.prov, self.h, self._want_k = prov, h, False
        self.tab2 = tab2 if isinstance(tab2, Table) else Table(tab2)
        assert self.tab2.h == h, 'the lookup table was formed with h = %s' % self.tab2.h
        EP.EntryP0.__init__(self, bg, dom, face_grid, seed, mu_dec, sflat, log=log, **kw)
        T = time.time()
        bx = self.cover
        I = self.face_terms(bx)
        mu = self.mu_up
        xp, s1 = prov['xpsi'].up(), prov['s1'].up()
        al = prov['alphaA'].up(bx)
        e1 = ells(I['K'], I['zp'], I['rs'], rup(math.sqrt(43 / 2) * al, 2), I['kX'], I['dgam'], I['dg1'], xp, s1, al, mu, 1.0)
        e7 = ells(I['K'], I['zp'], I['rs'], rup(math.sqrt(301 / 2) * al, 2), I['kX'], I['dgam'], I['dg1'], xp, s1, al, mu, math.sqrt(7.0) * (1 + 2 * UR))
        # u1 := s_u ((k_dir + mu k2')/(mu k2'))^1/2: enclosure per cell, then a float scan of s_u (any s_u is valid)
        rat_up = rup((I['kdir'][0] + mu * I['k2p'][0]) / rdn(mu * I['k2p'][1]), 4)
        rat_lo = rdn((I['kdir'][1] + mu * (1 - 2 * UR) * I['k2p'][1]) / rup(mu * I['k2p'][0]), 4)
        def br(sv, ee):
            J = dict(iR3=I['iR3'], Ddg=I['Ddg'], dgam=I['dgam'], varpi=I['varpi'], kdir=I['kdir'][0], k2p=I['k2p'][0], k2j=I['k2j'],
                     u1=rup(sv * np.sqrt(rat_up), 2), u1inv=rup(1.0 / (sv * np.sqrt(rat_lo)), 2))
            return bracket_C1(J, mu, ee)
        if su is None:
            sc = {}
            for e_ in range(-6, 13):
                sv = 2.0 ** e_
                sc[sv] = float(np.max(np.log(np.maximum(br(sv, e7), 1e-300)) + 3 * np.log(np.maximum(self.Qcover['u0'][0], 1e-300)) * 0))
            su = min(sc, key=sc.get)
        self.su = su
        b1, b7 = br(su, e1), br(su, e7)
        self.b1, self.b7, self.Iface = b1, b7, I
        K, J = self.SEL.shape
        used = [int(c) for c in np.unique(self.SEL)]
        self.FT1 = np.full((len(self.cands), K, J), np.nan); self.FT7 = np.full((len(self.cands), K, J), np.nan)
        for c in used:
            v0sq = CS.form_v0w0(self.Qcover, *self.cands[c])[0]
            v6 = rup(v0sq * v0sq * v0sq, 3)
            self.FT1[c] = FC.FaceTable(bx, rup(v6 * b1, 2), self.slabs, self.bgrid).FT
            self.FT7[c] = FC.FaceTable(bx, rup(v6 * b7, 2), self.slabs, self.bgrid).FT
        bad = [n for n, p in prov.items() if p.status != 'PROVED']
        self.pstatus = 'PROVED' if not bad else 'FLOAT'
        self.status = ('%s: entry (1 - x^Pi_q)^-1 max(g1 C_S^(h,Pi), C_S^(f,Pi), C_1^Pi, k_rec^Pi); letter-free parts PROVED for the '
                       'stated choices (%s; u1 rule s_u = %g, u = u0(p), h = %s, lookup %s); providers: %s'
                       % (self.pstatus, self.status, su, h, self.tab2.fn,
                          ', '.join('%s %s (%s)' % (n, p.status, p.source) for n, p in prov.items())))
        log('Pi face tables (C_1^Pi n = 1 and Gamma at u0): %d cover cells, s_u = %g, %.0fs; status %s' % (len(bx), su, time.time() - T, self.pstatus))

    # ------------------------------------------------------------------ cells
    def face_terms(self, bx, batch=512):
        """upper bounds per cover cell of the letter-free ingredients of the C_1 integrand (lower for k2', k_dir as u1 needs)"""
        outs = []
        for b0 in range(0, len(bx), batch):
            outs.append(self._face_terms(bx[b0:b0 + batch]))
        R = {k: (tuple(np.concatenate([o[k][i] for o in outs]) for i in range(2)) if isinstance(outs[0][k], tuple)
                 else np.concatenate([o[k] for o in outs])) for k in outs[0]}
        L = self.tab2.upper(bx, ['zp', 'rsharp'])
        R['zp'], R['rs'] = L['zp'], L['rsharp']
        R['varpi'] = self.prov['varpi'].up(bx)
        return R

    def _face_terms(self, bx):
        try:
            F, (Ut, Vt, Xt) = C3.cell_jets_tmk_shared(self.bg, bx, 1)
            T2b = TG.cell_bounds(self.bg, bx, N=1, F=(F, (Ut, Vt, Xt)))
            I3 = lf3.item3(F, Xt, Ut)
            I4 = lf3.item4(I3, self._dummy(len(bx)), self.h, 1.0)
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
            U_ = lambda o: np.ravel(np.broadcast_to(np.asarray(o.upper(), float), (len(bx),)))
            L_ = lambda o: np.ravel(np.broadcast_to(np.asarray(o.lower(), float), (len(bx),)))
            bc = lambda a: np.ravel(np.broadcast_to(np.asarray(a, float), (len(bx),)))
            return dict(K=bc(I4['Krecr'][0]), kX=bc(I3['kX'][0]), dgam=bc(I3['dgam'][0]), dg1=bc(I3['dg1'][0]),
                        kdir=(bc(I3['kdir'][0]), bc(I3['kdir'][1])), Ddg=bc(T2b['Ddg'][0]), iR3=U_(S['iR3']),
                        k2p=(U_(k2p), L_(k2p)), k2j=np.maximum(U_(k0), U_(k2p)))
        except AssertionError:
            if len(bx) == 1:
                inf = np.array([np.inf])
                return dict(K=inf, kX=inf, dgam=inf, dg1=inf, kdir=(inf, np.array([0.0])), Ddg=inf, iR3=inf,
                            k2p=(inf, np.array([0.0])), k2j=inf)
            h_ = len(bx) // 2
            A, B = self._face_terms(bx[:h_]), self._face_terms(bx[h_:])
            return {k: (tuple(np.concatenate([a, b]) for a, b in zip(A[k], B[k])) if isinstance(A[k], tuple)
                        else np.concatenate([A[k], B[k]])) for k in A}

    @staticmethod
    def _dummy(n):
        z = np.zeros(n)
        return {k: (z, z) for k in ('DT', 'DDT', 'sumDK2', 'sumDDK2', 'Rcal', 'C1')}

    def _eval(self, bx, tier, soft=False):
        out = EP.EntryP0._eval(self, bx, tier, soft)
        if self._want_k and 'Krecr' not in out:
            out['Krecr'] = self._krecr(bx)
        return out

    def _krecr(self, bx):
        try:
            F, (Ut, Vt, Xt) = C3.cell_jets_tmk_shared(self.bg, bx, 0)
            I3 = lf3.item3(F, Xt, Ut)
            I4 = lf3.item4(I3, self._dummy(len(bx)), self.h, 'opt')
            return tuple(np.ravel(np.broadcast_to(np.asarray(a, float), (len(bx),))) for a in I4['Krecr'])
        except AssertionError:
            if len(bx) == 1:
                return (np.array([np.inf]), np.array([0.0]))
            h_ = len(bx) // 2
            A, B = self._krecr(bx[:h_]), self._krecr(bx[h_:])
            return (np.concatenate([A[0], B[0]]), np.concatenate([A[1], B[1]]))

    # ------------------------------------------------------------------ the entry
    def terms_upper(self, bx, tr):
        """per cell: upper bounds of C_S^(f,Pi), C_S^(h,Pi) (g1 included in 'CSh_g1'), C_1^Pi, C_1^(u0,Pi), k_rec^Pi, entry"""
        t1lo, t1hi, t2lo, t2hi = tr[:4]
        self._want_k = True
        Q = self.cellbounds(bx, soft=True)
        self._want_k = False
        P = self.tab2.upper(bx, ['z1u', 'z2u', 'rsharp'])
        n = len(bx)
        o = {k: np.zeros(n) for k in ('CSf', 'CSh', 'C1', 'C1G')}
        cache = {}
        for i in range(n):
            if Q['fail'][i]:
                for k in o: o[k][i] = np.inf
                continue
            for (k, j) in self._pieces(t1lo[i], t1hi[i], t2lo[i], t2hi[i]):
                c = int(self.SEL[k, j])
                if c not in cache:
                    cache[c] = CS.form_v0w0(Q, *self.cands[c])[1]
                w2 = cache[c][i]
                w4 = w2 ** 2 * (1 + 4 * U53); w6 = w2 ** 3 * (1 + 6 * U53)
                vals = (self.CE0f[1] * w4 * self.FTf[c, k, j], self.CE0h[1] * w4 * self.FTh[c, k, j],
                        self.CE0f[1] * w6 * self.FT1[c, k, j], self.CE0f[1] * w6 * self.FT7[c, k, j])
                for key, v in zip(('CSf', 'CSh', 'C1', 'C1G'), vals):
                    s = math.sqrt(v) * (1 + 4 * U53) if v >= 0 else np.inf
                    o[key][i] = max(o[key][i], s)
        mu = self.mu_up; sm = math.sqrt(mu) * (1 + 2 * UR)
        s1 = self.prov['s1'].up(); xq = self.prov['xpsiq'].up()
        i1s = 1.0 / rdn(1.0 - s1, 1)
        o['C1G'] = rup(Q['Krecr'][0] * o['C1G'], 2)
        o['krec'] = rup(o['C1G'] + P['z1u'] * sm * o['C1'] + P['z2u'] * mu * o['CSh'] + i1s * mu * P['rsharp'] * o['CSh'], 8)
        o['CSh_g1'] = rup(self.g1 * o['CSh'], 1)
        xPq = xq + s1 * (1 - xq)
        o['entry'] = rup(np.maximum.reduce([o['CSh_g1'], o['CSf'], o['C1'], o['krec']]) / rdn(1.0 - xPq, 2), 2)
        o['Krecr_p'] = Q['Krecr'][0]
        for k in ('z1u', 'z2u', 'rsharp'): o[k + '_p'] = P[k]
        return o

    def upper(self, bx, tr):
        return self.terms_upper(bx, tr)['entry']

    def cs_upper(self, bx, tr):
        """(C_S^(f,Pi), C_S^(h,Pi)) upper bounds per cell (for the Omega constants)"""
        o = self.terms_upper(bx, tr)
        return o['CSf'], o['CSh']

    def lower_point(self, pt, tl, th):
        """entry >= C_P^(0,Pi)(p)/(1 - x^Pi_q) >= builder A's lower bound of C_P^(0,Pi)/(1 - lower of x^Pi_q)"""
        xq = self.prov['xpsiq'].lo(); s1 = self.prov['s1'].lo()
        return EP.EntryP0.lower_point(self, pt, tl, th) / (1 - max(xq + s1 * (1 - xq), 0.0) * (1 - 2 * UR) + 2 * UR) * (1 - 4 * U53)


def selftest(seed=3, n=4000):
    """monotonicity of ells() and of the C_1 bracket in every enclosed ingredient (the property the upper bounds use)"""
    rng = np.random.default_rng(seed)
    keys = ['K', 'zp', 'rs', 'aA', 'kX', 'dgam', 'dg1', 'xp', 's1', 'alpha']
    def draw():
        d = {k: rng.uniform(0.1, 3, n) for k in keys}
        d['xp'] = rng.uniform(0, 0.9, n); d['s1'] = rng.uniform(0, 0.01, n)
        return d
    for rho in (1.0, math.sqrt(7)):
        I = draw()
        b = ells(I['K'], I['zp'], I['rs'], I['aA'], I['kX'], I['dgam'], I['dg1'], I['xp'], I['s1'], I['alpha'], 1e-5, rho)
        for k in keys:
            J = dict(I); J[k] = I[k] * rng.uniform(1, 1.05 if k in ('xp', 's1') else 2, n)
            b2 = ells(J['K'], J['zp'], J['rs'], J['aA'], J['kX'], J['dgam'], J['dg1'], J['xp'], J['s1'], J['alpha'], 1e-5, rho)
            for x, y in zip(b, b2):
                assert np.all(y >= x * (1 - 1e-14)), (k, rho)
        b3 = ells(I['K'], I['zp'], I['rs'], I['aA'], I['kX'], I['dgam'], I['dg1'], I['xp'], I['s1'], I['alpha'], 1e-5, rho * 1.3)
        assert all(np.all(y >= x * (1 - 1e-14)) for x, y in zip(b, b3))
    return 'ok: l_D^Theta, l_J^Theta, l_D^Pi, l_J^Pi nondecreasing in every ingredient (and in the count); ' + EPI.selftest()


if __name__ == '__main__':
    print(selftest())
