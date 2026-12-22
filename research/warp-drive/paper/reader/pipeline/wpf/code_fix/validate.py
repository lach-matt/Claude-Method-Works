"""WPF validation: the formulas of wpf.py fed by the FLOAT stub (the evaluator's own arrays at its nodes) against the
evaluator's own values of the same quantities, node by node, in the four cases; and the suprema (W).  For each quantity:
the ratio mine/evaluator at every node (mine = the upper end of the enclosure), its min / median / max, the number of
nodes where the evaluator's value lies outside my enclosure, and the attribution (in the report).

usage: validate.py SEED DOM [--json out.json]"""
import sys, json, math, time
import numpy as np
import wpf as F
from wprov import NodeStub, dump_paths, degen
from slabg import IV


def stat(mine, ev, contain=True):
    mine_hi = np.asarray(mine.hi, float) * np.ones_like(np.asarray(ev, float))
    mine_lo = np.asarray(mine.lo, float) * np.ones_like(np.asarray(ev, float))
    ev = np.asarray(ev, float) * np.ones_like(mine_hi)
    r = mine_hi / ev
    out = dict(n=int(r.size), min=float(r.min()), med=float(np.median(r)), max=float(r.max()),
               l10_max=float(np.log10(r.max())), l10_min=float(np.log10(r.min())))
    if contain:
        out['outside'] = int(np.sum((ev < mine_lo) | (ev > mine_hi)))
        out['relw'] = float(np.max((mine_hi - mine_lo) / np.maximum(np.abs(mine_hi), 1e-300)))
    return out


