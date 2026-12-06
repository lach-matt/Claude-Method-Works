"""RIG-S3-A2: validation of order2.py (item 2) and lf3.py (items 3, 4, 6) against the program's own float code and against
the chapter's definitions.  usage: val_o2.py SEED [NCELL]
(1) points (degenerate cells, tensor grid incl. x = +-0.9995): order2's enclosures against progfloat.py (g0's geom.py:
    frame Riemann, the program's Rcal, C_(.1), HS of pointx.extra; |D^2 T| from exact jets; |D^k K_ab| from central
    differences of the rotation fields in (x, phi1, phi2), so a tolerance of 1e-5 there); lf3's k_dir, k_X, K_rec^r against
    the program's SD_KDIR (bisection), SD_LZ and KRR (levelJ.py 245-255, 750-752); the program's estimates DZ2 =
    HS max(nX, Kmax) (levelJ.py:90) and frak z' (levelJ.py:771-773, with the record constants DZ1, ZT) against the proved
    pointwise values.
(2) cells: random cells of two sizes, the point enclosures at a 3 x 3 x 3 grid inside each within the cell's."""
import sys, json, time, numpy as np
import cells as CL, cells3 as C3, tmk as TK, order2 as O2, lf3, progfloat as PF
SEED = int(sys.argv[1]); NC = int(sys.argv[2]) if len(sys.argv) > 2 else 6
TK.set_order(3)
bg = CL.Background(SEED)
DZ1 = {1: 2.19, 2: 1.78}[SEED]; ZT = {1: 1.41, 2: 0.93}[SEED]
H = '1e-4'
res = dict(seed=SEED, h=H)
T0 = time.time()
tg = CL.snap(np.array([-0.97, -0.3, 0.4, 0.93])); sg = CL.snap(np.array([-0.95, 0.1, 0.999]))
xg = CL.snap(np.array([-0.9995, -0.6, -0.05, 0.05, 0.5, 0.9995]))
boxes = np.array([[[t, t], [s, s], [x, x]] for t in tg for s in sg for x in xg])
F, (Ut, Vt, Xt) = C3.cell_jets_tmk_shared(bg, boxes, 2)
B = O2.cell_bounds2(bg, boxes, F=(F, (Ut, Vt, Xt)))
I3 = lf3.item3(F, Xt, Ut)
I4 = lf3.item4(I3, B, H, 'opt'); I4c = lf3.item4(I3, B, H, 1.0)
print('enclosures %.0fs' % (time.time() - T0), flush=True)
g = PF.geom_points(tg, sg, xg, SEED)
rc, c1 = PF.rhat_c1(g)
hs = np.sqrt(np.sum(g['Rf'] ** 2, axis=(1, 2, 3, 4)))
def cont(v, ul, tol):
    up, lo = ul
    return int(np.sum((v <= up * (1 + tol) + 1e-300) & (v >= lo * (1 - tol) - 1e-300)))
def rdev(v, ul):
    return float(np.max(np.abs(0.5 * (ul[0] + ul[1]) - v) / np.maximum(np.abs(v), 1e-300)))
pts = dict(n=len(boxes))
for nm, v, tol in (('Rcal', rc, 1e-9), ('C1', c1, 1e-9), ('HS', hs, 1e-9)):
    pts[nm] = dict(contained=cont(v, B[nm], tol), rel_dev=rdev(v, B[nm]), width=float(np.max((B[nm][0] - B[nm][1]) / B[nm][0])))
_, dT, ddT = PF.field_norms(g, 'T')
pts['DT'] = dict(contained=cont(dT, B['DT'], 1e-9), rel_dev=rdev(dT, B['DT']))
pts['DDT'] = dict(contained=cont(ddT, B['DDT'], 1e-9), rel_dev=rdev(ddT, B['DDT']))
rng = np.random.default_rng(7 + SEED)
p1 = rng.uniform(0, 2 * np.pi, len(g['x'])); p2 = rng.uniform(0, 2 * np.pi, len(g['x']))
s1 = dT ** 2; s2 = ddT ** 2; sK1 = 0; sK2 = 0
mx2 = ddT.copy()
for nm in ('K12', 'K34', 'K13', 'K14', 'K23', 'K24'):
    _, d1, d2 = PF.field_norms(g, nm, p1, p2)
    s1 = s1 + d1 ** 2; s2 = s2 + d2 ** 2; sK1 = sK1 + d1 ** 2; sK2 = sK2 + d2 ** 2
    if nm in ('K12', 'K34'): mx2 = np.maximum(mx2, d2)
