import sys, os, pickle, numpy as np, math
C = '/tmp/claude-0/-home-user-Claude-Method-Works/36602a96-aefb-52fa-89f4-29a4ab038dc7/scratchpad/wl2/code'
sys.path.insert(0, C); sys.path.insert(0, C + '/pb'); os.chdir(C + '/pb')
import face as FC
D = pickle.load(open(C + '/out/build_s1_A_zeta0_t1e-06_yf1e-06_cvbase.pkl', 'rb'))
print(sorted(D.keys()))
bx = D['cover']; I = D['Iface']; Q = D['Qcover']
print('cover', bx.shape, 'Iface keys', sorted(k for k in I))
tr = FC.tau_ranges(bx)
A = D['slabs']; b = D['bgrid']
for JF in (1, 2, 4):
    bf = np.concatenate([np.linspace(0.5, 3.5, JF * 128 + 1)[1:-1], [3.5 + 1e-9]])
    assert np.all(bf[JF - 1::JF] == b)
    ka = np.clip(np.searchsorted(A[1:], tr[0], 'left'), 0, 255); kb = np.clip(np.searchsorted(A[:-1], tr[1], 'right') - 1, 0, 255)
    ia = np.searchsorted(bf, tr[2], 'left'); ib = np.searchsorted(bf, tr[3], 'right') - 1
    nk = np.maximum(kb - ka + 1, 0); ni = np.maximum(ib - ia + 1, 0)
    print('JF', JF, 'pairs B', int((nk * ni).sum()), 'nk max', nk.max(), 'ni max', ni.max(), 'ni>0', int((ni > 0).sum()))
print('t2 span quantiles', np.quantile(tr[3] - tr[2], [0, .5, .9, .99, 1]))
K = np.asarray(I['K'], float)
print('Iface K (per cover cell): finite', np.isfinite(K).sum(), 'min %.6g median %.6g max %.6g' % (np.nanmin(K), np.nanmedian(K[np.isfinite(K)]), np.nanmax(K[np.isfinite(K)])))
print('Qcover keys', sorted(Q.keys())[:60])
if 'Krecr' in Q:
    kq = np.asarray(Q['Krecr'][0], float); print('Qcover Krecr up: min %.6g med %.6g max %.6g' % (kq.min(), np.median(kq), kq.max()))
print('T3 keys', {k: len(v) for k, v in D['T3'].items()})
print('b1L2', np.quantile(D['b1L2'], [0, .5, 1]), 'b7L2', np.quantile(D['b7L2'], [0, .5, 1]))