def run(seed, dom, which=0):
    T = time.process_time()
    paths = dump_paths(seed, dom)
    st = NodeStub(paths[which])
    z = st.z; R = {}
    mu, x, N = st.mu, st.x, st.N
    raw, iv = st.raw, st.iv
    R['case'] = [seed, dom]; R['dump'] = paths[which].split('/')[-1]; R['mu'] = mu; R['x'] = x; R['n_nodes'] = st.n
    # ---------------- F3
    R['F3_varpip'] = stat(F.varpip(mu, iv('w_Lk1'), iv('w_Lk2')), raw('w_wpr'))
    if 'sg_w1' in st.sg:
        R['F3_varpi1'] = stat(F.varpi1(mu, iv('w_Lk1'), iv('w_Lk2')), st.sg['sg_w1'])
    # ---------------- F4
    A = [[F.degen(a) if False else a for a in row] for row in st.A()]
    Aiv = [[F.I(a) for a in row] for row in A]
    al_plain = F.alpha(N - 1, mu, Aiv)
    R['F4_alpha_plain'] = stat(al_plain, raw('w_ALMmu'))
    aC_text = st.aC()
    al_aleph = F.alpha_aleph(N - 1, mu, aC_text, Aiv)
    # the evaluator's aleph: (K1M[N-1] - KSK(1 + mu^1/2 DZP) - mu^1/2 RS)/FA (levelM_dz 896 with alphk)
    KSK, DZP, RS, FA = raw('w_KSK'), raw('w_DZP'), raw('w_RS'), raw('w_FA')
    sm = math.sqrt(mu)
    alk_ev = (raw('w_K1Mmu%d' % (N - 1)) - KSK * (1 + sm * DZP) - sm * RS) / FA
    R['F4_alpha_aleph_text_aC0'] = stat(al_aleph, alk_ev, contain=False)
    # the evaluator's reading includes |C| = 0 with nu^1/2 al[0][0]/sqrt7; with that row the formula is the evaluator's
    aC_ev = [A[0][0] / math.sqrt(7.0)] + aC_text[1:]
    best = None
    for i in range(N):
        s = F.ipow(mu, 0.5) * F.I(aC_ev[i])
        for jj in range(i):
            s = s + F.ipow(mu, (i + 1 - jj) / 2) * Aiv[i][jj]
        best = s if best is None else best.max(s)
    R['F4_alpha_aleph_evaluator_row0'] = stat(F.SQ2 * best, alk_ev)
    R['F4_alpha_aleph_M'] = stat(F.alpha_aleph_M(N - 1, mu, st.M(), Aiv), alk_ev, contain=False)
    # the families (eq:tl5-hfaleph-family) against aAf (levelM_dz 903-920, SL_SCH = 2)
    M = st.M()
    for nm, (L, r, mp, ev_k, jfam) in dict(B1=(N - 1, 43.0, 12 + (N - 3), 'w_aAf1', N - 1), W7=(N - 1, 301.0, 12 + 7, 'w_aAf7', N - 1),
                                            V2=(2, 49.0, 14, 'w_aAf49', 2)).items():
        a_text = F.family_aleph(mu, M, L, mp, r, Aiv, alpha_jmu_aleph=F.alpha_aleph(jfam, mu, aC_text, Aiv))
        R['F4_aA_%s_text' % nm] = stat(a_text, raw(ev_k), contain=False)
    # ---------------- F5
    h = st.scal('w_HMAX')
    R['F5_ksharp'] = stat(F.ksharp(h), st.scal('w_KS'))
    R['F5_ktr2'] = stat(F.ktr2(h), st.scal('w_KT2R'))
    Krr = F.Krec_r(h, iv('w_nX'), iv('w_lamM'))
    R['F5_Krec_r'] = stat(Krr, raw('w_KRR'))
    rsh = raw('w_Rc') * 2 + raw('w_exC1')
    R['F5_rsharp_vs_RS_FH'] = stat(degen(rsh), RS / raw('w_FH'))
    ks = F.ksharp(h)
    k1p = F.k1_p(mu, ks, iv('w_Krec'), iv('w_DZP'), F.I(rsh), h, F.I(alk_ev))
    R['F5_k1p_mu_N-1'] = stat(k1p, raw('w_K1Mmu%d' % (N - 1)))
    # the same with the TEXT's alpha^aleph (a_0 = 0) from the stub's couplings: no quantity derived from K1M enters
    R['F5_k1p_mu_N-1_textalpha'] = stat(F.k1_p(mu, ks, iv('w_Krec'), iv('w_DZP'), degen(rsh), h, al_aleph), raw('w_K1Mmu%d' % (N - 1)))
    R['F4_alpha_aleph_text_vs_evrow0_formula'] = stat(al_aleph, (F.SQ2 * best).hi, contain=False)
    k1r = F.k1_r(mu, F.I(raw('w_KRR')), iv('w_DZP'), F.I(rsh), h, F.I(alk_ev))
    kp_ev = raw('w_K1Mmu%d' % (N - 1)) - KSK * (1 + sm * DZP) + raw('w_KRR') * (1 + sm * DZP)
    R['F5_k1r_mu_N-1'] = stat(k1r, kp_ev)
    # k1 at nu = mu^theta (K1M[nu]) and the s-form k1^(j,mu) (no evaluator counterpart at ZON; reported as values)
    if 'w_K1Mnu%d' % (N - 1) in z:
        nu = float(z['k_nu'])
        best = None
        for i in range(N):
            s = F.ipow(nu, 0.5) * F.I(aC_ev[i])
            for jj in range(i):
                s = s + F.ipow(nu, (i + 1 - jj) / 2) * Aiv[i][jj]
            best = s if best is None else best.max(s)
        R['F5_k1p_nu_N-1'] = stat(F.k1_p(nu, ks, iv('w_Krec'), iv('w_DZP'), F.I(rsh), h, F.SQ2 * best), raw('w_K1Mnu%d' % (N - 1)))
    # ---------------- F6
    xpsi = x * st.scal('w_R22')
    for n in (1, 7):
        aAW = raw('w_aAf%d' % n)
        lD, lJ = F.ell_Theta(n, mu, F.I(raw('w_KRR')), iv('w_DZP'), F.I(rsh), h, F.I(aAW), xpsi, F.I(kp_ev))
        R['F6_lD_Theta_n%d' % n] = stat(lD, raw('w_lD%d' % n))
        R['F6_lJ_Theta_n%d' % n] = stat(lJ, raw('w_lJ%d' % n))
        if 'w_sdYb%d' % n in z:
            lDP, lJP = F.ell_Pi(n, mu, F.I(raw('w_KRR')), iv('w_DZP'), F.I(rsh), h, F.I(aAW), xpsi, F.I(kp_ev),
                                iv('w_SD_LZ'), iv('w_dgam'), iv('w_SD_G1'))
            s2p = np.sqrt(raw('w_k2p_')); s2j = np.sqrt(raw('w_kmu_')); w2 = np.sqrt(2 * raw('w_wpr'))
            R['F6_lD_Pi_n%d' % n] = stat(lDP, raw('w_sdYb%d' % n) / s2p, contain=False)
            R['F6_lJdprime_Pi_n%d' % n] = stat(lJP + F.I(raw('w_dgam') * w2), raw('w_sdYc%d' % n) / s2j, contain=False)
    if 'sg_l2pt' in st.sg:
        lD, lJ, _, _ = F.ell_Omega(49, mu, F.I(KSK), iv('w_DZP'), F.I(rsh), h, iv('w_aAf49'), xpsi, iv('w_K1Mmu2'))
        R['F6_l_Omega_V2'] = stat(lD + lJ, st.sg['sg_l2pt'])
    # ---------------- F7: the C_1 integrand (route B, the evaluator's u1, k_dir, k2', k2^j)
    for n in (1, 7):
        if 'w_gNEW%d' % n not in z or 'w_sdYb%d' % n not in z:
            continue
        lD, lJ = raw('w_lD%d' % n), raw('w_lJ%d' % n)
        s2p = np.sqrt(raw('w_k2p_')); s2j = np.sqrt(raw('w_kmu_')); w2 = np.sqrt(2 * raw('w_wpr'))
        lDd = raw('w_sdYb%d' % n) / s2p
        lJd = raw('w_sdYc%d' % n) / s2j - raw('w_dgam') * w2               # the evaluator's l_J^d (its l_J^(d') less |d_gam|(2w')^1/2)
        kdir = st.scal('w_SD_LEAD') * raw('w_SD_KDIR')
        br, bo, bP = F.c1_bracket(mu, F.I(raw('w_R') ** -3.0), iv('w_u1n'), iv('w_Ddg'), 0.0, iv('w_k2p_'), iv('w_kmu_'),
                                  iv('w_wpr'), iv('w_dgam'), F.I(kdir), F.I(lD), F.I(lJ), F.I(lDd), F.I(lJd))
        R['F7_bracket_n%d' % n] = stat(br, raw('w_gNEW%d' % n), contain=False)
        R['F7_bPi_le_bo_frac_n%d' % n] = float(np.mean(bP.hi <= bo.hi))
    # ---------------- F8: k_rec through the evaluator's u-grid split (r18) and its face constants
    if 'r18_obj' in z:
        C1u = raw('r18_K') * raw('r18_G')
        kr = F.krec_r(F.I(C1u), iv('r18_z1'), iv('r18_z2'), iv('r18_C1v'), iv('r18_CSh'), F.I(rsh), h, mu)
        R['F8_krec_vs_r18obj'] = stat(kr, raw('r18_obj'))
        R['F8_krec_vs_xkrec'] = stat(kr, raw('x_krec'))
        R['F8_upsilon'] = dict(med=float(np.median(raw('r18_ups'))), min=float(raw('r18_ups').min()), max=float(raw('r18_ups').max()))
    # ---------------- F9: entry and W at the nodes
    xq = 1.0 - 1.0 / st.scal('x_fx')
    ent = F.entry(iv('x_CP0v'), iv('x_C1'), iv('x_krec'), xq)
    R['F9_entry'] = stat(ent, raw('x_CP'))
    R['F9_x_psi_q'] = xq; R['F9_x_psi'] = xpsi; R['s1_stub'] = h
    lef = np.asarray(z['w_lef'], float)
    nu_, nv_ = lef.shape[:2]
    lW = (np.log(ent.hi).reshape(nu_, nv_, -1) - (N / 2) * math.log(mu) + lef).max()
    R['F9_logW_nodes'] = dict(mine=float(lW), evaluator=float(z['w_LSUP']), diff=float(lW - float(z['w_LSUP'])),
                              log10W=float(lW / math.log(10)))
    lead = np.argmax(np.array([raw('x_CP0v'), raw('x_C1'), raw('x_krec')]), axis=0)
    i_ = int(np.argmax(np.log(raw('x_CP')).reshape(nu_, nv_, -1) + lef))
    R['F9_lead_frac'] = [float(np.mean(lead == k)) for k in range(3)]
    R['F9_lead_at_W'] = ['CP0', 'C1', 'krec'][int(lead[i_])]
    R['F9_terms_at_W'] = dict(CP0=float(raw('x_CP0v')[i_]), C1=float(raw('x_C1')[i_]), krec=float(raw('x_krec')[i_]))
    # ---------------- G6 (with F5): a_o, a_i in the form the closing uses, against the evaluator's (SLAB-G's dump arrays)
    sg = st.sg
    if 'e_ao' in sg and 'r_f0' in sg:
        fl = lambda k: np.broadcast_to(np.asarray(sg[k], float).ravel(), (st.n,))
        CPx = raw('x_CP')
        Kal = fl('e_aoP') / fl('r_f2o')                                   # the evaluator's K^aleph (WP-G's P4), read back
        ao, ai = F.a_oi_aleph(degen(fl('r_f0')), degen(fl('r_f1')), degen(fl('r_f2o')), degen(fl('r_f2i')), degen(CPx), degen(Kal))
        R['G6_ao'] = stat(ao, fl('e_ao')); R['G6_ai'] = stat(ai, fl('e_ai'))
        R['G6_aoL_vs_f0_entry'] = stat(degen(fl('r_f0')) * degen(CPx), fl('e_aoL'))   # the C_P^v in a_o is the entry of F9
        R['G6_K_same_in_ai'] = stat(degen(fl('e_aiP') / fl('r_f2i')), Kal, contain=False)
        # f_0, f_1 are not checked: kap0 and ||C_(.0)|| are not in the dump (g_KAP is the tilt kappa = 0.01, not kap0)
        zlb, c, O2 = [fl(k) for k in ('g_zlb', 'g_c', 'g_O2')]
        f2_, f2o, f2i = F.f2_conv(degen(np.sqrt(O2)), degen(zlb), degen(c))
        # >= 1: the evaluator's n rule (lem:tl5-hfj-conv, G0V_NW) only lowers; its log prints log10(fo/f2o) quantiles, whose ends
        # are minus the ends of this ratio when f2o is the split of lem:tl5-hfv-conv (the check of f2_conv)
        R['G6_f2o_text_over_ev'] = stat(f2o, fl('r_f2o'), contain=False)
        R['G6_f2i_text_over_ev'] = stat(f2i, fl('r_f2i'), contain=False)
        R['G6_f2o_le_f2'] = bool(np.all(f2o.lo <= f2_.hi)); R['G6_f2i_le_f2'] = bool(np.all(f2i.lo <= f2_.hi))
    R['cpu_s'] = time.process_time() - T
    return R


if __name__ == '__main__':
    seed, dom = int(sys.argv[1]), sys.argv[2]
    R = run(seed, dom)
    print(json.dumps(R, indent=1))
    if '--json' in sys.argv:
        json.dump(R, open(sys.argv[sys.argv.index('--json') + 1], 'w'), indent=1)
