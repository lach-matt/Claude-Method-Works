"""W-L2 selftests of the new constructions and of three switches R-W-DEC found untested, each with a negative control
(a deliberately wrong variant that the same check must catch).  All on the base cover of W-DEC's lowest W (COVER, O2
'cov', ZETA0 t = 1e-6, YF 1e-6, ZETA1 ev_lJ) with SEL1 'own' over PORT-B's 169 forms (CANDS 'pb', to keep it cheap).
  ident     FAM1 'L' with LG1 '0' and JF 1 against SEL1 'own' (FAM1 'off'): the selection, the tables and every terms2
            output on 512 + 1,500 query cells equal bit for bit; control: the same comparison with JF 2 must differ.
  fam1      FAM1 'L' (LG1 '1,4,16', JF 4): (i) on every fine piece a query cell reads, the table value max(TOP, DEEP qf)
            dominates the direct cell bound max over the cells C of the slab with t2lo(C) <= b'_i of
            g_L(C) exp(-L max(0, lo - t2hi(C))), lo = max(t2lo of the query cell, b'_(i-1)), computed cell by cell in
            floats; (ii) terms2's C1L2 and C1GL2 dominate sqrt(C_E0 w0^6 direct) over the same pieces; (iii) the L
            brackets are >= the L = 0 ones; controls: DEEP decayed to b'_i instead of b'_(i-1), the decay read at t2lo
            instead of t2hi, DEEP dropped -- each must be beaten by the direct bound somewhere; and the direct bound taken
            terms2 with DEEP over-decayed by one fine step must fall below the direct bound somewhere.
  zeta1     the ZETA1 scaling on cover cells: the cell's (u1, 1/u1) upper bounds dominate zeta1(q) u1_PB(q) and its
            inverse at random points q of the cell (u1_PB(q) from the point's own enclosures); control: zeta1's range
            swapped on the cell must be beaten at some point.
  covq      O2 'covq' on query cells: krec and the entry of a cell dominate those of points inside it, each point with its
            own order-2 enclosures; control: the cell's z1u, z2u, r_sharp set to 0 must be beaten at some point; and the
            wiring: krec rebuilt from min(table, wdo2cov.evaluate) equals terms2's bit for bit ('wired').
  leaf      LEAF 'rc7cr': s1, x^psi, x^psi_q are the leaf's; the first-order brackets equal those formed by hand from
            entry_pi2.ells at the leaf's s1 and x R22; krec on query cells equals the formula at the leaf's s1;
            controls: the WP-F leaf's brackets and its s1 in the formula must differ.
usage: wdself4.py [names...]"""
import os, sys, json, time, math
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE); sys.path.insert(0, os.path.join(HERE, 'pb'))
import numpy as np
import wpfrun as WR
import wdproved as WP
import face as FC
S_ = '/tmp/claude-0/-home-user-Claude-Method-Works/36602a96-aefb-52fa-89f4-29a4ab038dc7/scratchpad'   # W-L2: the records the leaves are read from
import cs3

SW0 = dict(COVER='o2cov_s1_A_base.npz', O2='cov', ZETA0='zeta0_t1e-06.npz', YF='1e-06', ZETA1='zeta1_ev_lJ.npz', SEL1='own')
CACHE = os.path.join(WR.OUT, 'build_s1_A_zeta0_t1e-06_yf1e-06_cvbase.pkl')
_ENV = {}


def env():
    if _ENV:
        return _ENV
    st = WR.NodeStub(WR.dump_paths(1, 'A')[0])
    os.chdir(WR.PB); WR.TK.set_order(3)
    bg = WR.CL.Background(1); dom = WR.FC.Domain('A')
    cs = WR.ChartStub(st)
    ro = WR.PH.PLRate(st.sg['g_uu'], st.sg['g_a_o'], -10.0); ri = WR.PH.PLRate(st.sg['g_vv'], st.sg['g_a_i'], 0.5)
    wt = WR.PH.Weight(ro, ri, dom.ustar, 3.5)
    _ENV.update(st=st, bg=bg, dom=dom, cs=cs, wt=wt)
    return _ENV


