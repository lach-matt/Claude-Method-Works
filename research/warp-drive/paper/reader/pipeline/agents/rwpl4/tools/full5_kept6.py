"""R-WP-L4: letters6 'full' at N = 5 on the kept jets of a v1 chunk, against the chunk's stored raw letters, bitwise."""
import sys, os, json, pickle, time
S = '/tmp/claude-0/-home-user-Claude-Method-Works/36602a96-aefb-52fa-89f4-29a4ab038dc7/scratchpad'
sys.path.insert(0, S + '/rwpl4/ptest/wpdp')
import numpy as np
import wpd
run = sys.argv[1]; ch = int(sys.argv[2])
cfg = wpd.cfg_load(run)
fn = os.path.join(run, 'store', 'L00', 'c%05d.npz' % ch); assert wpd.complete(fn)
Z = np.load(fn)
jf = os.path.join(run, 'store', 'L00', 'jets_c%05d_b000.pkl' % ch); assert wpd.complete(jf)
J = pickle.load(open(jf, 'rb'))
assert np.array_equal(J['cells'], Z['box']) and J['N'] == 5
import tmk as TK; TK.set_order(cfg['K'])
D = wpd.domain(cfg); assert D.digest() == cfg['background']
bg = D.bg(Z['elem'][0])
import letters6 as L6, letters as LT
c0 = time.process_time()
out, tm = L6.cell_letters6(bg, Z['box'], 5, 'tmk', Fpre=J['jets'], words='full')
c1 = time.process_time()
out2 = out if '--with-letters' not in sys.argv else LT.cell_letters(bg, Z['box'], 5, 'tmk', Fpre=J['jets'], words='full')[0]
c2 = time.process_time()
nk = nb = nb2 = 0
for key in ('L', 'LR', 'H'):
    for i, v in enumerate(out[key]):
        q = '%s%d' % (key, i + (1 if key == 'L' else 0)); nk += 1
        if np.asarray(v, float).tobytes() != Z[q + '_raw'].tobytes(): nb += 1; print('DIFF letters6 vs store', q)
        if np.asarray(v, float).tobytes() != np.asarray(out2[key][i], float).tobytes(): nb2 += 1; print('DIFF letters6 vs letters.py', q)
for (kind, m), v in out['lev'].items():
    q = 'lev_%s_%d' % (kind, m); nk += 1
    if np.asarray(v, float).tobytes() != Z[q].tobytes(): nb += 1; print('DIFF', q)
print('cells %d, keys %d: letters6 full vs stored raw letters differ in %d, vs letters.py on the same jets in %d; '
      'cpu letters6 %.1f s, letters.py %.1f s' % (len(Z['id']), nk, nb, nb2, c1 - c0, c2 - c1))
