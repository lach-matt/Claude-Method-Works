"""RIG-S1: the residual factors at the row u = -2 (D_A's end) against the lattice.
(1) rho_t's factor 2 max_{|J|<=3} G_J(mu = 1) over D_A, with and without the row;
(2) G_j as a ratio to the program's G_j: the row's value against the lattice's interpolation at the row (as levelS forms it).
usage: rowfactor.py   (reads gres/ and gres2row/; writes rowfactor.json)"""
import glob, json, math
import numpy as np
from scipy.interpolate import RegularGridInterpolator as RGI

def load(pat):
    out = []
    for fn in sorted(glob.glob(pat)):
        z = np.load(fn)
        out.append({k: z[k] for k in z.files})
    return out

res = {}
G = np.load('sub2x.npz'); gt, gs = G['tg'], G['sg']
R = np.load('g2row.npz'); rt = float(R['tg'][0])
for S in (1, 2):
    lat = load('gres/s%d_sub2x_c*.npz' % S); row = load('gres2row/s%d_g2row_c*.npz' % S)
    if not lat or not row:
        continue
    mus = list(lat[0]['mus']); i1 = mus.index(1.0)
    nj = lat[0]['Gq'].shape[1]
    Q = np.full((len(mus), nj, len(gt), len(gs)), np.nan); M = np.full((len(gt), len(gs)), np.nan); Uu = np.full((len(gt), len(gs)), np.nan)
    for z in lat:
        it, js = int(z['it']), z['js']
        Q[:, :, it, js] = z['Gq'] / (z['ric'][None, None, :] / 2 * 7 ** (np.arange(nj)[None, :, None] / 2))
        M[it, js] = z['Gmax'][i1, :4].max(axis=0); Uu[it, js] = z['U']
    rQ = np.full((len(mus), nj, len(gs)), np.nan); rM = np.full(len(gs), np.nan); rU = np.full(len(gs), np.nan)
    for z in row:
        js = z['js']
        assert list(z['mus']) == mus
        rQ[:, :, js] = z['Gq'] / (z['ric'][None, :] / 2 * 7 ** (np.arange(nj)[:, None] / 2))[None]
        rM[js] = z['Gmax'][i1, :4].max(axis=0); rU[js] = z['U']
    if np.isnan(rM).any():
        res[S] = 'row incomplete'; continue
    inD = Uu <= -2 + 1e-9
    lat_f = math.log10(2 * M[inD].max()); row_f = math.log10(2 * rM.max())
    # the interpolated ratio at the row, as levelS forms it (linear in (t, s) on log)
    dev = {}
    for im, mu in enumerate(mus):
        d = []
        for j in range(nj):
            f = RGI((gt, gs), np.log(Q[im, j]))
            pred = f(np.stack([np.full(len(gs), rt), gs], -1))
            d.append((np.log(rQ[im, j]) - pred) / math.log(10))
        dev['%g' % mu] = dict(max=float(np.max(d)), min=float(np.min(d)))
    res[S] = dict(u_row=float(rU[0]), lattice_last_DA_u=float(Uu[inD].max()), factor_lattice=lat_f, factor_row=row_f,
                  factor_DA=max(lat_f, row_f), argmax_v=float(np.load('g2row.npz')['sg'][int(np.argmax(rM))]),
                  row_minus_interp=dev)
    print('seed %d: rho_t factor 2 max G_J(1) over D_A: lattice 10^%.3f, row u = %.3f 10^%.3f -> 10^%.3f; ratio row - interpolation (decades): %s'
          % (S, lat_f, rU[0], row_f, max(lat_f, row_f), {k: (round(v['min'], 3), round(v['max'], 3)) for k, v in dev.items()}))
json.dump(res, open('rowfactor.json', 'w'), indent=1)
