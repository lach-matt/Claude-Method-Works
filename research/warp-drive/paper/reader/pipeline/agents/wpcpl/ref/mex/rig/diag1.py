import sys, os, itertools, numpy as np
sys.argv = ['mexact.py', '1', 'grid_c1.npz', '0', '0']
exec(open('mexact.py').read().split("def run_chunk")[0])
tc, sc_, xc = -0.029999971389770508, -0.26999998092651367, -0.8999999761581421
F, U, V, X = S.approx_from_cheb({k: Zc[k] for k in Zc.files}, ch, np.array([tc]), np.array([sc_]), np.array([xc]), N0)
B = LC.Background(F, U, X, N0); P = B.P
cf = B.cfields(); GC = B.ten(B.G); Gi = B.Gi.a
def raise2(T_):
    n = T_.n; K = L5.KN(n); a = T_.a
    t1 = np.zeros_like(a)
    for c_ in range(5):
        for r_ in range(5):
            if np.any(Gi[:, r_, c_]):
                t1[:, r_] += LC.jmul(Gi[:K, r_, c_], list(range(K)), a[:, c_:c_ + 1], n)[:, 0]
    t2 = np.zeros_like(a)
    for c_ in range(5):
        for r_ in range(5):
            if np.any(Gi[:, r_, c_]):
                t2[:, :, r_] += LC.jmul(Gi[:K, r_, c_], list(range(K)), t1[:, :, c_:c_ + 1], n)[:, :, 0]
    return LC.Ten(t2, n, 'uu', T_.m)
cv = {}
for z, Y in enumerate(cf):
    cv[(z, ())] = B.frame_vals(raise2(LC.lie(Y, GC)))
RWo = LC.RealWords(cv, None)
np.set_printoptions(precision=5, suppress=True, linewidth=150)
print('iT', 1 / B.nX)
for ph in [(0., 0.), (0.3, 0.1)]:
    co = coef_at(B, *ph)
    # recompute Mjl
    print('phase', ph)
    piKs = {}
    for zn in ZR:
        acc = RWo.value_modes((), zn)
        if not acc: print(zn, 'empty'); continue
        V_ = sum(acc[mm] * np.exp(1j * (ph[0] * mm[0] + ph[1] * mm[1])) for mm in acc).real[..., 0]
        piKs[zn] = V_
        print(zn); print(V_)
    mK = np.array([np.einsum('AB,ZABa->Za', piKs[z], co[0]) for z in piKs])
    for nm, sel in (('full', mK.reshape(len(piKs), -1)), ('p', (mK[..., 0] + mK[..., 1]) / 2), ('m', (mK[..., 0] - mK[..., 1]) / 2), ('par', mK[..., 2:].reshape(len(piKs), -1))):
        print(nm, np.linalg.norm(sel, 2))
p1 = p2 = 0.0
Gv = B.G.a[0][:, :, 0, :].transpose(2, 0, 1); E = B.E; Xx = B.X
r = np.sqrt(1 - Xx ** 2); ta = np.sqrt((1 - Xx) / (1 + Xx)); ct = np.sqrt((1 + Xx) / (1 - Xx))
print('X', Xx, 'r', r, 'ta', ta, 'ct', ct)
Zs = {'12': np.array([0, 0, 0, 1., 0]), '34': np.array([0, 0, 0, 0, 1.]), '13': np.array([0, 0, -2 * r[0], 0, 0]), '14': np.array([0, 0, 0, 0, ct[0]]), '23': np.array([0, 0, 0, -ta[0], 0]), '24': np.zeros(5)}
vecs = np.stack([np.einsum('Am,mn,n->A', E[0], Gv[0], Zs[nm])[2:] for nm in ['12', '34', '13', '14', '23', '24']])
print('vecs'); print(vecs); print('Mjl'); print(vecs.T @ vecs)
print('E'); print(E[0]); print('G'); print(Gv[0])
