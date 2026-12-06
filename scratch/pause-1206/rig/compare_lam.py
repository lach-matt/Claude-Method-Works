"""RIG-S1 (computed): the exact graded quantities against the program's growth model (g0c/growthmodel.py on growth_sN.npz)
at the same nodes.  usage: compare_lam.py SEED 'PATTERN' GRID.npz [OUT.json]
(lamexc chunk files on the lattice GRID.npz, whose nodes are nodes of the growth grid; only the filled nodes are used)"""
import sys, math, json, numpy as np
sys.path.insert(0, '../g0'); sys.path.insert(0, '../g0c')
import growthmodel as GM, sources as S
import rigio as RIO

SEED = int(sys.argv[1]); PAT = sys.argv[2]; GR = sys.argv[3]; OUTJ = sys.argv[4] if len(sys.argv) > 4 else None
GZ = np.load('../g0c/growth_s%d.npz' % SEED); tgc, sgc, xgc = GZ['tg'], GZ['sg'], GZ['xg']
gq, gx, lq, lx = GM.sequences(GZ, 7, 1.0)
shc = (len(tgc), len(sgc), len(xgc))
kK = {}
for grp in ('T', 'E'):
    gK = GZ['gK_' + grp]
    kK[grp] = np.array([sum(math.comb(b, i) * 2 ** i * gK[b - i] for i in range(b + 1)) for b in range(6)])
lat, L, filled = RIO.lattice(PAT, GR)
tg, sg, xg = lat
it = np.array([int(np.argmin(np.abs(tgc - t))) for t in tg]); js = np.array([int(np.argmin(np.abs(sgc - s))) for s in sg])
ix = np.array([int(np.argmin(np.abs(xgc - x))) for x in xg])
assert np.allclose(tgc[it], tg) and np.allclose(sgc[js], sg) and np.allclose(xgc[ix], xg)
ch = S.Chart(-10.0, -1.1, 0.5, 3.5)
Ul = ch.u_of_t(tg)
M = np.broadcast_to(filled[:, :, None], (len(tg), len(sg), len(xg)))
DA = M & (Ul[:, None, None] <= -2.0 + 1e-9)
sel = lambda a: a.reshape(shc)[np.ix_(it, js, ix)]                             # growth arrays (npts) -> lattice
E = RIO.exact_graded(L)
SP = L['nP'].shape[3] - 1
out = {}
def stat(name, ex, mo):
    r = np.log10(np.maximum(ex, 1e-300) / np.maximum(mo, 1e-300))[M]
    d = dict(med=float(np.median(r)), q90=float(np.quantile(r, 0.9)), max=float(r.max()), min=float(r.min()),
             sup_all=float(np.log10(np.nanmax(np.where(M, ex, np.nan)) / np.nanmax(np.where(M, mo, np.nan)))),
             sup_DA=float(np.log10(np.nanmax(np.where(DA, ex, np.nan)) / np.nanmax(np.where(DA, mo, np.nan)))),
             exact_sup=float(np.nanmax(np.where(M, ex, np.nan))), model_sup=float(np.nanmax(np.where(M, mo, np.nan))))
    out[name] = d
    print('%-28s log10 exact/model: median %+.3f  q90 %+.3f  max %+.3f  min %+.3f | sup ratio all %+.3f  D_A %+.3f | sups %.3e / %.3e'
          % (name, d['med'], d['q90'], d['max'], d['min'], d['sup_all'], d['sup_DA'], d['exact_sup'], d['model_sup']))
# 0. checks: |pi^T|, the E quadrature against the growth file (exact there)
stat('check |pi^T| (gT_T[0])', L['piT'], sel(GZ['gT_T'][0]))
stat('check pi_E (gT_E[0])', L['piE'], sel(GZ['gT_E'][0]))
# 1. the rotation proxy: words of mixing letters only
for s in range(1, SP + 1):
    stat('rot T, b=%d (kK_T)' % s, L['nProt'][..., s, 0], sel(kK['T'][s]))
    stat('rot E grp, b=%d (kK_E)' % s, L['XgErot'][..., s], sel(kK['E'][s]))
    stat('rot E indiv max, b=%d (kK_E)' % s, L['nProt'][..., s, 1:].max(-1), sel(kK['E'][s]))