def load(sw, quiet=True):
    e = env()
    prov, _ = WR.aleph_providers(e['st'], e['cs'])
    sw = dict(WP.DEF, **sw)
    return WP.build(e['bg'], e['dom'], 1, 'A', '1e-05', prov, e['wt'], sw, (lambda s: None) if quiet else print, cache=CACHE, st=e['st'])


def qboxes(dom, rng, n=1500):
    """the 512 level-0 query cells and n random sub-cells of them at depths 1-6 that may meet D^kappa"""
    t0, t1 = dom.t_range()
    B = FC.grid_boxes(t0, t1, 8, 8, 8)
    may, _ = dom.flags(B); B = B[may]
    out = [B]
    pick = B[rng.integers(0, len(B), n)]
    d = rng.integers(1, 7, n)
    w = (pick[:, :, 1] - pick[:, :, 0]) / (2.0 ** d)[:, None]
    lo = pick[:, :, 0] + np.floor(rng.uniform(0, 1, (n, 3)) * (2.0 ** d)[:, None]) * w
    S = np.stack([lo, lo + w], axis=2)
    may, _ = dom.flags(S)
    out.append(S[may])
    return np.concatenate(out)


def t_ident(seed=1):
    rng = np.random.default_rng(seed)
    e = env()
    QB = qboxes(e['dom'], rng)
    Ea = load(SW0)
    oa, _ = Ea.terms2(QB)
    sel_a = Ea.SEL1.copy(); T7a = {c: Ea.T3['FT7L2'][c].copy() for c in np.unique(sel_a)}
    del Ea
    Eb = load(dict(SW0, FAM1='L', LG1='0', JF=1))
    ob, _ = Eb.terms2(QB)
    r = dict(qcells=int(len(QB)))
    r['SEL1F_equals_SEL1'] = bool(np.array_equal(Eb.SEL1F, sel_a)) and bool(np.all(Eb.LF == 0))
    r['TOP7_equals_FT7L2'] = bool(all(np.array_equal(Eb.F1T['TOP7'][sel_a == c], T7a[c][sel_a == c]) for c in T7a))
    keys = sorted(oa)
    r['terms2_equal'] = {k: bool(np.array_equal(oa[k], ob[k])) for k in keys}
    # control: JF 2 (finer thresholds) must change some value
    Eb.sw = dict(Eb.sw, JF=2); Eb._fam1(lambda s: None, select=True)
    oc, _ = Eb.terms2(QB)
    r['control_JF2_cells_changed'] = int(np.sum(oc['C1GL2'] != oa['C1GL2']))
    r['control_JF2_never_above'] = bool(np.all(oc['C1GL2'] <= oa['C1GL2'] * (1 + 1e-12)))
    r['ok'] = bool(r['SEL1F_equals_SEL1'] and r['TOP7_equals_FT7L2'] and all(r['terms2_equal'].values())
                   and r['control_JF2_cells_changed'] > 0)
    del Eb
    return r


def _direct(E, g, L, k, i, lo, TR):
    """max over the cover cells meeting slab k with t2lo <= b'_i of g exp(-L max(0, lo - t2hi)), floats"""
    A = E.slabs; bf = E.bf
    t1lo, t1hi, t2lo, t2hi = TR
    m = (t1hi >= A[k]) & (t1lo <= A[k + 1]) & (t2lo <= bf[i])
    if not m.any():
        return 0.0
    return float(np.max(g[m] * np.exp(-L * np.maximum(0.0, lo - t2hi[m]))))