om = np.zeros(len(g['x']))
for a in range(4):
    for b in range(4):
        q1 = np.full(len(g['x']), a * np.pi / 4); q2 = np.full(len(g['x']), b * np.pi / 4)
        for nm in ('K13', 'K14', 'K23', 'K24'):
            om = np.maximum(om, PF.field_norms(g, nm, q1, q2)[2])
mx2 = np.maximum(mx2, om)
xi = np.abs(g['x']) < 0.95                    # central differences in x need room; the axis points are checked by the cells
for nm, v in (('sumDZ2', s1), ('sumDDZ2', s2), ('sumDK2', sK1), ('sumDDK2', sK2), ('DDZmax', mx2)):
    pts[nm] = dict(contained_interior=cont(v[xi], (B[nm][0][xi], B[nm][1][xi]), 1e-5), n_interior=int(xi.sum()), rel_dev=rdev(v[xi], (B[nm][0][xi], B[nm][1][xi])))
pts['frame_dev_max'] = float(B['frame_dev'][0].max())
# the program's estimates against the proved pointwise values
Kmax = g['R'] * np.maximum.reduce([np.exp(-(g['P'] + g['Q'])), np.exp(g['P']), np.exp(g['Q'])])
nX = 2 * np.sqrt(g['c'] * g['E2W'])
DZ2p = hs * np.maximum(nX, Kmax)
q = lambda a: [float(v) for v in np.quantile(a, [0, 0.1, 0.5, 0.9, 1])]
pts['DZ2_program_over_proved_DDZmax'] = q(DZ2p / B['DDZmax'][0])
z1p = 3 * np.sqrt(ZT ** 2 + 6 * DZ1 ** 2); z2p = np.sqrt(7) * 2 * DZ2p
pts['zp_program_over_proved'] = q(np.sqrt(z1p ** 2 + z2p ** 2) / B['zp'][0])
pts['z1p_program_over_proved'] = q(z1p / B['z1p'][0]); pts['z2p_program_over_proved'] = q(z2p / B['z2p'][0])
pts['DT_over_ZT'] = q(B['DT'][0] / ZT); pts['DZmax_over_DZ1'] = q(B['DZmax'][0] / DZ1)
# lf3 against the program's forms
Pd = lf3.prog_item3(tg, sg, xg, SEED)
trM = g['R'] ** -2 * (np.exp(2 * (g['P'] + g['Q'])) + np.exp(-2 * g['P']) + np.exp(-2 * g['Q']))
KD, LZ = lf3.prog_kdir(Pd, trM)
KRR = lf3.prog_krr(Pd['nX'], Pd['lamM'], float(H))
pts['kdir'] = dict(contained=cont(KD, I3['kdir'], 1e-9), rel_dev=rdev(KD, I3['kdir']))
pts['kX'] = dict(contained=cont(LZ, I3['kX'], 1e-9), rel_dev=rdev(LZ, I3['kX']))
pts['Krecr'] = dict(contained=cont(KRR, I4['Krecr'], 1e-9), rel_dev=rdev(KRR, I4['Krecr']))
pts['lambarM'] = dict(contained=cont(Kmax ** 2, I3['lambarM'], 1e-9), rel_dev=rdev(Kmax ** 2, I3['lambarM']))
# item 6: k_(gam par)(beta, lam) against the program's k_gam, k_par and k~_gam = 1 + kap'/c (levelJ.py's SD_KG, SD_KPAR)
for (be, la) in ((1.0, 1.0), (3.0, 0.2)):
    KG = lf3.kgp(F, Xt, Ut, be, la)
    a_ = be * Pd['SD_KG']; d_ = la * Pd['SD_KPAR']; s2_ = be * la * (Pd['SD_KG'] - (1 + 0.01 / Pd['P']['c'])) * Pd['SD_KPAR']
    v_ = 0.5 * (a_ + d_) + np.sqrt(0.25 * (a_ - d_) ** 2 + np.maximum(s2_, 0))
    pts['kgp_%g_%g' % (be, la)] = dict(contained=cont(v_, KG, 1e-9), rel_dev=rdev(v_, KG),
                                       over_sum=q(KG[0] / (be * Pd['SD_KG'] + la * Pd['SD_KPAR'])))
