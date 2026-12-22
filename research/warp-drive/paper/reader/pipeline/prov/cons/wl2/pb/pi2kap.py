"""PORT-B item 5 (Pi2) and the kappa_0 part of item 4, per cell of the order-1 tables (sup_sSEED_DOM_o1.npz, the cells the
tables already use; their Ddg, DT and nT are TMK enclosures over each cell).

Pi2: the transport pairs of lem:tl5-hfomega-transport (chapter 87 at de68ec5d, 11143-11148), for an integer 1 <= r <= 4 and
a weight u > 0,
    pair 1: (c0, c1) = (u + 2 r^2 u^-1 |D d_gam|^2, 2 u^-1),     pair 2: (c0, c1) = (u + 2 r |D d_gam|, u^-1),
used with r = 3 for the options of Y_(o,t) and with r = 2 inside Y^Omega_(2,t) (lem:tl5-hfomega-mixed, 11225-11236).
U_Omega: the evaluator's set SH_UGS (levelM_dz 351: 97 constants exp(linspace(log 0.01, log 1e5, 97))); every positive
constant is a positive continuous function on D-bar, so any such set is admissible.  Per cell and u, c0 in [lo, up] from
the cell's enclosure of |D d_gam| (outward rounding), c1 = 2/u or 1/u rounded outward.  The closed form is c0(u, r, pair, D)
below; the per-cell numbers are its values on the cell's enclosure of D (nondecreasing in D, so the ends of D give the
ends of c0).  Evaluator: levelM_dz 1906-1909 (r = 3: u + 18 D^2/u, 2/u; u + 6 D + 6 LG, 1/u) and 2095-2097 (r = 2: u +
8 D^2/u, 2/u; u + 4 D + 4 LG, 1/u): the same pairs, with 2 r l_gam (LG = P21LG) added to the second pair's c0 (the text's
pair has none: the forms are constant along the curves in the proof) and D = Ddv + kap Ddu (a triangle bound of |D d_gam|).

kappa_0 (def:tl5-hf-constants, 87:4613): kappa_0 := (sqrt5 + 1/2)|T| g0^2 + |D T| + (1/2)|div T| + (sqrt5 + 1/2) frak-d |T|,
g0 = sqrt5 + 1/4.  With |div T| <= sqrt5 |D T| (the trace over the five-dimensional frame), frak-d <= 4 max |omega| and
|omega| <= |D T|/|T| (NOTES.md 06:40), kappa_0 <= (sqrt5 + 1/2) g0^2 |T| + (3 + (9/2) sqrt5) |D T|, which per cell is
bounded by the enclosures of |T| (nT) and |D T| (DT).  Evaluator float: levelM_dz 412 (progx.kap0, with its float div T and
frak-d = 4 omop).

usage: pi2kap.py SEED DOM [NODES]"""
import sys, os, json, math, time
import numpy as np

U = 2.0 ** -53
SH_UGS = np.exp(np.linspace(math.log(0.01), math.log(1e5), 97))
S5 = math.sqrt(5.0)


def rup(x, k=4): return np.asarray(x, float) * (1 + k * U) + 1e-300
def rdn(x, k=4): return np.maximum(np.asarray(x, float) * (1 - k * U) - 1e-300, 0.0)


# ------------------------------------------------------------------ Pi2
def c0(u, r, pair, D):
    """the closed form (float)"""
    return u + 2 * r * r * D * D / u if pair == 1 else u + 2 * r * D


def c1(u, pair):
    return (2.0 if pair == 1 else 1.0) / u


def c0_encl(u, r, pair, Dup, Dlo):
    """(upper, lower) of c0 over D in [Dlo, Dup] (c0 nondecreasing in D >= 0)"""
    if pair == 1:
        return rup(u + rup(2 * r * r * rup(Dup * Dup, 1) / u, 3), 1), rdn(u + rdn(2 * r * r * rdn(Dlo * Dlo, 1) / u, 3), 1)
    return rup(u + rup(2 * r * Dup, 1), 1), rdn(u + rdn(2 * r * Dlo, 1), 1)


def c1_encl(u, pair):
    return rup(c1(u, pair), 1), rdn(c1(u, pair), 1)


def evaluator_pairs(u, r, D, LG=0.0):
    """levelM_dz 1907 (r = 3) and 2096 (r = 2), transcribed: [(cA, cB) for fm = 1, 2]"""
    if r == 3:
        return [(u + 18 * D ** 2 / u, 2.0 / u), (u + 6 * D + 6 * LG, 1.0 / u)]
    if r == 2:
        return [(u + 8 * D ** 2 / u, 2.0 / u), (u + 4 * D + 4 * LG, 1.0 / u)]
    raise ValueError(r)


