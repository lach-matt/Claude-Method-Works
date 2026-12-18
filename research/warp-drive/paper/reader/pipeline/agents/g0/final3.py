"""G0b re-evaluation (computed): level 0 and level 3 with the careful commutator data of lvl3b.py, single and weighted
closing, u* sweep.  usage: final2.py SOURCE PARJSON  (SOURCE as in final.py; PARJSON: json with zeroth-order weights per u*,
or 'opt' to optimise them here).  Grid 48 x 37 x 15 (t, sigma Lobatto; x Gauss)."""
import sys, json, time, numpy as np
import sources as S, lemmaF as LF, drive0 as D0, lvl3, lvl3b, gconst, final as FN, evalapp as EA

src = sys.argv[1]; parsrc = sys.argv[2]; tag = sys.argv[3]; GZ = float(sys.argv[4]); CDB = sys.argv[5] if len(sys.argv) > 5 else None
NT, NS, NX = 48, 37, 15
USTARS = (-2.0, -1.5, -1.3, -1.2, -1.1)
MUS = (1e-2, 1e-3, 1e-4, 1e-5, 1e-6, 0.0)
a = np.array([0.5, 0.5, 0, 0, 0]); D2 = np.diag([0.5, 0.5, 1, 1, 0]); FORM = 0.5 * (np.outer(a, a) + D2); AA = np.outer(a, a)

def build():
    if src.startswith('appD:'):
        Z = np.load(src[5:]); ch = S.Chart(-10.0, -1.1, 0.5, 3.5)
        return S.approx_from_cheb({k: Z[k] for k in Z.files}, ch, EA.nodes(NT), EA.nodes(NS), EA.gauss(NX), 3)
    raise SystemExit('unknown source')

t0 = time.time()
F, U, V, X = build()
geo_all = LF.pointwise(F, U, V, X, N=2, full=True)
cdo_all = lvl3.commutator_data(F, U, V, X, N=3)          # K_rec, lamM for C_S
cdb_all = dict(np.load(CDB)) if CDB else lvl3b.commutator_data_b(F, U, V, X)
Fs = S.seed(U, V, X, 2)
print('[%s] geometry + careful commutator data %.0f s' % (tag, time.time() - t0), flush=True)
if not CDB:
    np.savez('cdb_%s.npz' % tag, **{k: v for k, v in cdb_all.items()})
