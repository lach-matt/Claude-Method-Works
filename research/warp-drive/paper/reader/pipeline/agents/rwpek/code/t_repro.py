import sys; sys.dont_write_bytecode = True
sys.path.insert(0, '/tmp/claude-0/-home-user-Claude-Method-Works/36602a96-aefb-52fa-89f4-29a4ab038dc7/scratchpad/rwpek/code')
from wk import *
case = sys.argv[1]
t0 = time.process_time()
Z = load(case); uu, vv = Z['uu'], Z['vv']; kap = float(Z['KAP'][0]); ust = float(Z['ust'][0])
U2, V2 = np.meshgrid(uu, vv, indexing='ij')
t1g = U2 + kap * (V2 - 0.5); t2g = V2 + kap * (U2 + 10)
ins = (t1g <= ust + 1e-12) & (t2g <= VSTAR + 1e-12)
I, J = np.nonzero(ins)
ar = Z['ar0'][:, I, J]
t1, t2 = Z['t1'], Z['t2']
co, ci = Z['wu'] / (1 - t1), Z['wv'] / (1 - t2)
eo, ei, nr, res = lp_points(ar, Z['RTS'], uu[I], vv[J], uu, vv, kap, kap, co, ci)
tao, tai = eo / (1 - t1), ei / (1 - t2)
ref = r1_rates(case, 't')
print(case, 'rows', nr, 'max rel diff vs WPE R1 a_o %.2e a_i %.2e' % (np.max(np.abs(tao - ref[1]) / ref[1]), np.max(np.abs(tai - ref[3]) / ref[3])))
L, lmax, _ = node_lam(Z, uu, tao, vv, tai)
print('node lam max %.6f (WPE M3 0.99878/0.99540/0.99635/0.99909)' % lmax, 'Phi ends', phi_ends(Z, uu, tao, vv, tai), 'WPE R1 ends', phi_ends(Z, *ref))
# stub rays at the nodes = ar0 ?
P, _ = provider(case, Z=Z)
ar2 = ray_points(P, uu[I], vv[J], Z['C'].shape[0] - 1, MU_EXACT[case], Z['RTS'])
print('stub rays at nodes vs ar0: max rel %.2e' % np.max(np.abs(ar2 - ar) / np.maximum(ar, 1e-300)), 'cpu %.1f VmHWM %d' % (time.process_time() - t0, hwm()))
