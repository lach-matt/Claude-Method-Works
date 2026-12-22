"""level-1 pilot at the hottest measured cell of (1, D*): the 8 children of pilot/s1's L00 cell holding RIG-LIE2's 1S
point, letters as wpd.py work computes them (letters.cell_letters, tmk, K = 3, N = 5), then k3 for 1S and 1A; prints
k3 upper per child and the ratio to k3 at the point (finalpts.json).  FLOAT ratios; the letters are the engine's ends."""
import sys, os, json, time, numpy as np
HERE = '/tmp/claude-0/-home-user-Claude-Method-Works/36602a96-aefb-52fa-89f4-29a4ab038dc7/scratchpad/wpd'
sys.path.insert(0, HERE); sys.argv = ['wpd.py']
import wpd
for p_ in (os.path.join(HERE, 'code', 'eng'), os.path.join(HERE, 'code')):
    sys.path.insert(0, p_)
import tmk as TK; TK.set_order(3)
cfg = wpd.cfg_load(os.path.join(HERE, 'pilot', 's1')); D = wpd.domain(cfg)
Z = np.load(os.path.join(HERE, 'pilot', 's1', 'store', 'L00', 'c00494.npz'))
pts = json.load(open(os.path.join(HERE, 'ref', 'finalpts.json')))
p = np.array(pts['1S']['p'])
i = int(np.nonzero(np.all((Z['box'][:, :, 0] <= p) & (p <= Z['box'][:, :, 1]), axis=1))[0][0])
kids, _ = wpd.bisect(Z['box'][i:i + 1])
c0 = time.process_time()
lt, nf = wpd.letters_cells(D.bg(Z['elem'][i]), kids, 5, 'full', print)
cpu = time.process_time() - c0
flat = {'L%d' % (k + 1): lt['L'][k] for k in range(3)}
flat.update({'LR%d' % k: lt['LR'][k] for k in range(4)}); flat.update({'H%d' % k: lt['H'][k] for k in range(3)})
par = {q: Z[q][i] for q in wpd.QN}
for q in wpd.QN:
    flat[q] = np.minimum(flat[q], par[q])
k3S = wpd.k3_case('1S', flat)[0]; k3A = wpd.k3_case('1A', flat)[0]
inside = np.all((kids[:, :, 0] <= p) & (p <= kids[:, :, 1]), axis=1)
print('parent k3_1S %.1f (x%.1f of k3 at p %.2f)' % (Z['k3_1S'][i], Z['k3_1S'][i] / pts['1S']['k3_upper'], pts['1S']['k3_upper']))
for j in range(8):
    print('child %d %s%s: k3_1S %.1f (x%.2f), letters/upp %s' % (j, kids[j].tolist(), ' [holds p]' if inside[j] else '', k3S[j],
          k3S[j] / pts['1S']['k3_upper'], {q: round(float(flat[q][j]) / u, 2) for q, u in
                                           zip(wpd.QN, pts['1S']['upp']['L'] + pts['1S']['upp']['LR'] + pts['1S']['upp']['H'])}))
print('8 children: %.1f CPU-s (%.1f per cell), failed %d, VmHWM %d MB; threshold 1S %.2f, 1.08 L %.1f' % (
    cpu, cpu / 8, nf, wpd.vmhwm(), wpd.threshold('1S'), 1.08 * wpd.LREF['1S']))
