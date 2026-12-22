"""P-RES2: chunk files of gres3.py -> the chunk format levelS.py reads (RIG_GRES), one variant and one chart.
usage: conv.py SEED LAT VARIANT CHART OUTDIR [MU]
  MU: the small mu taken (default the case's mu of the chart; for the global chart give it for the D* cases)
  VARIANT v4w / v5w: v4 / v5 with G_(j') the root over all words of length j' at one point (v4_Gw / v5_Gw)
  LAT 'X': the sub2x lattice (g3sSEED/); 'A': D_A's lattice, sub2x rows 0-5 (g3sSEED/) and the row u = -2 (g3rowSEED/) as row 6
  CHART 'g' (the global chart) or a layout ('A', 'S1', 'S2'): per node the largest over the elements whose use set holds it
env RES2_FILLROWS "0,1,..": those t-rows are taken from RIG-S1's chunk files (v0, global chart; ../rig/gres/), not from
gres3.py's (the shortcut for the far rows; an upper bound of every variant there, measured on seed 1).
Entries NaN in the variant (mu = 1 at k = 4, or k = 4 for v5) are filled from v4, then v0, of the same chart."""
import sys, os, glob, numpy as np
SEED, LAT, VAR, CH, OUT = int(sys.argv[1]), sys.argv[2], sys.argv[3], sys.argv[4], sys.argv[5]
MUARG = float(sys.argv[6]) if len(sys.argv) > 6 else None
MUC = {('g', 1): 1e-5, ('g', 2): 3e-5, ('A', 1): 1e-5, ('A', 2): 3e-5, ('S1', 1): 1e-6, ('S2', 2): 3e-6}
os.makedirs(OUT, exist_ok=True)
src = [(f, None) for f in sorted(glob.glob('g3s%d/s%d_sub2x_c*.npz' % (SEED, SEED)) + glob.glob('g3s%db/s%d_sub2x_c*.npz' % (SEED, SEED)))]
if LAT == 'A':
    src = [(f, None) for f, _ in src if int(np.load(f)['it']) <= 5] + [(f, 6) for f in sorted(glob.glob('g3row%d/s%d_g2row_c*.npz' % (SEED, SEED)))]
lat = 'sub2xA' if LAT == 'A' else 'sub2x'
def pick(res, mu, var):
    out = []
    for r in res:
        if r['chart'] != CH or abs(r['mu'] / mu - 1) > 1e-9:
            continue
        if var.endswith('w'):
            g = r.get(var[:-1] + '_Gw', r['v4_Gq']).copy(); m = r[var[:-1] + '_Gmax'].copy()   # chunks without the root: v4's
            g = np.where(np.isnan(g), r.get('v4_Gw', r['v4_Gq']), g)
        else:
            g = r[var + '_Gq'].copy(); m = r[var + '_Gmax'].copy()
        for fb in ('v4', 'v0'):
            g = np.where(np.isnan(g), r[fb + '_Gq'], g); m = np.where(np.isnan(m), r[fb + '_Gmax'], m)
        msk = np.asarray(r['mask'], bool)
        out.append((np.where(msk[None], g, -np.inf), np.where(msk[None], m, -np.inf)))
    g = np.max([o[0] for o in out], axis=0); m = np.max([o[1] for o in out], axis=0)
    return g, m
FILLR = [int(x) for x in os.environ.get('RES2_FILLROWS', '').split(',') if x]
n = 0
if FILLR:
    src = [(f, itn) for f, itn in src if (itn is not None) or int(np.load(f)['it']) not in FILLR]
    for f in sorted(glob.glob('../rig/gres/s%d_sub2x_c*.npz' % SEED)):
        Z = np.load(f); it = int(Z['it'])
        if it not in FILLR:
            continue
        mus_r = list(Z['mus']); sel = []
        for mu in (MUARG if MUARG else MUC[(CH, SEED)], 1.0):
            sel.append([i for i, m in enumerate(mus_r) if abs(m / mu - 1) < 1e-9][0])
        np.savez(os.path.join(OUT, 's%d_%s_c%04d.npz' % (SEED, lat, n)), it=it, js=Z['js'], U=Z['U'], V=Z['V'],
                 mus=np.array([mus_r[i] for i in sel]), Gq=Z['Gq'][sel], Gmax=Z['Gmax'][sel], ric=Z['ric'])
        n += 1
for f, itn in src:
    Z = np.load(f, allow_pickle=True); res = list(Z['res'])
    it = int(Z['it']) if itn is None else itn
    mus = []; Gq = []; Gm = []
    for mu in (MUARG if MUARG else MUC[(CH, SEED)], 1.0):
        g, m = pick(res, mu, VAR); mus.append(mu); Gq.append(g); Gm.append(m)
    Gq = np.array(Gq); Gm = np.array(Gm)
    assert np.isfinite(Gq).all() and np.isfinite(Gm).all(), (f, 'nodes without an element')
    np.savez(os.path.join(OUT, 's%d_%s_c%04d.npz' % (SEED, lat, n)), it=it, js=Z['js'], U=Z['U'], V=Z['V'], mus=np.array(mus), Gq=Gq,
             Gmax=Gm, ric=Z['ric'])
    n += 1
print('conv: %d chunk files -> %s (lattice %s)' % (n, OUT, lat))
