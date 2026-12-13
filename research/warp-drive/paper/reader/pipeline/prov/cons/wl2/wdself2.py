"""W-DEC selftests of the new bounds, each with a negative control (a deliberately wrong variant that the same check
must catch).
  zeta_range   wdzeta.Zeta.range against the interpolant at random points of random boxes; control: the range of the box
               shifted by its own width (must miss points).
  zeta_boxes   Zeta.range_boxes on chart boxes (t, sigma, x) of PORT-B's cover: the interpolant at random points of the box,
               mapped to (u, v), lies in the range; control: the range of a neighbouring cover cell.
  zeta0_cells  the patched cs/cs3 cell_terms: (i) zeta0 = None is PORT-B's function object; (ii) zeta0 = 1 reproduces
               If3, Ih3 within the extra outward rounding (<= 1e-14 relative) and never below; (iii) with a strongly varying
               zeta0, the cell upper bounds If3, Ih3 dominate the float integrand (wdingr, the same algebra) at random points
               of the cell with u0 = zeta0(p) u0^C(p); control: the cell bound formed with zeta0's range swapped (zlo on
               the u0 factor, zhi on 1/u0) must be beaten at some point.
  o2_cells     wdo2cov's per-cell order-2 enclosures of frak z', r_sharp, z1u, z2u dominate the same code's thin enclosures
               (lower ends) at random points of the cell; control: the enclosure of one octant (a kid) must be beaten
               by a point of the whole cell for some cell.
  o2_contain   wdproved.o2_contain on synthetic dyadic boxes: a value reaches exactly the boxes contained in its source;
               control: a box that overlaps but is not contained gets +inf.
  o2_cover     wdproved.o2_cover (O2 'cov2'): synthetic max and +inf controls; exact on the source file's own boxes.
  cover        the COVER file is the base build's own cover cell for cell, its cells meet in zero volume; controls: a
               duplicated cell, a dropped cell.
usage: wdself2.py [names...]"""
import os, sys, json, time, pickle
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE); sys.path.insert(0, os.path.join(HERE, 'pb'))
import numpy as np


def t_zeta_range():
    import wdzeta as WZ
    return WZ.selftest()


def _cover():
    with open(os.path.join(HERE, 'out', 'build_s1_A_base.pkl'), 'rb') as f:
        return pickle.load(f)['cover']


def _pts_in(bx, m, rng):
    a = rng.uniform(size=(len(bx), m, 3))
    return bx[:, None, :, 0] + a * (bx[:, None, :, 1] - bx[:, None, :, 0])


def t_zeta_boxes(n=3000, seed=3):
    import wdzeta as WZ, face as FC
    rng = np.random.default_rng(seed)
    cov = _cover()
    E, gu, gv, gx, _ = WZ.node_grid()
    Z = WZ.Zeta(gu, gv, gx, np.exp(rng.normal(0, 0.7, E.sh)))
    bx = cov[rng.choice(len(cov), n, replace=False)]
    zl, zh = Z.range_boxes(bx)
    P = _pts_in(bx, 6, rng).reshape(-1, 3)
    uu, vv = FC.taus(P[:, 0], P[:, 1])[2:]
    u = np.asarray(uu.upper(), float); v = np.asarray(vv.upper(), float)
    zp = Z(u, v, P[:, 2]).reshape(n, 6)
    bad = int(np.sum((zp < zl[:, None] * (1 - 1e-12)) | (zp > zh[:, None] * (1 + 1e-12))))
    zl2, zh2 = Z.range_boxes(np.roll(bx, 1, axis=0))
    neg = int(np.sum((zp < zl2[:, None] * (1 - 1e-12)) | (zp > zh2[:, None] * (1 + 1e-12))))
    return dict(cells=n, points=int(zp.size), violations=bad, negative_control_violations=neg, ok=bool(bad == 0 and neg > 0))


def _setup():
    import wpfrun as WR
    os.chdir(WR.PB); WR.TK.set_order(3)
    bg = WR.CL.Background(1)
    return WR, bg, None


