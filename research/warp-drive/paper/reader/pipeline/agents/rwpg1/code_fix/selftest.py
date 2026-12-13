"""WP-G1 selftest: the f port, the weights, the box cover, the m1 adapter on cells, and the C0 producer, against the
text and against the evaluator's values at the validation nodes (WPP's and SLAB-G's dumps at (1, D_A)); and negative
controls that must fail.  python3 selftest.py [--c0n N] [--out FILE.json]   (exit 0 iff every check passes and every
negative control fails)."""
import os, sys, json, time, argparse
from fractions import Fraction as Fr
import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path[:0] = [HERE, os.path.join(HERE, 'vendor', 'wpp', 'lib')]
import fport as FP, weights as WT, nodes as ND, m1 as M1      # noqa: E402
import test_fport_exact as TX                                  # noqa: E402  (R-WP-G1)
import types                                                   # noqa: E402

CHAPTER = '/home/user/Claude-Method-Works/research/warp-drive/paper/reader/chapters/87-ten-l5.md'
R = {}


def rec(name, ok, **kw):
    R[name] = dict(ok=bool(ok), **kw)
    print('%-6s %s %s' % ('PASS' if ok else 'FAIL', name, json.dumps(kw, default=float)[:300]), flush=True)


class FakeCells:
    """the parts of SLAB-G's Cells that M1Provider reads: u0, u1, v0, v1 and dom.polygon"""
    def __init__(self, u0, u1, v0, v1):
        from slabg import Domain
        self.u0, self.u1, self.v0, self.v1 = list(u0), list(u1), list(v0), list(v1)
        self.dom = Domain(Fr(-2))


class NodeBase:
    """a stand-in base provider: per cell, the dump's value at the cell's node (FLOAT), on the 15 x nodes"""
    label = 'FLOAT'

    def __init__(self, vals):
        self.V = vals; self.labels = {k: 'FLOAT' for k in vals}

    def names(self):
        return sorted(self.V)

    def cell(self, name, C, ids):
        from slabg import IV
        a = self.V[name][np.asarray(C.node, int)[ids]]
        return IV(a, a)

    def corners(self, name, C, ids):
        return np.repeat(self.cell(name, C, ids).hi[:, None, :], 4, axis=1)

    def scalar(self, name):
        raise KeyError(name)

    def rates(self):
        return None


def mutated_m1(old, new):
    """R-WP-G1: m1 with one text replaced, executed as a fresh module (for the negative controls)"""
    src = open(os.path.join(HERE, 'm1.py')).read()
    assert src.count(old) == 1, old
    mod = types.ModuleType('m1_mut'); mod.__file__ = os.path.join(HERE, 'm1.py')
    exec(compile(src.replace(old, new), mod.__file__, 'exec'), mod.__dict__)
    return mod


def box_lookup(M, BT, base, rng, ncell=40, npt=24):
    """R-WP-G1: cells of 0.02-0.3 in u and v (several order-1 boxes each); per cell and x node, m1's reduced kap0, nT and zfr
    against the boxes that hold sample points of the cell.  ok iff every bound holds and some cell met several boxes."""
    from slabg import Domain
    BT = BT if BT is not None else M.BoxTable()
    dom = Domain(Fr(-2)); ch = ND.chart()
    u0 = rng.uniform(-9.7, -2.35, ncell); u1 = np.minimum(u0 + rng.uniform(0.02, 0.3, ncell), -2.0)
    v0 = rng.uniform(0.5, 3.2, ncell); v1 = np.minimum(v0 + rng.uniform(0.02, 0.3, ncell), 3.5)
    C = FakeCells(u0, u1, v0, v1)
    mb = M.M1Provider(base, BT)
    C.node = np.zeros(ncell, int)
    mb.cell('zfr', C, np.arange(ncell))
    red = mb.red_last
    xg = np.array([p[0] for p in mb.xs])
    bad = dict(kap=0, nTu=0, nTl=0, zfr=0); multi = 0; pts_used = 0
    for r in range(ncell):
        uq = rng.uniform(u0[r], u1[r], npt); vq = rng.uniform(v0[r], v1[r], npt)
        ins = [k for k in range(npt) if dom.polygon(uq[k], uq[k], vq[k], vq[k])]
        if not ins:
            continue
        P = np.array([[ND.t_of_u(uq[k], ch), ND.s_of_v(vq[k], ch), x] for k in ins for x in xg])
        idx = ND.boxes_at(BT.b, P)
        seen = set()
        for q, bi in enumerate(idx):
            if len(bi) == 0:
                continue
            j = q % len(xg); seen.update(int(x) for x in bi); pts_used += 1
            bad['kap'] += int(red['kap'][r, j] < BT.col['kap0_up'][bi].max())
            bad['nTu'] += int(red['nTu'][r, j] < BT.col['nT_up'][bi].max())
            bad['nTl'] += int(red['nTl'][r, j] > BT.col['nT_lo'][bi].min())
            bad['zfr'] += int(red['zfr'][r, j] < BT.col['zfr_up'][bi].max())
        multi += int(len(seen) > 1)
    return dict(ok=(not any(bad.values())) and multi > 0, cells=ncell, cells_meeting_several_boxes=multi,
                point_x_pairs=pts_used, misses=bad)