def t_fam1(seed=2, nq=60):
    rng = np.random.default_rng(seed)
    e = env(); dom = e['dom']
    E = load(dict(SW0, FAM1='L', LG1='1,4,16', JF=4))
    Ls = E.LGv
    QB = qboxes(dom, rng, n=400)
    QB = QB[rng.choice(len(QB), nq, replace=False)]
    o, tr = E.terms2(QB)
    Q = E.cellbounds(QB, soft=True)
    TR = FC.tau_ranges(E.cover)[:4]
    t1lo, t1hi, t2lo, t2hi = TR
    gcache = {}
    def gvals(c, li):
        if (c, li) not in gcache:
            v0sq = cs3.form_v0w0(E.Qcover, *E.cands[c])[0]
            v6 = WP.rup(v0sq * v0sq * v0sq, 3)
            b1, b7 = E._bracketsL(Ls[li])
            gcache[(c, li)] = (WP.rup(v6 * b1, 2), WP.rup(v6 * b7, 2))
        return gcache[(c, li)]
    K = E.SEL.shape[0]; NI = len(E.bf); bf = E.bf
    viol = 0; pieces = 0; ctrl = dict(deep_at_bi=0, decay_at_t2lo=0, no_deep=0); dom_viol = 0; ctrl_extra = 0
    deepdom = 0
    bestv = {1: np.zeros(len(QB)), 7: np.zeros(len(QB))}
    TT = E.F1T
    for q in range(len(QB)):
        if Q['fail'][q]:
            continue
        a, b_, lo_q, hi_q = tr[0][q], tr[1][q], tr[2][q], tr[3][q]
        k0 = int(np.clip(np.searchsorted(E.slabs, a, side='right') - 1, 0, K - 1))
        k1 = int(np.clip(np.searchsorted(E.slabs, min(b_, dom.US_HI), side='left') - 1, 0, K - 1))
        i0 = int(np.clip(np.searchsorted(bf, lo_q, side='left'), 0, NI - 1))
        i1 = int(np.clip(np.searchsorted(bf, min(hi_q, dom.VSTAR), side='left'), 0, NI - 1))
        best = {1: 0.0, 7: 0.0}; best_x = {1: 0.0, 7: 0.0}
        for ii in range(i0, i1 + 1):
            for k in range(k0, k1 + 1):
                c = int(E.SEL1F[k, ii]); li = int(E.LF[k, ii]); L = float(Ls[li])
                lo = max(lo_q, bf[ii - 1]) if ii > 0 else lo_q
                w6 = float(cs3.form_v0w0(Q, *E.cands[c])[1][q]) ** 3
                for n_, gi, tk, dk in ((1, 0, 'TOP1', 'DEEP1'), (7, 1, 'TOP7', 'DEEP7')):
                    g = gvals(c, li)[gi]
                    D = _direct(E, g, L, k, ii, lo, TR)
                    pieces += 1
                    top = TT[tk][k, ii]; dv = TT[dk][k, ii]
                    qf = 1.0
                    if L > 0 and ii > 0 and lo_q > bf[ii - 1]:
                        qf = math.exp(-L * (lo_q - bf[ii - 1]))
                    val = max(top, dv * qf)
                    viol += val < D * (1 - 1e-13)
                    deepdom += dv * qf > top
                    best[n_] = max(best[n_], math.sqrt(E.CE0f[1] * w6 * D))
                    if L > 0 and ii > 0:
                        # controls: DEEP decayed to b'_i; the decay read at t2lo; DEEP dropped
                        m = (t1hi >= E.slabs[k]) & (t1lo <= E.slabs[k + 1])
                        md = m & (t2hi < bf[ii - 1])
                        d_bi = float(np.max(g[md] * np.exp(-L * (bf[ii] - t2hi[md])))) if md.any() else 0.0
                        ctrl['deep_at_bi'] += max(top, d_bi * qf) < D * (1 - 1e-9)
                        md2 = m & (t2lo < bf[ii - 1]) & (t2hi >= bf[ii - 1])
                        Dl = float(np.max(g[m & (t2lo <= bf[ii])] * np.exp(-L * np.maximum(0.0, lo - t2lo[m & (t2lo <= bf[ii])]))))
                        ctrl['decay_at_t2lo'] += Dl < D * (1 - 1e-9)
                        ctrl['no_deep'] += top < D * (1 - 1e-9)
        dom_viol += (o['C1L2'][q] < best[1] * (1 - 1e-12)) + (o['C1GL2'][q] < best[7] * (1 - 1e-12))
        bestv[1][q] = best[1]; bestv[7][q] = best[7]
    # control through terms2 itself: DEEP over-decayed by one fine step (as if decayed to b'_i) must fall below the direct
    # bound at some query cell
    dstep = bf[1] - bf[0]
    save = dict(TT)
    Lk = np.asarray(Ls)[E.LF]
    E.F1T = dict(TT, DEEP1=TT['DEEP1'] * np.exp(-Lk * dstep), DEEP7=TT['DEEP7'] * np.exp(-Lk * dstep))
    ox, _ = E.terms2(QB)
    E.F1T = save
    ctrl_extra = int(np.sum(ox['C1GL2'] < bestv[7] * (1 - 1e-12)) + np.sum(ox['C1L2'] < bestv[1] * (1 - 1e-12)))
    b0 = E._bracketsL(0.0); b4 = E._bracketsL(4.0)
    r = dict(qcells=int(len(QB)), pieces=int(pieces), table_below_direct=int(viol), deep_sets_value=int(deepdom),
             terms2_below_direct=int(dom_viol), L_brackets_ge_L0=bool(np.all(b4[0] >= b0[0]) and np.all(b4[1] >= b0[1])),
             L4_bracket_rise_median=float(np.median(b4[1] / b0[1] - 1)),
             control_deep_at_bi=int(ctrl['deep_at_bi']), control_decay_at_t2lo=int(ctrl['decay_at_t2lo']),
             control_no_deep=int(ctrl['no_deep']), control_terms2_overdecay=int(ctrl_extra),
             L_shares={'%g' % L: float(np.mean(E.LF == li)) for li, L in enumerate(Ls)})
    r['ok'] = bool(viol == 0 and dom_viol == 0 and r['L_brackets_ge_L0'] and ctrl['deep_at_bi'] > 0 and ctrl['no_deep'] > 0
                   and ctrl['decay_at_t2lo'] > 0 and ctrl_extra > 0)
    del E
    return r