def t_zeta0_cells(n=120, m=6, seed=5):
    import wdzeta as WZ, cs, cs3, cells3 as C3, wdingr as GI
    WR, bg, _ = _setup()
    with open(os.path.join(HERE, 'out', 'build_s1_A_base.pkl'), 'rb') as f:
        D = pickle.load(f)
    par, mu, y0h, Z0 = D['par'], D['mu_up'], D['y0h'], D['Z0']
    rng = np.random.default_rng(seed)
    cov = D['cover']
    bx = cov[rng.choice(len(cov), n, replace=False)]
    WZ.install(None)
    def terms(b):
        F, (Ut, Vt, Xt) = C3.cell_jets_tmk_shared(bg, b, 1)
        T2b = cs3.T2shim.cell_bounds(bg, b, N=1, F=(F, (Ut, Vt, Xt)))
        return cs3.cell_terms(F, Xt, Ut, Vt, T2b, par, mu, y0h, 'C', Z0), (F, Ut, Vt, Xt, T2b)
    r = {}
    q0, _ = terms(bx)
    E, gu, gv, gx, _ = WZ.node_grid()
    WZ.install(WZ.Zeta(gu, gv, gx, np.ones(E.sh)))
    q1, _ = terms(bx)
    rel = lambda a, b: np.max(np.abs(a / b - 1))
    r['zeta1_rel_dev_If3_Ih3'] = [float(rel(q1['If3'], q0['If3'])), float(rel(q1['Ih3'], q0['Ih3']))]
    r['zeta1_never_below'] = bool(np.all(q1['If3'] >= q0['If3']) and np.all(q1['Ih3'] >= q0['Ih3']))
    # a strongly varying zeta0
    Zs = WZ.Zeta(gu, gv, gx, np.exp(rng.normal(0, 0.6, E.sh)))
    WZ.install(Zs)
    qz, _ = terms(bx)
    # the swapped control: zeta's range exchanged (wrong side) -> a Zeta whose range call returns (zhi, zlo)
    class Swap(WZ.Zeta):
        def range(self, *a):
            lo, hi = WZ.Zeta.range(self, *a)
            return hi, lo
    WZ.install(Swap(gu, gv, gx, Zs.Z))
    qs, _ = terms(bx)
    WZ.install(None)
    r['none_is_portb'] = bool(cs3.cell_terms is WZ._ORIG['cs3'] and cs.cell_terms is WZ._ORIG['cs'] and
                              WZ._ORIG['cs3'].__module__ == 'cs3' and WZ._ORIG['cs'].__module__ == 'cs')
    # float integrand at points of each cell with u0 = zeta(p) u0^C(p)
    P = _pts_in(bx, m, rng).reshape(-1, 3)
    pb = np.stack([P, P], axis=2)
    F, (Ut, Vt, Xt) = C3.cell_jets_tmk_shared(bg, pb, 1)
    T2b = cs3.T2shim.cell_bounds(bg, pb, N=1, F=(F, (Ut, Vt, Xt)))
    G = GI.ingredients(F, Xt, Ut, Vt, T2b, par)
    u0C = GI.u0_rule(G, 'C', mu, Z0)
    import face as FC
    uu, vv = FC.taus(P[:, 0], P[:, 1])[2:]
    zp = Zs(np.asarray(uu.upper(), float), np.asarray(vv.upper(), float), P[:, 2])
    gf, gh = GI.integrand(G, u0C * zp, mu, y0h * mu * mu, 0.0)        # t = y0h mu^2, as cs3.way3
    gf = gf.reshape(n, m); gh = gh.reshape(n, m)
    tol = 1 + 1e-9
    r['enclosure_violations'] = int(np.sum(gf > qz['If3'][:, None] * tol) + np.sum(gh > qz['Ih3'][:, None] * tol))
    r['swapped_control_violations'] = int(np.sum(gf > qs['If3'][:, None] * tol) + np.sum(gh > qs['Ih3'][:, None] * tol))
    r['cells'] = n; r['points'] = int(n * m)
    r['ok'] = bool(r['none_is_portb'] and max(r['zeta1_rel_dev_If3_Ih3']) <= 1e-14 and r['zeta1_never_below']
                   and r['enclosure_violations'] == 0 and r['swapped_control_violations'] > 0)
    return r


