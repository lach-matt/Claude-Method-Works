"""R-WP-GF m4: at the run's constants, the stored k3, psi, psinu of the written L00 chunks of p1A (read only): the
largest over cold non-residue cells meeting D^kappa, and every standing (non-superseded) cold residue cell above it."""
import glob, json, os
import numpy as np
S = '/tmp/claude-0/-home-user-Claude-Method-Works/36602a96-aefb-52fa-89f4-29a4ab038dc7/scratchpad'
RUN = S + '/wpdp/runs/p1A'
res_all = np.load(S + '/rwpgf/out/census.npz')['l_res'] > 0
thr = json.load(open(RUN + '/config.json'))['threshold']['1A']
SUP = {25, 26, 28, 30, 32, 33, 34, 35, 37, 38, 40, 42}
cells = []
for f in sorted(glob.glob(RUN + '/store/L00/c?????.npz')):
    ch = int(os.path.basename(f)[1:6]); Z = np.load(f)
    for q, i in enumerate(Z['id']):
        if not Z['may_1A'][q]:
            continue
        k3 = float(Z['k3_1A'][q])
        cells.append((ch, int(i), bool(res_all[i]), k3 >= thr, k3, float(Z['psi_1A'][q]), float(Z['psinu_1A'][q])))
for k, name in ((4, 'k3'), (5, 'psi'), (6, 'psinu')):
    cn = max(c[k] for c in cells if not c[2] and not c[3])
    st = sorted([c for c in cells if c[2] and not c[3] and c[0] not in SUP and c[k] > cn], key=lambda c: -c[k])
    print('%s: cold non-residue max %.6g; standing cold residue cells above it: %d %s' % (
        name, cn, len(st), [(c[0], c[1], round(c[k], 3)) for c in st]))
for ch in (36, 39):
    for tag, base in (('v1', RUN), ('fix', S + '/rwpgf/srun')):
        Z = np.load(base + '/store/L00/c%05d.npz' % ch); r = res_all[Z['id']]
        print('c%05d %s residue cells: max k3 %.6g psi %.6g psinu %.6g' % (ch, tag, Z['k3_1A'][r].max(), Z['psi_1A'][r].max(), Z['psinu_1A'][r].max()))