def main():
    ap = argparse.ArgumentParser(); ap.add_argument('--c0n', type=int, default=12); ap.add_argument('--out')
    a = ap.parse_args()
    t0 = time.process_time()
    # S0 the text
    f = FP.text_check(CHAPTER)
    rec('S0_text', not f, failures=f, md5=FP.TEXT_MD5)
    # nodes
    T, Dw, Ds = ND.node_table()
    n = len(T['u']); sh = T['sh']
    c = 0.5 * (1 - 1 / T['u'] ** 2)
    rec('S1_c', np.max(np.abs(c - Ds['g_c']) / Ds['g_c']) < 1e-14, maxrel=float(np.max(np.abs(c - Ds['g_c']) / Ds['g_c'])))
    Om = np.sqrt(Ds['g_O2'])
    rel = np.max(np.abs(Dw['nX'] - 2 * np.sqrt(c) * Om) / Dw['nX'])
    rec('S2_T_eq_2sqrtc_Om', rel < 1e-14, maxrel=float(rel), note='|T| = 2 sqrt(c) Om (87:4562); nX = the evaluator |T|')
    zl, zb, Rs = WT.weights_point(T['u'], T['v'])
    e1 = np.max(np.abs(zb - Ds['g_zlb']) / Ds['g_zlb']); e2 = np.max(np.abs(zl - Ds['g_zl']) / Ds['g_zl'])
    rec('S3_weights_seedR', max(e1, e2) < 1e-13, zlb_maxrel=float(e1), zl_maxrel=float(e2))
    # weights box enclosure at random points of node-grid cells
    rng = np.random.default_rng(7)
    uu, vv = T['uu'], T['vv']
    i = rng.integers(0, len(uu) - 1, 4000); j = rng.integers(0, len(vv) - 1, 4000)
    u0, u1, v0, v1 = uu[i], uu[i + 1], vv[j], vv[j + 1]
    zl0, zl1, zb0, zb1 = WT.weights_box(u0, u1, v0, v1)
    miss = 0
    for _ in range(50):
        uq = u0 + rng.random(4000) * (u1 - u0); vq = v0 + rng.random(4000) * (v1 - v0)
        a_, b_, _ = WT.weights_point(uq, vq)
        miss += int(np.sum((a_ < zl0) | (a_ > zl1) | (b_ < zb0) | (b_ > zb1)))
    rec('S4_weights_box', miss == 0, points=200000, misses=miss)
    # S5 the order-1 cover: inside the chart rectangle, volume, random containment
    BT = M1.BoxTable()
    b = BT.b
    tstar = float(M1.t_lo_hi(np.array([-2.0]), np.array([-2.0]))[1][0])
    vol = float(np.sum(np.prod(b[:, :, 1] - b[:, :, 0], axis=1)))
    want = (tstar + 1) * 4
    pts = np.column_stack([rng.uniform(-1, b[:, 0, 1].max(), 20000), rng.uniform(-1, 1, 20000), rng.uniform(-1, 1, 20000)])
    idx = ND.boxes_at(b, pts)
    nin = np.array([len(x) for x in idx])
    from slabg import Domain
    dom = Domain(Fr(-2)); ch = M1._chart()
    unc = np.nonzero(nin == 0)[0]
    unc_in = [int(k) for k in unc if dom.polygon(ch.u_of_t(pts[k, 0]), ch.u_of_t(pts[k, 0]), ch.v_of_s(pts[k, 1]), ch.v_of_s(pts[k, 1]))]
    rec('S5_cover', vol <= want and not unc_in and nin.max() <= 1, volume=vol, rect=want, deficit_rel=(want - vol) / want,
        tstar=tstar, points=len(pts), uncovered=int(len(unc)), uncovered_inside_Dkappa=len(unc_in), max_boxes_per_point=int(nin.max()),
        note='D^kappa is the rectangle clipped by the tau half-planes (slabg.Domain.polygon); the deficit is that corner')
    # S6 PORT-B tables at the nodes
    pts = np.column_stack([T['t'], T['s'], T['x']])
    idx = ND.boxes_at(b, pts)
    nTu = ND.table_at(BT.col['nT_up'], idx, 'max'); nTl = ND.table_at(BT.col['nT_lo'], idx, 'min')
    zfu = ND.table_at(BT.col['zfr_up'], idx, 'max'); k0u = ND.table_at(BT.col['kap0_up'], idx, 'max')
    h = Dw['zlb'] * (Dw['f0'] - Dw['f1'] / Dw['c'])                 # (1/2)|T| C0 backed out of f0, f1
    kap_ev = Dw['f1'] - h; C0_ev = 2 * h / Dw['nX']
    ok = (np.all(nTl <= Dw['nX']) and np.all(Dw['nX'] <= nTu) and np.all(zfu >= Dw['zfr']) and np.all(k0u >= kap_ev))
    rec('S6_portb_at_nodes', ok, nodes=n, nT_in=float(np.mean((nTl <= Dw['nX']) & (Dw['nX'] <= nTu))),
        zfr_up_ge=float(np.mean(zfu >= Dw['zfr'])), kap0_up_ge=float(np.mean(k0u >= kap_ev)),
        kap0_margin_dec_median=float(np.median(np.log10(k0u / kap_ev))))
    # S7 the port at the nodes (point forms, FLOAT inputs): f0, f1 reproduce, branch never taken, j-forms = dump
    P = FP.fpoint(kap_ev, Dw['nX'], C0_ev, Dw['zlb'], Dw['c'], Om)
    e0 = np.max(np.abs(P['f0'] - Dw['f0']) / Dw['f0']); e1 = np.max(np.abs(P['f1'] - Dw['f1']) / Dw['f1'])
    test = Dw['c'] / Dw['zlb'] ** 2 + 1 / Dw['zlb']
    nn = np.minimum(Dw['zlb'] / Dw['c'], 1.0)
    jo, ji = FP.fjpoint(Om, Dw['c'], Dw['zlb'], zl, nn, P['f2'], P['f2'])
    ej = max(np.max(np.abs(jo - Dw['f2o']) / Dw['f2o']), np.max(np.abs(ji - Dw['f2i']) / Dw['f2i']))
    rec('S7_port_nodes', e0 < 1e-12 and e1 < 1e-12 and np.all(test > 2) and ej < 1e-12, f0_maxrel=float(e0), f1_maxrel=float(e1),
        branch_test_min=float(test.min()), j_maxrel=float(ej), note='fpoint/fjpoint, the float twins, not fport: f0, f1 only reproduce the inputs backed out of them (consistency); j-forms with n = min(zb/c, 1) against the dump. fport itself: S11 (R-WP-G1)')
    # S8 m1 on small cells around the nodes: upper ends >= the evaluator's values (FLOAT) at the node
    m = rng.choice(n // sh[2], 600, replace=False)                 # (u, v) node indices
    iu, iv = m // sh[1], m % sh[1]
    # R-WP-G1: keep the nodes whose small cell meets D^kappa (a cell outside is served the base's own value: vacuous)
    from slabg import Domain as _D
    _dm = _D(Fr(-2))
    keep = np.array([bool(_dm.polygon(uu[a_] - 1e-6 * abs(uu[a_]), min(uu[a_] + 1e-6 * abs(uu[a_]), -2.0), max(vv[b_] - 1e-6, 0.5), min(vv[b_] + 1e-6, 3.5))) for a_, b_ in zip(iu, iv)])
    m, iu, iv = m[keep], iu[keep], iv[keep]
    du = 1e-6 * np.abs(uu[iu]); dv = 1e-6
    cu0 = uu[iu] - du; cu1 = np.minimum(uu[iu] + du, -2.0); cv0 = np.maximum(vv[iv] - dv, 0.5); cv1 = np.minimum(vv[iv] + dv, 3.5)
    C = FakeCells(cu0, cu1, cv0, cv1)
    C.node = (iu * sh[1] + iv)
    vals = {k: np.asarray(Dw[k], float).reshape(-1, sh[2]) for k in ('f0', 'f1', 'f2o', 'f2i', 'zfr')}
    base = NodeBase(vals)
    mb = M1.M1Provider(base, BT)
    ids = np.arange(len(m))
    res = {}
    allok = True
    for k in ('f2o', 'f2i', 'zfr'):
        iv_ = mb.cell(k, C, ids); ev = vals[k][C.node]
        okk = bool(np.all(iv_.hi >= ev) and np.all(iv_.lo <= iv_.hi))
        allok &= okk
        res[k] = dict(ge=float(np.mean(iv_.hi >= ev)), dec_median=float(np.median(np.log10(iv_.hi / ev))),
                      dec_max=float(np.max(np.log10(iv_.hi / ev))))
    allok &= (mb.stats['outside'] == 0 and mb.stats['nobox'] == 0)
    rec('S8_m1_cells_ge_eval', allok, cells=len(m), dropped_outside_Dkappa=int((~keep).sum()), x_nodes=sh[2], per=res, stats=dict(mb.stats))
    # S8b (R-WP-G1) the box lookup on cells that meet several boxes: the reduced table values of each cell bound the values
    # of every box holding a sample point of the cell (max for upper ends, min for nT's lower end), at every x node
    r8b = box_lookup(M1, BT, base, np.random.default_rng(8))      # its own generator: S9 and S10 draw as before
    rec('S8b_m1_box_lookup', r8b['ok'], **{k: v for k, v in r8b.items() if k != 'ok'})
    # S9 monotonicity: a child cell's upper ends never exceed its parent's; and fport is nondecreasing in kap0, nT, C0
    q = rng.choice(len(uu) - 1, 40); r_ = rng.choice(len(vv) - 1, 40)
    pu0, pu1, pv0, pv1 = uu[q], np.minimum(uu[q + 1], -2.0), vv[r_], np.minimum(vv[r_ + 1], 3.5)
    Cp = FakeCells(pu0, pu1, pv0, pv1); Cp.node = q * sh[1] + r_
    um = 0.5 * (pu0 + pu1); vm = 0.5 * (pv0 + pv1)
    Cc = FakeCells(np.r_[pu0, um, pu0, um], np.r_[um, pu1, um, pu1], np.r_[pv0, pv0, vm, vm], np.r_[vm, vm, pv1, pv1])
    Cc.node = np.r_[Cp.node, Cp.node, Cp.node, Cp.node]
    worst = -np.inf
    for k in ('f2o', 'f2i', 'zfr'):
        ph = M1.M1Provider(base, BT).cell(k, Cp, np.arange(40)).hi
        ch_ = M1.M1Provider(base, BT).cell(k, Cc, np.arange(160)).hi
        worst = max(worst, float(np.max(ch_ - np.tile(ph, (4, 1)))))
    x0 = dict(kap0=FP.IV(np.array([17.0])), nT=FP.IV(np.array([0.5])), C0=FP.IV(np.array([0.1])), zb=FP.IV(np.array([0.8])),
              c=FP.IV(np.array([0.45])))
    def fp(d):
        return FP.fport(d['kap0'], d['nT'], d['C0'], d['zb'], d['c'], d['nT'] / (FP.TWO * d['c'].sqrt()))
    p0 = fp(x0); mono = True
    for k, s in (('kap0', 1.01), ('nT', 1.01), ('C0', 1.01), ('zb', 0.99), ('c', 0.99)):
        d = dict(x0); d[k] = FP.IV(x0[k].hi * s); p1 = fp(d)
        for o in ('f0', 'f1', 'f2'):
            if k == 'c' and o == 'f1':
                continue
            if k in ('kap0', 'C0') and o == 'f2':
                continue
            mono &= bool(p1[o].hi[0] >= p0[o].hi[0])
    rec('S9_monotone', worst <= 0 and mono, child_minus_parent_max=worst, port_monotone=mono)
    # S10 the C0 producer on order-1 boxes holding nodes: C0_up >= the evaluator's C0 at every node inside
    pick = rng.choice(n, a.c0n, replace=False)
    bsel = np.unique(np.concatenate([idx[p] for p in pick]))
    import c0prod as CP
    tc = time.process_time()
    r0 = CP.c0_boxes(b[bsel])
    cpu_c0 = time.process_time() - tc
    inside = ND.boxes_at(b[bsel], pts)
    worst = np.inf; cnt = 0; loose = []
    for p in range(n):
        for jj in inside[p]:
            cnt += 1; worst = min(worst, r0['C0_up'][jj] - C0_ev[p]); loose.append(r0['C0_up'][jj] / C0_ev[p])
    rec('S10_C0_producer', cnt > 0 and worst >= 0, boxes=len(bsel), node_box_pairs=cnt, min_margin=float(worst),
        looseness_median=float(np.median(loose)), looseness_max=float(np.max(loose)), cpu=cpu_c0, cpu_per_box=cpu_c0 / len(bsel),
        C1_over_C0_max=float(np.max(r0['C1_up'] / r0['C0_up'])), frame_dev_max=float(np.max(r0['frame_dev'])))
    # S11 (R-WP-G1) fport and fjport (the interval code m1 runs) against an exact rational transcription of 87:5825-5826,
    # 6394-6399 and 9238-9244 on 400 argument boxes
    r11 = TX.check(TX.load(HERE), TX.boxes(400, np.random.default_rng(11)), np.random.default_rng(12))
    rec('S11_port_exact', r11['ok'], **{k: v for k, v in r11.items() if k != 'ok'})
    # negative controls (each must FAIL)
    nc = {}
    nc['NC1p_port_f0_without_1_over_c'] = bool(TX.check(TX.load(HERE, 'M1_f0_without_1_over_c'), TX.boxes(400, np.random.default_rng(11)),
                                                      np.random.default_rng(12))['ok'])
    nc['NC5_m1_nT_up_reduced_by_min'] = bool(box_lookup(mutated_m1("nTu[r] = red(T.col['nT_up'], 'max')", "nTu[r] = red(T.col['nT_up'], 'min')"),
                                                    BT, base, np.random.default_rng(7))['ok'])
    nc['NC6_m1_meet_without_t_margin'] = bool(box_lookup(mutated_m1('lo = np.searchsorted(self.t0s, T0 - self.tmaxw - 1e-12, side=\'left\')',
                                                                    'lo = np.searchsorted(self.t0s, T0, side=\'left\')'),
                                                     None, base, np.random.default_rng(7))['ok'])
    bad = (kap_ev + h * (1 / Dw['zlb'] + 1 / Dw['c']))             # f0 without the 1/c on kap0
    nc['NC1d_dump_f0_without_1_over_c'] = bool(np.all(np.abs(bad - Dw['f0']) / Dw['f0'] < 1e-12))
    BT2 = M1.BoxTable(); BT2.col['nT_up'] = BT2.col['nT_lo'] * 0.99; BT2.col['nT_lo'] = BT2.col['nT_lo'] * 0.98   # not a bound
    iv2 = M1.M1Provider(base, BT2).cell('f2o', C, ids)
    nc['NC2_m1_with_low_nT'] = bool(np.all(iv2.hi >= vals['f2o'][C.node]))
    jo5, ji5 = FP.fjpoint(Om, Dw['c'], Dw['zlb'], zl, 0.5, P['f2'], P['f2'])
    nc['NC3_j_with_n_half'] = bool(np.max(np.abs(jo5 - Dw['f2o']) / Dw['f2o']) < 1e-12)
    zl2, zb2, _ = WT.weights_point(T['u'], T['v'], p=(0.0,) + WT.pars()[1:])
    nc['NC4_other_weight_par'] = bool(np.max(np.abs(zl2 - Ds['g_zl']) / Ds['g_zl']) < 1e-13)
    for k, v in nc.items():
        rec(k, not v, passed_when_it_must_fail=v)
    allp = all(x['ok'] for x in R.values())
    out = dict(all_pass=allp, checks=R, cpu=time.process_time() - t0, finished=time.strftime('%Y-%m-%dT%H:%M:%SZ', time.gmtime()))
    print('ALL PASS' if allp else 'SOME FAIL', 'cpu %.1f' % out['cpu'])
    if a.out:
        json.dump(out, open(a.out, 'w'), indent=1, default=float)
    return 0 if allp else 1


if __name__ == '__main__':
    sys.exit(main())