def selftest_pi2(n=20000, seed=9):
    rng = np.random.default_rng(seed)
    D = np.exp(rng.uniform(-6, 3, n)); u = np.exp(rng.uniform(math.log(0.01), math.log(1e5), n))
    out = {}
    worst = 0.0
    for r in (2, 3):
        ev = evaluator_pairs(u, r, D)
        for pair in (1, 2):
            a, b = ev[pair - 1]
            worst = max(worst, float(np.max(np.abs(c0(u, r, pair, D) / a - 1))), float(np.max(np.abs(c1(u, pair) / b - 1))))
    assert worst < 1e-15
    out['evaluator_pairs'] = 'c0, c1 = levelM_dz 1907 (r = 3) and 2096 (r = 2) with LG = 0, to %.1e' % worst
    # negative control: 2 r in place of 2 r^2 in the first pair is rejected by the same comparison
    bad = int(np.sum(np.abs((u + 2 * 3 * D * D / u) / evaluator_pairs(u, 3, D)[0][0] - 1) > 1e-12))
    assert bad > 0
    out['neg_2r_for_2r2'] = 'first pair with 2 r: rejected at %d of %d' % (bad, n)
    # enclosure: c0 over random D in [Dlo, Dup] lies in the enclosure; negative: ends swapped
    Dlo = D; Dup = D * np.exp(rng.uniform(0, 1, n)); Dx = Dlo + (Dup - Dlo) * rng.uniform(0, 1, n)
    miss = 0; miss_neg = 0
    for r in (1, 2, 3, 4):
        for pair in (1, 2):
            up, lo = c0_encl(u, r, pair, Dup, Dlo)
            v = c0(u, r, pair, Dx)
            miss += int(np.sum((v > up) | (v < lo)))
            upn, lon = c0_encl(u, r, pair, Dlo, Dlo)
            miss_neg += int(np.sum(v > upn))
    assert miss == 0 and miss_neg > 0
    out['enclosure'] = 'c0 at random D in [Dlo, Dup] inside its enclosure: %d misses of %d (r = 1..4, both pairs)' % (miss, 8 * n)
    out['neg_lower_end_as_upper'] = 'the enclosure formed with Dlo for Dup misses %d of %d' % (miss_neg, 8 * n)
    # monotone in D, c1 positive, both nonincreasing / pair 1 below pair 2 in c0 iff u > r D
    for r in (1, 2, 3, 4):
        assert np.all(c0(u, r, 1, D * 1.5) >= c0(u, r, 1, D)) and np.all(c0(u, r, 2, D * 1.5) >= c0(u, r, 2, D))
        k = c0(u, r, 1, D) < c0(u, r, 2, D)
        assert np.all(k == (u > r * D)) or np.sum(k != (u > r * D)) < 1e-4 * n
    out['crossing'] = 'c0 of pair 1 < c0 of pair 2 exactly when u > r |D d_gam| (pair 2 has the smaller c1 always)'
    return out


# ------------------------------------------------------------------ kappa_0
def kap0_consts():
    """A >= (sqrt5 + 1/2) g0^2, B >= 3 + (9/2) sqrt5 (sqrt correctly rounded: rounded up by one ulp)"""
    s5 = math.nextafter(S5, math.inf)
    A = float(rup((s5 + 0.5) * (s5 + 0.25) ** 2, 6)); B = float(rup(3 + 4.5 * s5, 3))
    return A, B


def kap0_up(nT_up, DT_up):
    A, B = kap0_consts()
    return rup(A * nT_up + B * DT_up, 3)