def t_zeta1(seed=3, n=300, m=6):
    rng = np.random.default_rng(seed)
    E = load(SW0)
    I = E.Iface
    idx = rng.choice(len(E.cover), n, replace=False)
    bx = E.cover[idx]
    Ic = {k: (tuple(a[idx] for a in v) if isinstance(v, tuple) else (v[idx] if isinstance(v, np.ndarray) and len(v) == len(E.cover) else v))
          for k, v in I.items() if k != '_bx'}
    Ic['_bx'] = bx
    E._z1c = None
    u1c, u1ic = E._u1(Ic, Ic['kdirL'], E.su2)
    zl, zh = E.zeta1.range_boxes(bx)
    pb_u1, pb_u1i = WR.EntryAleph._u1(E, Ic, Ic['kdirL'], E.su2)
    sw_u1, sw_u1i = WP.rup(pb_u1 * zl, 2), WP.rup(pb_u1i / zh, 2)        # control: the range swapped
    a = rng.uniform(size=(n, m, 3))
    P = (bx[:, None, :, 0] + a * (bx[:, None, :, 1] - bx[:, None, :, 0])).reshape(-1, 3)
    pts = np.stack([P, P], axis=2)
    Ip = E.face_terms(pts)
    E._z1c = None
    pu, pui = WR.EntryAleph._u1(E, Ip, Ip['kdirL'], E.su2)
    umid = np.sqrt(pu / pui)                                             # u1_PB(q) to a few ulp
    tr = FC.tau_ranges(pts)
    zq = E.zeta1(np.asarray(tr[5], float), np.asarray(tr[7], float), P[:, 2])
    tu = (zq * umid).reshape(n, m); ti = (1.0 / (zq * umid)).reshape(n, m)
    v1 = int(np.sum(u1c[:, None] < tu * (1 - 1e-12))); v2 = int(np.sum(u1ic[:, None] < ti * (1 - 1e-12)))
    c1 = int(np.sum(sw_u1[:, None] < tu * (1 - 1e-12))); c2 = int(np.sum(sw_u1i[:, None] < ti * (1 - 1e-12)))
    r = dict(cells=n, points=int(n * m), u1_violations=v1, u1inv_violations=v2, control_swapped_u1=c1, control_swapped_u1inv=c2,
             zeta_q_range=[float(zq.min()), float(zq.max())])
    r['ok'] = bool(v1 == 0 and v2 == 0 and (c1 + c2) > 0)
    del E
    return r


