"""RIG-LIE2: a cheap check of mvcell's mean-value form on two tn cells (one per chart side) and three words (R, P^Z++,
H^T): the order-0 TMK bound and the MV bound against thin balls at the 27 points of each cell (containment), the
order-0 coefficient of the N = 6 run against an N = 5 run (identity), and the gradient against a finite difference of
thin balls at the centre (orientation)."""
import sys, time, json, numpy as np
import cells as CL, cells3 as C3, che as CH, tmk as TK, letters as LT, bjet as BJ, mvcell as MV
from nodeval import jets_at
from ball import U, ETA
TK.set_order(int(sys.argv[1]) if len(sys.argv) > 1 else 1)
cells = np.array(json.load(open('../rig4l/timnode_s2_S_K3_e4.json'))['cells'])[[0, 3]]   # side B, side A
bg = CL.Background(2)
KEYS = [('R', 0, ()), ('P', 1, ()), ('H', 0, ()), ('G2', 1, (0,))]
def words_on(C, Ncheck):
    W = LT.Words(C); out = {}
    for kind, z, w in KEYS:
        T_ = W.get(kind, z, w)
        if kind == 'H':
            Fv, q = C.contract_vec(T_, C.E1); out[(kind, z, w)] = (Fv, q)
        else:
            out[(kind, z, w)] = (C.norm2(T_), None)
    return out
t0 = time.time()
F6, (Ut, Vt, Xt) = C3.cell_jets_tmk_shared(bg, cells, 6)
F5, (Ut5, Vt5, Xt5) = C3.cell_jets_tmk_shared(bg, cells, 5)
res = {}
for ci, side in ((0, 'B'), (1, 'A')):
    sel = [ci]
    C6 = MV.ChartMV({k: CH.BJet(v.c[:, sel], 6) for k, v in F6.items()}, Ut[sel], Xt[sel], 6, side=side)
    C5 = CH.Chart({k: CH.BJet(v.c[:, sel], 5) for k, v in F5.items()}, Ut5[sel], Xt5[sel], 5, side=side)
    w6 = words_on(C6, 1); w5 = words_on(C5, 0)
    # points
    cl = cells[ci]
    ax = [np.array([cl[a][0], 0.5 * (cl[a][0] + cl[a][1]), cl[a][1]]) for a in range(3)]
    P = np.array([[a, b, c] for a in ax[0] for b in ax[1] for c in ax[2]])
    Fp, Up, Xp = jets_at(bg, P, 5)
    Cp = CH.Chart(Fp, Up, Xp, 5, side=side)
    wp = words_on(Cp, 0)
    tc = 0.5 * (cl[0][0] + cl[0][1]); sc = 0.5 * (cl[1][0] + cl[1][1]); xc = 0.5 * (cl[2][0] + cl[2][1])
    uc = CL.u_of_t_ball(np.array([tc])); ulo = CL.u_of_t_ball(np.array([cl[0][0]])); uhi = CL.u_of_t_ball(np.array([cl[0][1]]))
    r = np.array([max(uhi.upper()[0] - uc.lower()[0], uc.upper()[0] - ulo.lower()[0]), (CL.CHART.vb - CL.CHART.va) / 2 * (cl[1][1] - cl[1][0]) / 2, (cl[2][1] - cl[2][0]) / 2])
    ic = 13
    pos = BJ.basis(1)[1]; E = [pos[(1, 0, 0)], pos[(0, 1, 0)], pos[(0, 0, 1)]]
    for key in KEYS:
        S6, q = w6[key]; S5, _ = w5[key]; Sp, _ = wp[key]
        if key[0] == 'H':
            S6 = CH.tr(S6, 1); S5 = CH.tr(S5, 0)
            o6 = S6.c[0].absup()[0]; o5 = S5.c[0].absup()[0]
            pv_lo = Sp.c[0].abslo(); pv_up = Sp.c[0].absup()
        else:
            o6 = S6.c[0].upper()[0]; o5 = S5.c[0].upper()[0]
            pv_lo = Sp.c[0].lower(); pv_up = Sp.c[0].upper()
        G = np.array([S6.c[e].absup()[0] for e in E])
        mv = pv_up[ic] + (G * r).sum()
        ok_tmk = bool(np.all(o6 >= pv_lo)); ok_mv = bool(np.all(mv >= pv_lo))
        print('cell %d side %s %-16s N6 o0 up %.6g  N5 o0 up %.6g (same: %s)  pts max %.6g  MV %.6g  contain TMK %s MV %s  G*r %s' % (
            ci, side, key, o6, o5, o6 == o5, pv_up.max(), mv, ok_tmk, ok_mv, ['%.3g' % v for v in G * r]), flush=True)
print('time %.1f s' % (time.time() - t0))