def t_o2_cells(n=24, m=4, seed=9):
    import wdo2cov as O2C
    WR, bg, _ = _setup()
    rng = np.random.default_rng(seed)
    cov = _cover()
    import face as FC
    tr = FC.tau_ranges(cov)
    idx = np.nonzero(tr[1] >= -2.15)[0]
    bx = cov[rng.choice(idx, n, replace=False)]
    up = O2C.evaluate(bg, bx)
    P = _pts_in(bx, m, rng).reshape(-1, 3)
    pb = np.stack([P, P], axis=2)
    # thin enclosures at the points: the lower ends (r[k][1]) are lower bounds of the point values
    import cells3 as C3, order2 as O2, lf3
    lo = {k: np.zeros(len(pb)) for k in O2C.NM}
    for b0 in range(0, len(pb), 64):
        b_ = pb[b0:b0 + 64]
        F, ucx = C3.cell_jets_tmk_shared(bg, b_, 2)
        rr = O2.cell_bounds2(bg, b_, F=(F, ucx))
        I3 = lf3.item3(F, ucx[2], ucx[0]); rr.update(lf3.item4(I3, rr, O2C.H, 'opt'))
        for k in O2C.NM:
            lo[k][b0:b0 + 64] = np.broadcast_to(np.asarray(rr[k][1], float), (len(b_),))
    viol = {k: int(np.sum(lo[k].reshape(n, m) > up[k][:, None])) for k in O2C.NM}
    # control: the first octant's enclosure against points of the whole cell
    kid = bx.copy(); kid[:, :, 1] = 0.5 * (bx[:, :, 0] + bx[:, :, 1])
    upk = O2C.evaluate(bg, kid)
    neg = {k: int(np.sum(lo[k].reshape(n, m) > upk[k][:, None])) for k in O2C.NM}
    return dict(cells=n, points=n * m, violations=viol, kid_control_violations=neg,
                ok=bool(sum(viol.values()) == 0 and sum(neg.values()) > 0))


def t_o2_contain():
    import wdproved as WP
    src = np.array([[[0, .5], [0, .5], [0, 1]], [[.5, 1], [0, 1], [0, 1]]], float)
    vals = {'zp': np.array([1.0, 2.0]), 'rsharp': np.array([3.0, 4.0]), 'z1u': np.zeros(2), 'z2u': np.zeros(2)}
    q = np.array([[[0, .25], [0, .25], [0, .5]],        # in source 0
                  [[.5, .75], [.5, 1], [0, 1]],         # in source 1
                  [[.25, .75], [0, .25], [0, .5]],      # overlaps both, contained in neither (control)
                  [[0, .5], [0, .5], [0, 1]]], float)   # equal to source 0
    v = WP.o2_contain(src, vals, q)
    ok = (v['zp'][0] == 1 and v['rsharp'][1] == 4 and np.isinf(v['zp'][2]) and np.isinf(v['rsharp'][2]) and v['zp'][3] == 1)
    return dict(values=dict(zp=v['zp'].tolist(), rsharp=v['rsharp'].tolist()), ok=bool(ok))


def t_o2_cover():
    """o2_cover: (i) synthetic: a box covered by two sources takes the larger value; a box half outside the sources, or
    meeting a source without a finite value, takes +inf (negative controls); (ii) the real source file queried at its own
    boxes returns each source's value exactly (neighbours meet in zero volume), and the 8 halves of each of 64 sources take
    that source's value, the 8 halves widened past the source take +inf unless a finite neighbour covers the rest"""
    import wdproved as WP
    src = np.array([[[0, .5], [0, .5], [0, 1]], [[.5, 1], [0, .5], [0, 1]], [[0, 1], [.5, 1], [0, 1]]], float)
    vals = {'zp': np.array([1.0, 2.0, np.inf]), 'rsharp': np.array([3.0, 4.0, 5.0])}
    q = np.array([[[.25, .75], [0, .25], [0, .5]],      # covered by 0 and 1 -> max (2, 4)
                  [[0, .25], [0, .25], [0, 1]],         # in source 0 -> (1, 3)
                  [[.75, 1.25], [0, .5], [0, 1]],       # half outside every source -> inf (control)
                  [[0, .5], [.25, .75], [0, 1]]], float)  # meets source 2 whose zp is inf -> inf (control)
    v = WP.o2_cover(src, vals, q)
    ok1 = (v['zp'][0] == 2 and v['rsharp'][0] == 4 and v['zp'][1] == 1 and v['rsharp'][1] == 3
           and np.isinf(v['zp'][2]) and np.isinf(v['rsharp'][2]) and np.isinf(v['zp'][3]) and np.isinf(v['rsharp'][3]))
    sb, sv = WP.o2_source(os.path.join(HERE, 'out', 'o2cov_s1_A_base.npz'))
    vs = WP.o2_cover(sb, sv, sb)
    vc = WP.o2_contain(sb, sv, sb)
    self_exact = all(np.array_equal(vs[k], np.where(np.isfinite(sv['zp']) & np.isfinite(sv['rsharp']), sv[k], np.inf)) for k in ('zp', 'rsharp'))
    eq_contain = all(np.array_equal(vs[k], vc[k]) for k in ('zp', 'rsharp'))
    rng = np.random.default_rng(11); pick = rng.choice(len(sb), 64, replace=False)
    halves, wide = [], []
    for i in pick:
        b_ = sb[i]; m_ = 0.5 * (b_[:, 0] + b_[:, 1])
        for bits in range(8):
            c_ = b_.copy()
            for ax in range(3):
                if (bits >> ax) & 1: c_[ax, 0] = m_[ax]
                else: c_[ax, 1] = m_[ax]
            halves.append(c_)
        w_ = b_.copy(); w_[0, 1] = b_[0, 1] + 1.0      # widened far past the cover in t: not covered
        wide.append(w_)
    vh = WP.o2_cover(sb, sv, np.array(halves))
    ok_h = bool(np.array_equal(vh['zp'], np.repeat(np.where(np.isfinite(sv['rsharp'][pick]), sv['zp'][pick], np.inf), 8)))
    vw = WP.o2_cover(sb, sv, np.array(wide))
    ok_w = bool(np.isinf(vw['zp']).all())
    return dict(synthetic=dict(zp=v['zp'].tolist(), rsharp=v['rsharp'].tolist()), self_exact=bool(self_exact),
                equals_contain_on_sources=bool(eq_contain), halves_take_parent=ok_h, widened_control_inf=ok_w,
                ok=bool(ok1 and self_exact and eq_contain and ok_h and ok_w))