def t_covq(seed=4, ncell=10, m=4):
    import wdo2cov
    rng = np.random.default_rng(seed)
    E = load(SW0)
    E.sw = dict(E.sw, O2='covq')
    dom = env()['dom']
    # small query cells across D^kappa near u* (where the order-2 enclosures are finite)
    t0, t1 = dom.t_range()
    B = FC.grid_boxes(t0, t1, 64, 32, 8)
    may, sure = dom.flags(B)
    trB = FC.tau_ranges(B)
    cand = np.nonzero(sure & (trB[1] >= dom.US_HI - 0.1))[0]
    bx = B[rng.choice(cand, ncell, replace=False)]
    oc, _ = E.terms2(bx)
    P0 = E.tab2.upper(bx, ['z1u', 'z2u', 'rsharp'])
    ev = wdo2cov.evaluate(E.bg, bx)
    # R-W-L2 n5: a line here compared np.minimum(P0[k], ev[k]) with itself (always true, never reported); removed.
    # The wiring is checked by 'wired' below: krec rebuilt from min(table, evaluate) equals terms2's bit for bit.
    # recompute krec from the components with the min values (the wiring)
    mu = E.mu_up; sm = math.sqrt(mu) * (1 + 2 * WR.UR); s1 = E.prov['s1'].up(); i1s = 1.0 / WP.rdn(1.0 - s1, 1)
    Pm = {k: np.minimum(P0[k], ev[k]) for k in ('z1u', 'z2u', 'rsharp')}
    Kr_C1G = oc['C1G_Pi1L2']
    kre = WP.rup(Kr_C1G + Pm['z1u'] * sm * oc['C1L2'] + Pm['z2u'] * mu * oc['CSh3'] + i1s * mu * Pm['rsharp'] * oc['CSh3'], 8)
    wired = bool(np.array_equal(kre, oc['krec_Pi1L2']))
    a = rng.uniform(size=(ncell, m, 3))
    P = (bx[:, None, :, 0] + a * (bx[:, None, :, 1] - bx[:, None, :, 0])).reshape(-1, 3)
    pts = np.stack([P, P], axis=2)
    op, _ = E.terms2(pts)
    kr_p = op['krec_Pi1L2'].reshape(ncell, m); en_p = op['entry_txtPi1L2'].reshape(ncell, m)
    v_k = int(np.sum(oc['krec_Pi1L2'][:, None] < kr_p * (1 - 1e-12))); v_e = int(np.sum(oc['entry_txtPi1L2'][:, None] < en_p * (1 - 1e-12)))
    k0 = WP.rup(Kr_C1G, 8)                                                # control: z1u, z2u, r_sharp set to 0 on the cell
    c_k = int(np.sum(k0[:, None] < kr_p * (1 - 1e-12)))
    r = dict(cells=ncell, points=int(ncell * m), krec_violations=v_k, entry_violations=v_e, krec_formula_wired=wired,
             o2_below_table_frac={k: float(np.mean(ev[k] < P0[k])) for k in ('z1u', 'z2u', 'rsharp')},
             control_zero_z_violations=c_k)
    r['ok'] = bool(v_k == 0 and v_e == 0 and wired and c_k > 0)
    del E
    return r