def selftest_kap0(n=20000, seed=10):
    """the bound form >= the definition's value for every field obeying the three inequalities, and the evaluator's float
    form (levelM_dz 412) equals the definition (with frak-d as given); negative: dropping the 4 of frak-d <= 4 max|omega|
    is caught on fields at that bound"""
    rng = np.random.default_rng(seed)
    nT = np.exp(rng.uniform(-3, 2, n)); DT = np.exp(rng.uniform(-4, 2, n))
    divT = S5 * DT * rng.uniform(-1, 1, n); om = DT / nT * rng.uniform(0, 1, n); fd = 4 * om * rng.uniform(0, 1, n)
    g0 = S5 + 0.25
    kdef = (S5 + 0.5) * nT * g0 ** 2 + DT + 0.5 * np.abs(divT) + (S5 + 0.5) * fd * nT
    assert np.all(kap0_up(nT, DT) >= kdef)
    import progx as PXF
    kev = PXF.kap0(dict(nX=nT, DT=DT, divT=divT, frakd=fd))
    dev = float(np.max(np.abs(kev / kdef - 1)))
    assert dev < 1e-14
    fd_edge = 4 * DT / nT; divT_e = S5 * DT
    ke = (S5 + 0.5) * nT * g0 ** 2 + DT + 0.5 * divT_e + (S5 + 0.5) * fd_edge * nT
    A, _ = kap0_consts()
    Bwrong = 1 + S5 / 2 + (S5 + 0.5)                          # without the 4
    bad = int(np.sum(A * nT + Bwrong * DT < ke))
    assert bad > 0
    return dict(bound='kappa_0 <= A |T| + B |DT|, A = (sqrt5 + 1/2) g0^2 = %.15g, B = 3 + 4.5 sqrt5 = %.15g: 0 violations in %d '
                      'random fields obeying the three inequalities' % (A, kap0_consts()[1], n),
                evaluator='levelM_dz 412 = the definition at the same fields to %.1e' % dev,
                neg_without_4='B without the 4 of frak-d <= 4 max|omega|: below the definition at %d of %d fields at the bound' % (bad, n))


