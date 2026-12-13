"""G0b: careful level-3 commutator data (computed).  For Z in Gamma = {T, E13, E14, E23, E24} (E12, E34 are Killing for
every metric of the class): pi^Z, nabla pi^Z, nabla^2 pi^Z exactly (jets in (u, v, x); phi-derivatives by phase shifts,
exact because the coordinate components of E and pi^E lie in span{cos, sin}phi1 (x) span{cos, sin}phi2), then
  Gamma' = 1/2 g^{-1}(nabla pi + nabla pi - nabla pi),  nabla Gamma',
  P1^Z : nabla Psi -> -g^{ab} Gamma'^r_{ab} nabla_r Psi - 2 g^{ab}(Gamma'^r_{a(mu} nabla_b Psi_{nu) r} x2)   (15 x 75)
  P0^Z : Psi -> -g^{ab}(nabla_a Gamma'^r_{b mu} Psi_{r nu} + (mu<->nu)) + 2 DRcal[pi^Z] Psi                  (15 x 15)
  their k-operator norms; the direction-resolved same-level coefficient
  c^Z = |X|^{-1}(|pi_{.0}| + |pi_{01}| + |pi_{11}|) + lambda_M^{-1/2}(|pi_{.J}| + |pi_{J1}| + sqrt(3)|pi_{11}|),
  and |L_Z pi^{Z'}| <= |Z| |nabla pi^{Z'}| + 2|nabla Z| |pi^{Z'}| for the second-commutator principal terms."""
import numpy as np
from jets import Jet
import geom as Gm, lemmaF as LF, killing as K

ETA = np.diag(Gm.ETA)


def E_comp_jets(name, X, p1, p2, N):
    """jets (in x) of the coordinate components (E^x, E^phi1, E^phi2) at phase (p1, p2)"""
    c1, s1, c2, s2 = np.cos(p1), np.sin(p1), np.cos(p2), np.sin(p2)
    trig = {'13': (c1 * c2, s1 * c2, -c1 * s2), '14': (c1 * s2, s1 * s2, c1 * c2),
            '23': (s1 * c2, -c1 * c2, -s1 * s2), '24': (s1 * s2, -c1 * s2, s1 * c2)}[name]
    r = (1 - X * X).sqrt(); ta = ((1 - X) / (1 + X)).sqrt(); ct = ((1 + X) / (1 - X)).sqrt()
    return [-2 * trig[0] * r, ta * trig[1], ct * trig[2]]


def pi_jets(gj, Zc, dZphi, N):
    """pi_{mu nu} jets (order N-1).  Zc: list of 5 component jets (None = 0) of Z (functions of (u, v, x));
    dZphi: dict i -> list of 5 component jets of d_{phi_i} Z (i = 3, 4), or None"""
    def g(a, b):
        return gj.get((min(a, b), max(a, b)))
    out = {}
    for m in range(5):
        for n in range(m, 5):
            acc = None
            gmn = g(m, n)
            if gmn is not None:
                for r in range(3):
                    if Zc[r] is not None:
                        t = gmn.d(r) * Zc[r].trunc(N - 1)
                        acc = t if acc is None else acc + t
            for (a, b) in ((m, n), (n, m)):        # g_{r b} d_a Z^r
                for r in range(5):
                    grb = g(r, b)
                    if grb is None:
                        continue
                    if a < 3:
                        if Zc[r] is None:
                            continue
                        dz = Zc[r].d(a)
                    else:
                        if dZphi is None or dZphi[a][r] is None:
                            continue
                        dz = dZphi[a][r].trunc(N - 1)
                    t = grb.trunc(N - 1) * dz
                    acc = t if acc is None else acc + t
            if acc is not None:
                out[(m, n)] = acc
    return out


def to_arrays(pj, npts, order):
    """pi jets -> P (npts,5,5), dP (npts,3,5,5), ddP (npts,3,3,5,5) in the (u, v, x) directions"""
    P = np.zeros((npts, 5, 5)); dP = np.zeros((npts, 3, 5, 5)); ddP = np.zeros((npts, 3, 3, 5, 5))
    for (m, n), J in pj.items():
        v0 = J.val.ravel(); P[:, m, n] = v0; P[:, n, m] = v0
        for a in range(3):
            e = [0, 0, 0]; e[a] = 1
            d = J.deriv_value(tuple(e)).ravel(); dP[:, a, m, n] = d; dP[:, a, n, m] = d
            if order >= 2:
                for b in range(3):
                    e2 = [0, 0, 0]; e2[a] += 1; e2[b] += 1
                    dd = J.deriv_value(tuple(e2)).ravel(); ddP[:, a, b, m, n] = dd; ddP[:, a, b, n, m] = dd
    return P, dP, ddP