def t_leaf(seed=5):
    rng = np.random.default_rng(seed)
    e = env()
    E = load(SW0)
    b7w = E.b7L2.copy(); s1w = E.prov['s1'].up()
    st = e['st']
    WP.set_leaf(E, 'rc7cr', st, log=lambda s: None)
    L = WP.LEAVES['rc7cr']
    R22 = st.scal('w_R22'); R22Q = (1.0 - 1.0 / st.scal('x_fx')) / st.x
    r = dict(s1=E.prov['s1'].up() == L['s1'], xpsi=E.prov['xpsi'].up() == L['x'] * R22, xpsiq=E.prov['xpsiq'].up() == L['x'] * R22Q)
    # the brackets by hand: entry_pi2.ells (W-P-F's a_A, alpha per cell) at the leaf's s1 and x R22
    I = E.Iface; bx = I['_bx']; mu = E.mu_up
    al = E.prov['alphaA'].up(bx); a7 = WP.rup(E.prov['aA7'].up(bx), 2)
    r7 = math.sqrt(7.0) * (1 + 2 * WR.UR)
    e7 = WR._ells0(I['K'], I['zp'], I['rs'], a7, I['kX'], I['dgam'], I['dg1'], L['x'] * R22, L['s1'], al, mu, r7)
    kL = I['kdirL']
    b7h = E._br(I, kL[0], kL, E.su2, e7)
    r['b7_by_hand_equal'] = bool(np.array_equal(b7h, E.b7L2))
    r['control_wpf_b7_differs'] = int(np.sum(b7w != b7h))
    r['b7_rc7cr_le_wpf'] = bool(np.all(E.b7L2 <= b7w))
    # krec on query cells at the leaf's s1
    QB = qboxes(e['dom'], rng, n=200)
    E.apply(dict(E.sw), log=lambda s: None)
    o, _ = E.terms2(QB)
    # the terms2 formula with s1 by hand (P from the table; O2 'cov' leaves the query's z's at the table)
    P = E.tab2.upper(QB, ['z1u', 'z2u', 'rsharp'])
    sm = math.sqrt(mu) * (1 + 2 * WR.UR)
    def kre(s1):
        i1s = 1.0 / WP.rdn(1.0 - s1, 1)
        return WP.rup(o['C1G_Pi1L2'] + P['z1u'] * sm * o['C1L2'] + P['z2u'] * mu * o['CSh3'] + i1s * mu * P['rsharp'] * o['CSh3'], 8)
    fin = np.isfinite(o['krec_Pi1L2'])
    r['krec_at_leaf_s1_equal'] = bool(np.array_equal(kre(L['s1'])[fin], o['krec_Pi1L2'][fin]))
    r['control_wpf_s1_cells_differ'] = int(np.sum(kre(s1w)[fin] != o['krec_Pi1L2'][fin]))
    r['ok'] = bool(r['s1'] and r['xpsi'] and r['xpsiq'] and r['b7_by_hand_equal'] and r['control_wpf_b7_differs'] > 0
                   and r['krec_at_leaf_s1_equal'] and r['control_wpf_s1_cells_differ'] > 0)
    del E
    return r