u = U[:, 0, 0]; v = V[0, :, 0]
pars = json.load(open(parsrc)) if parsrc != 'opt' else {}
res = {}
for ust in USTARS:
    iu = np.nonzero(u <= ust + 1e-9)[0]; jv = np.arange(len(v))
    geo = FN.restrict(geo_all, iu, jv)
    sub = lambda d: {k: (val.reshape(U.shape)[np.ix_(iu, jv)].ravel() if isinstance(val, np.ndarray) and val.size == U.size else val) for k, val in d.items()}
    cdo, cdb = sub(cdo_all), sub(cdb_all)
    Ur, Vr = U[np.ix_(iu, jv)], V[np.ix_(iu, jv)]
    Rs = Fs['R'].val[np.ix_(iu, jv)]; Rsv = Fs['R'].deriv_value((0, 1, 0))[np.ix_(iu, jv)]; Rsu = Fs['R'].deriv_value((1, 0, 0))[np.ix_(iu, jv)]
    key = '%.2f' % ust
    if key in pars:
        p = np.array(pars[key]['par'])
    else:
        p, _ = D0.optimise(geo, Ur, Vr, Rs, Rsv, Rsu, u[iu], v, par0=np.array([0.008, -0.015, 2.844, 2.153, -0.016, 0.033]), iters=40)
    zL, zLb = D0.weights(p, Ur, Vr, Rs); k_i, k_o, e_i, e_o, l_v, l_u = p
    args = (zL.ravel(), zLb.ravel(), (zL * (-e_i * Rsv / Rs - l_v)).ravel(), (zLb * (-e_o * Rsu / Rs - l_u)).ravel())
    O2, nX = geo['O2'], geo['nX']
    def lp(B, Eo, Ei):
        ar = LF.ray_rates(B, Eo, Ei, D0.TS).reshape((len(D0.TS),) + Ur.shape).max(axis=3)
        a_o, a_i, A, Bv = LF.lp_rates(ar, D0.TS, u[iu], v)
        return a_o, a_i, A, Bv
    BV, Eo, Ei = LF.assemble(geo, *args, full=False)
    _, _, A0, B0 = lp(BV, Eo, Ei)
    BS, Eo, Ei = LF.assemble(geo, *args, full=True)
    row = dict(par=list(p), L0=(A0 + B0) / np.log(10) + np.log10(2))
    # same-level: careful (cs) and the old crude (Krec pitot) for comparison; and the no-orbit-leaf diagnostic
    same = 2 * O2 * nX * cdb['cs']; same_n = 2 * O2 * nX * cdb['csn']
    old = 2 * O2 * nX * cdo['Krec'] * cdo['pitot']
    q = np.maximum(nX, np.sqrt(cdb['lamM'])) * np.maximum(1 / nX, 1 / np.sqrt(cdb['lamM']))
    kL = cdb['dpi'] * q + 2 * GZ * cdb['pitot'] * np.maximum(1 / nX, 1 / np.sqrt(cdb['lamM']))
    cross_g = 2 * O2 * nX * (cdb['P1'] + 2 * kL)
    cross_0 = 2 * O2 * nX * 0.5 * 1.5 * cdb['P0']
    sh = Ur.shape
    G0 = gconst.gq(u[iu], v, O2.reshape(sh).min(axis=2), geo['c'].reshape(sh)[:, :, 0], F['R'].val[np.ix_(iu, jv)].min(axis=2),
                   cdo['Krec'].reshape(sh).max(axis=2), cdo['lamM'].reshape(sh).min(axis=2), zLb[:, :, 0])
    for name, sl_coef in (('old_same', old), ('same', same), ('same_noOL', same_n)):
        B = BS + sl_coef[:, None, None] * FORM[None]
        _, _, A, Bv = lp(B, Eo, Ei)
        row[name] = (A + Bv) / np.log(10) + np.log10(2)
    rows = []
    for mu in MUS:
        B = BS + same[:, None, None] * FORM[None] + np.sqrt(mu) * (cross_g[:, None, None] * FORM[None] + cross_0[:, None, None] * AA[None])
        B[:, 4, 4] += np.sqrt(mu) * cross_0
        a_o, a_i, A, Bv = lp(B, Eo, Ei)
        g = gconst.gq(u[iu], v, O2.reshape(sh).min(axis=2), geo['c'].reshape(sh)[:, :, 0], F['R'].val[np.ix_(iu, jv)].min(axis=2),
                      cdo['Krec'].reshape(sh).max(axis=2), cdo['lamM'].reshape(sh).min(axis=2), zLb[:, :, 0], a_o, a_i)
        fac = mu ** -1.5 if mu > 0 else 1.0
        lF = (A + Bv) / np.log(10) + np.log10(2)
        rows.append(dict(mu=mu, L3=lF, FG=np.log10(g['F2'] * g['G'] * fac), M1=np.log10(4 * g['F2'] * g['G'] * fac),
                         Mw=np.log10(4 * np.sqrt(2) * g['cNL'] * g['SFNL'] * fac), G=g['G']))
    pos = [r for r in rows if r['mu'] > 0]
    row['rows'] = rows; row['best_FG'] = min(pos, key=lambda r: r['FG']); row['best_Mw'] = min(pos, key=lambda r: r['Mw']); row['floor'] = rows[-1]
    res[key] = row
    b = row['best_FG']; bw = row['best_Mw']; fl = row['floor']
    print('[%s] u* = %.2f: L0 %.2f | L3 same: old %.2f careful %.2f (no orbit-leaf %.2f) | L3 full best mu %g: F3^2 %.2f, F3^2G %.2f, M1 %.2f; Mw %.2f (mu %g) | floor F3^2G %.2f Mw %.2f'
          % (tag, ust, row['L0'], row['old_same'], row['same'], row['same_noOL'], b['mu'], b['L3'], b['FG'], b['M1'], bw['Mw'], bw['mu'], fl['FG'], fl['Mw']), flush=True)
json.dump(res, open('final3_%s.json' % tag, 'w'), indent=1, default=float)