# ------------------------------------------------------------------ per case
def run(seed, dom, nnodes=1500):
    import progx as PXF
    T0 = time.time()
    z = np.load('sup_s%d_%s_o1.npz' % (seed, dom))
    names = [str(s) for s in z['names']]
    bx = z['boxes']; up = {k: z['up'][i] for i, k in enumerate(names)}; lo = {k: z['lo'][i] for i, k in enumerate(names)}
    n = len(bx)
    res = dict(case=[seed, dom], cells=n, table='sup_s%d_%s_o1.npz' % (seed, dom))
    # kappa_0 per cell
    k0u = kap0_up(up['nT'], up['DT'])
    res['kap0_cells'] = dict(min=float(k0u.min()), median=float(np.median(k0u)), max=float(k0u.max()))
    # Pi2 per cell: the closed form on the enclosure of |D d_gam|
    Du, Dl = up['Ddg'], np.maximum(lo['Ddg'], 0.0)
    res['Ddg_cells'] = dict(up_max=float(Du.max()), up_median=float(np.median(Du)), lo_min=float(Dl.min()),
                            rel_width_median=float(np.median((Du - Dl) / np.maximum(Du, 1e-300))))
    pairs_sum = {}
    for r in (2, 3):
        for pair in (1, 2):
            c0u = np.empty((n, len(SH_UGS))); c0l = np.empty((n, len(SH_UGS)))
            for j, u in enumerate(SH_UGS):
                c0u[:, j], c0l[:, j] = c0_encl(u, r, pair, Du, Dl)
            assert np.all(c0l <= c0u)
            pairs_sum['r%d_pair%d' % (r, pair)] = dict(c0_up_at_u_min=float(c0u[:, 0].max()), c0_up_max_over_cells_and_U=float(c0u.max()),
                                                    c0_rel_width_median=float(np.median((c0u - c0l) / c0u)))
    # where pair 1's c0 is below pair 2's, per cell (proved on the whole cell when u > r Dup; pair 2 below when u < r Dlo)
    res['pairs'] = pairs_sum
    res['pair1_below_pair2_proved_frac'] = {('r%d' % r): float(np.mean(SH_UGS[None, :] > r * Du[:, None])) for r in (2, 3)}
    res['pair2_below_pair1_proved_frac'] = {('r%d' % r): float(np.mean(SH_UGS[None, :] < r * Dl[:, None])) for r in (2, 3)}
    np.savez_compressed('pi2_s%d_%s.npz' % (seed, dom), boxes=bx, Ddg_up=Du, Ddg_lo=Dl, U=SH_UGS, kap0_up=k0u)
    # nodes: the evaluator's grid
    tg, sg, xg = PXF.egrid()
    cg = PXF.cell_grid(bx, tg, sg, xg)
    q = PXF.nodes(seed, tg, sg, xg)
    ci = np.concatenate([np.full(len(c), i) for i, c in enumerate(cg)]).astype(int); ni = np.concatenate(cg).astype(int)
    kev = PXF.kap0(q)
    r_ = k0u[ci] / kev[ni]
    neg1 = kap0_up(lo['nT'], lo['DT'])[ci] < kev[ni]
    res['kap0_nodes'] = dict(pairs=len(ci), viol=int(np.sum(r_ < 1)), cell_over_float=[float(r_.min()), float(np.median(r_)), float(r_.max())],
                             neg_lower_ends_viol=int(neg1.sum()),
                             float_bound_form_ge_float=int(np.sum(kap0_up(q['nX'], q['DT']) >= kev)) == len(kev),
                             float_bound_over_def=[float(np.min(kap0_up(q['nX'], q['DT']) / kev)), float(np.max(kap0_up(q['nX'], q['DT']) / kev))])
    # Pi2 at nodes: the evaluator's float D = Ddv + kap Ddu against the cell's enclosure, and thin enclosures of |D d_gam|
    Dev = q['Ddv'] + 0.01 * q['Ddu']
    res['Ddg_nodes_evaluator'] = dict(pairs=len(ci), cell_up_lt_evaluator_D=int(np.sum(Du[ci] < Dev[ni])),
                                      cell_up_over_evaluator_D=[float(np.min(Du[ci] / Dev[ni])), float(np.median(Du[ci] / Dev[ni])), float(np.max(Du[ci] / Dev[ni]))])
    rng = np.random.default_rng(12)
    allnodes = np.unique(ni)
    pick = np.sort(rng.choice(allnodes, size=min(nnodes, len(allnodes)), replace=False))
    it, isg, ix = np.unravel_index(pick, (len(tg), len(sg), len(xg)))
    pts = np.stack([np.stack([tg[it], tg[it]], 1), np.stack([sg[isg], sg[isg]], 1), np.stack([xg[ix], xg[ix]], 1)], 1)
    import cells as CL, tmk as TK, tier2g as TG
    TK.set_order(3)
    bg = CL.Background(seed)
    Tu, Tl = [], []
    for b0 in range(0, len(pts), 256):
        T2b = TG.cell_bounds(bg, pts[b0:b0 + 256], N=1)
        Tu.append(T2b['Ddg'][0]); Tl.append(T2b['Ddg'][1])
    Tu, Tl = np.concatenate(Tu), np.concatenate(Tl)
    m = np.isin(ni, pick); pos = np.searchsorted(pick, ni[m])
    cU = Du[ci[m]]
    res['Ddg_nodes_thin'] = dict(nodes=len(pick), pairs=int(m.sum()), viol_cell_lt_point_upper=int(np.sum(cU < Tu[pos])),
                                 cell_over_point=[float(np.min(cU / Tu[pos])), float(np.median(cU / Tu[pos])), float(np.max(cU / Tu[pos]))],
                                 point_rel_width=float(np.max((Tu - Tl) / Tu)),
                                 evaluator_D_over_point=[float(np.min(Dev[pick] / Tu)), float(np.median(Dev[pick] / Tu)), float(np.max(Dev[pick] / Tu))])
    # c0 at nodes: the cell enclosure >= c0 with the point's |D d_gam| (every u, r, pair), and the evaluator's c0 (LG = 0)
    v = 0; ev_ratio = []
    for r in (2, 3):
        for pair in (1, 2):
            for u in SH_UGS[::8]:
                cu, _ = c0_encl(u, r, pair, cU, cU)
                v += int(np.sum(cu < c0_encl(u, r, pair, Tu[pos], Tu[pos])[0]))
                ev_ratio.append(evaluator_pairs(u, r, Dev[pick])[pair - 1][0] / c0(u, r, pair, Tu))
    ev_ratio = np.concatenate(ev_ratio)
    res['c0_nodes'] = dict(viol=v, evaluator_c0_over_text_c0=[float(ev_ratio.min()), float(np.median(ev_ratio)), float(ev_ratio.max())])
    res['time_s'] = time.time() - T0
    return res


if __name__ == '__main__':
    out = dict(selftest_pi2=selftest_pi2(), selftest_kap0=selftest_kap0())
    print(json.dumps(out, indent=1), flush=True)
    if len(sys.argv) > 2:
        seed, dom = int(sys.argv[1]), sys.argv[2]
        nn = int(sys.argv[3]) if len(sys.argv) > 3 else 1500
        out['run'] = run(seed, dom, nn)
        print(json.dumps(out['run'], indent=1), flush=True)
        json.dump(out, open('pi2kap_s%d_%s.json' % (seed, dom), 'w'), indent=1)