def overlap_total(bx, chunk=96):
    """sum over ordered pairs i != j of the volume of box_i meet box_j (closed boxes (n, 3, 2))"""
    lo, hi = bx[:, :, 0], bx[:, :, 1]
    tot, worst = 0.0, 0.0
    for a in range(0, len(bx), chunk):
        l = np.maximum(lo[a:a + chunk, None, :], lo[None, :, :]); h = np.minimum(hi[a:a + chunk, None, :], hi[None, :, :])
        v = np.prod(np.clip(h - l, 0.0, None), axis=2)
        idx = np.arange(a, min(a + chunk, len(bx)))
        v[idx - a, idx] = 0.0
        tot += float(v.sum()); worst = max(worst, float(v.max()))
    return tot, worst


def t_cover():
    """COVER FILE: (i) the file's cells are array-identical to the cover of the base build (PORT-B's own cover, cached in
    build_s1_A_base.pkl), so the COVER build is handed exactly a PORT-B cover; (ii) the cells meet pairwise in zero volume
    (o2_cover's volume test needs this); controls: the same check catches one duplicated cell, and a file with one cell
    dropped is not identical to the base cover"""
    import wdproved as WP
    z = np.load(os.path.join(HERE, 'out', 'o2cov_s1_A_base.npz'))
    cb = np.asarray(z['cover_boxes'], float)
    with open(os.path.join(HERE, 'out', 'build_s1_A_base.pkl'), 'rb') as fh:
        base = np.asarray(pickle.load(fh)['cover'], float)
    same = bool(cb.shape == base.shape and np.array_equal(cb, base))
    tot, worst = overlap_total(cb)
    vol = float(np.prod(cb[:, :, 1] - cb[:, :, 0], axis=1).sum())
    dup = np.concatenate([cb, cb[[len(cb) // 2]]]); tdup, _ = overlap_total(dup)
    drop = np.delete(cb, len(cb) // 3, axis=0); same_drop = bool(drop.shape == base.shape and np.array_equal(drop, base))
    ok = same and tot == 0.0 and tdup > 0 and not same_drop
    return dict(cells=len(cb), identical_to_base_cover=same, pairwise_overlap_volume=tot, worst_pair=worst, volume=vol,
                dup_control_overlap=tdup, drop_control_identical=same_drop, ok=bool(ok))


TESTS = dict(zeta_range=t_zeta_range, zeta_boxes=t_zeta_boxes, zeta0_cells=t_zeta0_cells, o2_cells=t_o2_cells,
             o2_contain=t_o2_contain, o2_cover=t_o2_cover, cover=t_cover)


def main():
    names = sys.argv[1:] or list(TESTS)
    res = {}
    for nm in names:
        c0 = time.process_time()
        res[nm] = TESTS[nm]()
        res[nm]['cpu_s'] = time.process_time() - c0
        print(nm, json.dumps(res[nm], default=float), flush=True)
    res['all_ok'] = bool(all(r['ok'] for r in res.values() if isinstance(r, dict)))
    fn = 'wdself2.json' if not sys.argv[1:] else 'wdself2_%s.json' % '_'.join(names)
    json.dump(res, open(os.path.join(HERE, 'out', fn), 'w'), indent=1, default=float)
    print('ALL OK' if res['all_ok'] else 'FAILURES', flush=True)


if __name__ == '__main__':
    main()