def t_leafown(seed=6):
    """lever (d): LEAF wpf_own / wpe_own / rc7cr_own form x^psi, x^psi_q with the row's own R22, R22Q (B0's p22). Checks: s1 and x are
    the leaf's; xpsi = x R22own, xpsiq = x R22Qown; the stub's R22, R22Q are the list maxima of the XSC record (so the switch
    is a change); b7 by hand at the own x^psi equals the table's; b7 own <= b7 list (monotone in x^psi); the entry's
    (1 - x^psi_q)^-1 factor is the own one (entry_txt / max of the four terms). Controls: b7 by hand at the list x^psi
    differs; the entry ratio at the list x^psi_q differs."""
    rng = np.random.default_rng(seed)
    e = env(); st = e['st']
    r = {}
    REC = dict(R22=0.0033022092460338335, R22Q=0.05782046592022565)    # XSC record p22 (read)
    r['stub_R22_is_list_max'] = bool(abs(st.scal('w_R22') - REC['R22']) <= 1e-15 * REC['R22'])
    r['stub_R22Q_is_list_max'] = bool(abs((1.0 - 1.0 / st.scal('x_fx')) / st.x - REC['R22Q']) <= 1e-9 * REC['R22Q'])
    for leaf in ('wpf_own', 'wpe_own', 'rc7cr_own', 'rw1_own'):
        E = load(SW0)
        b7w = E.b7L2.copy()
        WP.set_leaf(E, leaf, st, log=lambda s: None)
        L = WP.LEAVES[leaf]
        x = st.x if L['x'] is None else L['x']; s1 = st.scal('k_s1') if L['s1'] is None else L['s1']
        q = dict(s1=E.prov['s1'].up() == s1, xpsi=E.prov['xpsi'].up() == x * L['R22'], xpsiq=E.prov['xpsiq'].up() == x * L['R22Q'])
        I = E.Iface; bx = I['_bx']; mu = E.mu_up
        al = E.prov['alphaA'].up(bx); a7 = WP.rup(E.prov['aA7'].up(bx), 2)
        r7 = math.sqrt(7.0) * (1 + 2 * WR.UR)
        kL = I['kdirL']
        e7 = WR._ells0(I['K'], I['zp'], I['rs'], a7, I['kX'], I['dgam'], I['dg1'], x * L['R22'], s1, al, mu, r7)
        b7h = E._br(I, kL[0], kL, E.su2, e7)
        e7c = WR._ells0(I['K'], I['zp'], I['rs'], a7, I['kX'], I['dgam'], I['dg1'], x * st.scal('w_R22'), s1, al, mu, r7)
        b7c = E._br(I, kL[0], kL, E.su2, e7c)
        q['b7_by_hand_equal'] = bool(np.array_equal(b7h, E.b7L2))
        q['control_list_xpsi_b7_differs'] = int(np.sum(b7c != E.b7L2))
        q['b7_own_le_list_same_s1'] = bool(np.all(E.b7L2 <= b7c))
        if leaf == 'wpf_own':
            q['b7_own_le_wpf'] = bool(np.all(E.b7L2 <= b7w))
        QB = qboxes(e['dom'], rng, n=150)
        E.apply(dict(E.sw), log=lambda s: None)
        o, _ = E.terms2(QB)
        fin = np.isfinite(o['entry_txtPi1L2'])
        m4 = np.maximum.reduce([o['CSh3_g1'], o['CSf3'], o['C1L2'], o['krec_Pi1L2']])[fin]
        rat = o['entry_txtPi1L2'][fin] / m4
        iq_own = 1.0 / (1.0 - x * L['R22Q']); iq_list = 1.0 / (1.0 - x * REC['R22Q'])
        q['entry_factor_own'] = bool(np.all(np.abs(rat / iq_own - 1) < 1e-12))
        q['control_list_factor_cells'] = int(np.sum(np.abs(rat / iq_list - 1) > 1e-12))
        RECF = dict(rc7cr_own=S_ + '/rpflt/run/levelV_s1_4_-2.0_vq_dDK_RC7cr.json', rw1_own=S_ + '/wl2/ev7/levelV_s1_4_-2.0_vq_dDK_RW1.json')
        if leaf in RECF:                                  # the leaf is the record's rule row (theta 0.75): x, s1 and p22 read back
            dj = json.load(open(RECF[leaf])); Dj = dj[list(dj)[0]]; row = Dj['rule_th']['1|-|0.75|1']
            q['leaf_is_record_row'] = bool(row[5] == 0.75 and row[13] == L['s1'] and row[22] == L['x']
                                           and Dj['p22']['4']['R22']['1e-05'] == L['R22'] and Dj['p22']['4']['R22Q']['1e-05'] == L['R22Q'])
        q['ok'] = bool(q.get('leaf_is_record_row', True) and q['s1'] and q['xpsi'] and q['xpsiq'] and q['b7_by_hand_equal'] and q['control_list_xpsi_b7_differs'] > 0
                       and q['b7_own_le_list_same_s1'] and q.get('b7_own_le_wpf', True) and q['entry_factor_own']
                       and q['control_list_factor_cells'] > 0)
        r[leaf] = q
        del E
    r['ok'] = bool(r['stub_R22_is_list_max'] and r['stub_R22Q_is_list_max'] and r['wpf_own']['ok'] and r['wpe_own']['ok']
                   and r['rc7cr_own']['ok'] and r['rw1_own']['ok'])
    return r


TESTS = dict(ident=t_ident, fam1=t_fam1, zeta1=t_zeta1, covq=t_covq, leaf=t_leaf, leafown=t_leafown)

if __name__ == '__main__':
    names = sys.argv[1:] or list(TESTS)
    allok = True; out = {}
    for nm in names:
        c0 = time.process_time()
        r = TESTS[nm]()
        r['cpu_s'] = round(time.process_time() - c0, 1); r['VmHWM_MB'] = WR.vmhwm_mb()
        out[nm] = r; allok &= r['ok']
        print(nm, json.dumps(r, default=float), flush=True)
    json.dump(out, open(os.path.join(WR.OUT, 'wdself4.json'), 'w'), indent=1, default=float)
    print('ALL OK' if allok else 'FAIL', flush=True)