def sym_action(Gp):
    """for a frame tensor Gp[R, A, M] (Gamma'^R_{A M}), the 15x15 matrices of Psi -> sum_R (G^R_{A M} Psi_{R N} + G^R_{A N} Psi_{M R})
    for each A; Gp shape (n, 5, 5, 5) -> (n, 5, 15, 15)"""
    EB = Gm._EB
    L = np.einsum('pRAM,kRN->pAkMN', Gp, EB) + np.einsum('pRAN,kMR->pAkMN', Gp, EB)
    return np.einsum('jMN,pAkMN->pAjk', EB, L)


def commutator_data_b(F, U, V, Xc, phases=((0.0, 0.0), (np.pi / 4, np.pi / 4)), chunk=2500):
    N = 3
    npts = U.size
    Kc = {k: F[k].trunc(N).c.reshape(F[k].trunc(N).c.shape[0], -1) for k in F}
    Uf, Xf = U.ravel(), Xc.ravel()
    out = {k: np.zeros(npts) for k in ('csn_E', 'cs_T', 'cs_E', 'P1_T', 'P1_E', 'P0_T', 'P0_E', 'dpi_T', 'dpi_E', 'pi_T', 'pi_E', 'lamM', 'nX')}
    nph = len(phases)
    h = np.pi / 2
    for s0 in range(0, npts, chunk):
        sl = slice(s0, min(npts, s0 + chunk)); n = sl.stop - sl.start
        Fc = {k: Jet(Kc[k][:, sl].copy(), N) for k in Kc}
        Xj = Jet.var(2, Xf[sl], N)
        gj, bj, E2Wj = Gm.metric_jets(Fc, Xj, N)
        cj = LF.c_jet(Uf[sl], N)
        D = Gm.deriv_arrays(gj, N, 2)
        G, dG, ddG = D[0], D[1], D[2]
        Gi, Gam, Rdn, dGam = Gm.riemann(G, dG, ddG)
        dGam5 = dGam
        E, nX = Gm.frame(G, cj.val.ravel(), bj.val.ravel(), E2Wj.val.ravel())
        Einv = np.einsum('R,pab,pRb->pRa', ETA, G, E)
        Rf = Gm.to_frame4(Rdn, E); Ricf = np.einsum('pCACB,C->pAB', Rf, ETA)
        PE = K.pi_E(G, dG, E, Xf[sl], 0.0, 0.0)
        vecs = np.stack([PE[k + '_vec'][:, 2:] for k in ('12', '34', '13', '14', '23', '24')], 1)
        lamM = np.linalg.eigvalsh(np.einsum('pij,pik->pjk', vecs, vecs))[:, 0]
        out['lamM'][sl] = lamM; out['nX'][sl] = nX
        one = Jet.const(np.ones(n), N)
        fields = {'T': to_arrays(pi_jets(gj, [cj, one, cj * bj, None, None], None, N), n, 2)}
        for name in ('13', '14', '23', '24'):
            per_phase = []
            for (p1, p2) in phases:
                def pij(q1, q2):
                    Zc = [None, None] + E_comp_jets(name, Xj, q1, q2, N)
                    d3 = [None, None] + E_comp_jets(name, Xj, q1 + h, q2, N)
                    d4 = [None, None] + E_comp_jets(name, Xj, q1, q2 + h, N)
                    return to_arrays(pi_jets(gj, Zc, {3: d3, 4: d4}, N), n, 2)
                per_phase.append((pij(p1, p2), pij(p1 + h, p2), pij(p1, p2 + h), pij(p1 + h, p2 + h)))
            fields['E' + name] = per_phase

        def analyse(P, dP3, ddP33, dPphi, ddPmix, ddPphiphi):
            """P (n,5,5); dP full (n,5,5,5) assembled from coordinate and phi parts; returns frame quantities"""
            dP = np.zeros((n, 5, 5, 5)); dP[:, :3] = dP3
            if dPphi is not None:
                dP[:, 3], dP[:, 4] = dPphi
            ddP = np.zeros((n, 5, 5, 5, 5)); ddP[:, :3, :3] = ddP33
            if ddPmix is not None:
                for i in (3, 4):
                    ddP[:, :3, i] = ddPmix[i]; ddP[:, i, :3] = ddPmix[i]
                ddP[:, 3, 3], ddP[:, 4, 4], ddP[:, 3, 4] = ddPphiphi
                ddP[:, 4, 3] = ddP[:, 3, 4]
            N1 = dP - np.einsum('psam,psn->pamn', Gam, P) - np.einsum('psan,pms->pamn', Gam, P)
            dN1 = (ddP - np.einsum('pksam,psn->pkamn', dGam5, P) - np.einsum('psam,pksn->pkamn', Gam, dP)
                   - np.einsum('pksan,pms->pkamn', dGam5, P) - np.einsum('psan,pkms->pkamn', Gam, dP))
            N2 = (dN1 - np.einsum('pskl,psmn->pklmn', Gam, N1) - np.einsum('pskm,plsn->pklmn', Gam, N1)
                  - np.einsum('pskn,plms->pklmn', Gam, N1))
            Gp = 0.5 * np.einsum('prs,pasb->prab', Gi, N1 + np.einsum('pbsa->pasb', N1) - np.einsum('psab->pasb', N1))
            nGp = 0.5 * np.einsum('prs,pkasb->pkrab', Gi, N2 + np.einsum('pkbsa->pkasb', N2) - np.einsum('pksab->pkasb', N2))
            # frame components
            Pf = Gm.to_frame2(P, E)
            N1f = np.einsum('pamn,pAa,pMm,pNn->pAMN', N1, E, E, E)
            Gpf = np.einsum('pRr,prab,pAa,pBb->pRAB', Einv, Gp, E, E)
            nGpf = np.einsum('pKk,pRr,pkrab,pAa,pBb->pKRAB', E, Einv, nGp, E, E)
            # P1: blocks per derivative direction l: -(sum_A eta_A Gp^l_{AA}) I - 2 eta_l (Gp_l . )
            act = sym_action(Gpf)                                      # (n, A, 15, 15)
            trG = np.einsum('A,pRAA->pR', ETA, Gpf)
            blocks = -trG[:, :, None, None] * np.eye(15)[None, None] - 2 * ETA[None, :, None, None] * act
            BB = np.einsum('plij,plkj->pik', blocks, blocks)
            p1 = np.sqrt(np.maximum(np.linalg.eigvalsh(BB)[:, -1], 0))
            # P0: -sum_A eta_A ((nabla_A Gp)_A . ) + 2 DRcal
            # build Psi -> sum_A eta_A [ (nabla_A Gp)^R_{A M} Psi_{R N} + (M<->N) ]
            T0 = np.einsum('A,pARAM->pRM', ETA, nGpf)
            EB = Gm._EB
            L0 = -(np.einsum('pRM,kRN->pkMN', T0, EB) + np.einsum('pRN,kMR->pkMN', T0, EB))
            # DRcal[pi]: delta(Riem.Psi) - 1/2 (delta(Ric o Psi) + delta(Psi o Ric))
            dR = np.einsum('pNRBA->pRANB', nGpf) - np.einsum('pBRNA->pRANB', nGpf)    # (delta R)^R_{A N B}
            dRdn = np.einsum('M,pMANB->pMANB', ETA, dR)                                # lower R with eta
            PfU = Pf * ETA[None, :, None] * ETA[None, None, :]                          # pi^{AB}
            Rme = Rf * ETA[None, None, :, None, None] * ETA[None, None, None, None, :]
            t1 = np.einsum('pMR,R,pRANB,A,B,kAB->pkMN', Pf, ETA, Rf, ETA, ETA, EB)      # delta_{MR} R^R_{ANB} Psi^{AB}
            t2 = np.einsum('pMANB,A,B,kAB->pkMN', dRdn, ETA, ETA, EB)
            # -R_{MANB} (delta^{AC} Psi_C^B + Psi^A_D delta^{DB}),  Psi_C^B = Psi_{CD} eta^{DB}
            t3 = -np.einsum('pMANB,pAC,kCB,B->pkMN', Rf, PfU, EB, ETA)
            t3 = t3 - np.einsum('pMANB,A,kAD,pDB->pkMN', Rf, ETA, EB, PfU)
            dRic = np.einsum('pRRAM->pAM', nGpf) - np.einsum('pARRM->pAM', nGpf)
            # delta(Ric o Psi)_{MN} = -delta^{CA} Ric_{MA} Psi_{CN} + eta^{CA} dRic_{MA} Psi_{CN}
            r1 = -np.einsum('pCA,pMA,kCN->pkMN', PfU, Ricf, EB) + np.einsum('C,pMC,kCN->pkMN', ETA, dRic, EB)
            r2 = np.einsum('pkMN->pkNM', r1)
            Lr = t1 + t2 + t3 - 0.5 * (r1 + r2)
            L0 = L0 + 2 * Lr
            M0 = np.einsum('jMN,pkMN->pjk', EB, L0)
            p0 = np.linalg.norm(M0, ord=2, axis=(1, 2))
            # direction-resolved same-level coefficient
            col0 = np.sqrt(np.sum(Pf[:, :, 0] ** 2, axis=1)); colJ = np.sqrt(np.sum(Pf[:, :, 2:] ** 2, axis=(1, 2)))
            p01 = np.abs(Pf[:, 0, 1]); p11 = np.abs(Pf[:, 1, 1]); pJ1 = np.sqrt(np.sum(Pf[:, 2:, 1] ** 2, axis=1))
            cs = (col0 + p01 + p11) / nX + (colJ + pJ1 + np.sqrt(3) * p11) / np.sqrt(lamM)
            Pn = Pf.copy(); Pn[:, :2, 2:] = 0; Pn[:, 2:, :2] = 0          # orbit-leaf block removed (diagnostic only)
            c0n = np.sqrt(np.sum(Pn[:, :, 0] ** 2, axis=1)); cJn = np.sqrt(np.sum(Pn[:, :, 2:] ** 2, axis=(1, 2)))
            csn = (c0n + np.abs(Pn[:, 0, 1]) + p11) / nX + (cJn + np.sqrt(3) * p11) / np.sqrt(lamM)
            return dict(cs=cs, csn=csn, p1=p1, p0=p0, dpi=np.sqrt(np.sum(N1f ** 2, axis=(1, 2, 3))), pi=np.sqrt(np.sum(Pf ** 2, axis=(1, 2))))

        P, dP, ddP = fields['T']
        rT = analyse(P, dP, ddP, None, None, None)
        out['cs_T'][sl] = rT['cs']; out['P1_T'][sl] = rT['p1']; out['P0_T'][sl] = rT['p0']; out['dpi_T'][sl] = rT['dpi']; out['pi_T'][sl] = rT['pi']
        best = {k: np.zeros(n) for k in ('cs', 'csn', 'p1', 'p0', 'dpi', 'pi')}
        for ip in range(nph):
            acc = {k: np.zeros(n) for k in ('cs', 'csn', 'p1', 'p0', 'dpi', 'pi')}
            for name in ('13', '14', '23', '24'):
                base, s1, s2, s12 = fields['E' + name][ip]
                P, dP, ddP = base
                dPphi = (s1[0], s2[0])
                ddPmix = {3: s1[1], 4: s2[1]}
                ddPpp = (-base[0], -base[0], s12[0])
                r = analyse(P, dP, ddP, dPphi, ddPmix, ddPpp)
                for k in acc:
                    acc[k] += r[k] ** 2
            for k in acc:
                best[k] = np.maximum(best[k], np.sqrt(acc[k]))
        out['cs_E'][sl] = best['cs']; out['P1_E'][sl] = best['p1']; out['P0_E'][sl] = best['p0']; out['dpi_E'][sl] = best['dpi']
        out['pi_E'][sl] = best['pi']; out['csn_E'][sl] = best['csn']
    # totals (quadrature over Gamma)
    out['cs'] = np.sqrt(out['cs_T'] ** 2 + out['cs_E'] ** 2)
    out['csn'] = np.sqrt(out['cs_T'] ** 2 + out['csn_E'] ** 2)
    out['P1'] = np.sqrt(out['P1_T'] ** 2 + out['P1_E'] ** 2)
    out['P0'] = np.sqrt(out['P0_T'] ** 2 + out['P0_E'] ** 2)
    out['dpi'] = np.sqrt(out['dpi_T'] ** 2 + out['dpi_E'] ** 2)
    out['pitot'] = np.sqrt(out['pi_T'] ** 2 + out['pi_E'] ** 2)
    return out