# 2. the model's sequences: sup over the words (grouped as the program) and the quadrature
for s in range(SP + 1):
    stat('X_s grp, s=%d (lx)' % s, E['Xg'][s], sel(lx[s]))
    stat('Lam_s quad, s=%d (lq)' % s, E['Qd'][s], sel(lq[s]))
    stat('ratio gx, s=%d' % s, E['gx'][s], sel(gx[s]))
    stat('ratio gq, s=%d' % s, E['gq'][s], sel(gq[s]))
# 3. Lam_k and Lam^R_k as levelG forms them (rD from the exact |D pi|), against the exact ones
pitot = np.sqrt(L['piT'] ** 2 + L['piE'] ** 2); dpi = np.sqrt(L['dpiT'] ** 2 + L['dpiE'] ** 2)
rD = np.clip(dpi / np.maximum(pitot * sel(gq[1]), 1e-30), 0.3, 3.0)
X_ = lambda s: sel(lx[s])
Lk = [np.zeros(M.shape)]
for k in range(1, 5):
    Lk.append(np.maximum(Lk[-1], np.maximum.reduce([X_(k - 1), 1.5 * rD * X_(k), 1.5 * rD ** 2 * X_(k + 1)])))
HS = L['LR'][..., 0]
LRm = [HS] + [3 * rD ** 2 * X_(k + 1) + 2 * HS * X_(k - 1) for k in range(1, 5)]
for k in range(1, 5):
    stat('Lam_%d (exact%s)' % (k, ', s=3 by bound' if k == 4 else ''), E['Lam'][k], Lk[k])
for k in range(0, 5):
    stat('LamR_%d (exact%s)' % (k, ' bound' if k == 4 else ''), E['LR'][k], LRm[k])
# 4. the parts of Lam_k: which kind leads
for s in range(4):
    parts = [L['nP'][..., s, :].max(-1)] + [(L['nG'][..., f, s, :].max(-1) if s <= 2 else L['bG'][..., f, s]) for f in range(3)]
    lead = np.argmax(np.stack(parts), axis=0)
    out['lead_s%d' % s] = [float((lead[M] == f).mean()) for f in range(4)]
    print('s=%d: the kind leading max(pi, Gamma\', D Gamma\', D L Gamma\'): fractions %s' % (s, np.round(out['lead_s%d' % s], 3)))
# 5. the bounds against the exact sups where both exist
for f, nm in enumerate(("Gamma'", "D Gamma'", "D L Gamma'")):
    for s in range(3):
        ex_ = L['nG'][..., f, s, :].max(-1)
        if np.any(ex_[M] > 0):
            stat('bound/exact %s s=%d' % (nm, s), L['bG'][..., f, s], ex_)
stat('bound/exact pi s=3', L['bP'][..., 3], L['nP'][..., 3, :].max(-1))
# 6. the fields
for f, nm in enumerate(('T', 'K12', 'K34', 'K13', 'K14', 'K23', 'K24')):
    out['dZ_' + nm] = float(np.nanmax(np.where(M, L['dZ'][..., f], np.nan))); out['ddZ_' + nm] = float(np.nanmax(np.where(M, L['ddZ'][..., f], np.nan)))
print('max |D Z|: %s' % {k: round(v, 4) for k, v in out.items() if k.startswith('dZ_')})
print('max |D^2 Z|: %s' % {k: round(v, 4) for k, v in out.items() if k.startswith('ddZ_')})
out['nodes'] = int(M.sum()); out['nodes_DA'] = int(DA.sum())
print('nodes %d (D_A %d)' % (M.sum(), DA.sum()))
if OUTJ:
    json.dump(out, open(OUTJ, 'w'), indent=1)