# K_sharp^u at the equaliser equals K_rec^r; at u = 1 it is k_sharp K_rec
KS = np.sqrt(1 + (2 + np.sqrt(2) * float(H)) ** 2 / (1 - float(H)) ** 2)
Krec = np.maximum(1 / nX, 1 / np.sqrt(Pd['lamM']))
pts['Ksharp_u1_over_ksharpKrec'] = q(I4c['Ksharp'][0] / (KS * Krec))
pts['Ksharp_opt_over_Krecr'] = q(I4['Ksharp'][0] / KRR)
pts['ups_opt'] = q(0.5 * (I4['ups'][0] + I4['ups'][1]))
for nm in ('kGam', 'z1u', 'z2u', 'rsharp'):
    pts[nm + '_opt_vs_u1'] = q(I4[nm][0] / I4c[nm][0])
res['points'] = pts
print(json.dumps(pts, indent=None), flush=True)
print('points %.0fs' % (time.time() - T0), flush=True)

# (2) cells
res['cells'] = {}
NM = [k for k in O2.NAMES_O2 if k not in ('DDZK', 'DDZK_lo', 'frame_dev', 'DZmax', 'K2max', 'DDK12', 'DDK34')]
L3 = ('kdir', 'kX', 'kv', 'kl', 'lambarM', 'trM')
L4 = ('Krecr', 'Ksharp', 'kGam', 'z1u', 'z2u', 'rsharp')
for (dt, ds, dx) in [(1 / 32, 1 / 32, 1 / 16), (1 / 128, 1 / 128, 1 / 64)]:
    bx = []
    for _ in range(NC):
        t0 = CL.snap(rng.uniform(-1, 1 - dt)); s0 = CL.snap(rng.uniform(-1, 1 - ds)); x0 = CL.snap(rng.uniform(-1, 1 - dx))
        if x0 < 0 < x0 + dx: x0 = CL.snap(-dx)
        bx.append([[float(t0), float(t0 + dt)], [float(s0), float(s0 + ds)], [float(x0), float(x0 + dx)]])
    bx = np.array(bx)
    t1 = time.time()
    Fc, ucx = C3.cell_jets_tmk_shared(bg, bx, 2)
    Bc = O2.cell_bounds2(bg, bx, F=(Fc, ucx)); I3c = lf3.item3(Fc, ucx[2], ucx[0]); I4cc = lf3.item4(I3c, Bc, H, 'opt')
    tc = time.time() - t1
    viol = {}; widths = {}
    for i, b in enumerate(bx):
        gr = [CL.snap(np.linspace(b[a, 0], b[a, 1], 3)) for a in range(3)]
        pb = np.array([[[t, t], [s, s], [x, x]] for t in gr[0] for s in gr[1] for x in gr[2]])
        Fp, upx = C3.cell_jets_tmk_shared(bg, pb, 2)
        Bp = O2.cell_bounds2(bg, pb, F=(Fp, upx)); I3p = lf3.item3(Fp, upx[2], upx[0]); I4p = lf3.item4(I3p, Bp, H, 'opt')
        for src_c, src_p, names in ((Bc, Bp, NM), (I3c, I3p, L3), (I4cc, I4p, L4)):
            for k in names:
                bad = np.any(src_p[k][1] > src_c[k][0][i] * (1 + 1e-9) + 1e-300) or np.any(src_p[k][0] < src_c[k][1][i] * (1 - 1e-9) - 1e-300)
                viol[k] = viol.get(k, 0) + int(bad)
                widths.setdefault(k, []).append(float((src_c[k][0][i] - src_c[k][1][i]) / max(src_c[k][0][i], 1e-300)))
    key = 'dt=%g ds=%g dx=%g' % (dt, ds, dx)
    res['cells'][key] = dict(n=NC, time_s=tc, violations={k: v for k, v in viol.items() if v}, n_checked=len(viol),
                             rel_width_median={k: float(np.median(v)) for k, v in widths.items()})
    print(key, json.dumps(res['cells'][key]), flush=True)
json.dump(res, open('val_o2_s%d.json' % SEED, 'w'), indent=1)
print('done %.0fs' % (time.time() - T0))
