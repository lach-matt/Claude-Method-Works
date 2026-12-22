"""lie5c (complex single-mode letters) against lie5 (real fields on the phase grid): every real word of length <= 2 on
pi^Z and on Gamma'[pi^Z], all phases of lie5's grid (computed)"""
import sys, time, itertools, numpy as np
sys.path.insert(0, '../g0'); sys.path.insert(0, '../g0c')
import sources as S
import lie5 as L5, lie5c as LC

N0 = 4
t0 = time.time()
Z = np.load('../g0/appC_R528_264_40_48.npz'); ch = S.Chart(-10.0, -1.1, 0.5, 3.5)
GZ = np.load('../g0c/growth_s1.npz')
tg, sg, xg = GZ['tg'][[3, 20]], GZ['sg'][[2, 16]], GZ['xg'][[1, 4, 8]]
F, U, V, X = S.approx_from_cheb({k: Z[k] for k in Z.files}, ch, tg, sg, xg, N0)
B5 = L5.Background(F, U, X, N0)
BC = LC.Background(F, U, X, N0)
rf = B5.fields(); rname = ['T', 'K12', 'K34', 'K13', 'K14', 'K23', 'K24']; RF = dict(zip(rname, rf))
cf = BC.cfields()
zr = ['T', 'K13', 'K14', 'K23', 'K24']
G5 = B5.G; GC = BC.ten(B5.G)
for fam in ('pi', 'gp'):
    # complex words up to length 2
    cv = {}
    base = [LC.lie(Y, GC) for Y in cf]                       # pi^{Zc}
    if fam == 'gp':
        base = [BC.gprime(b) for b in base]
    def walkc(z, w, A, d):
        cv[(z, w)] = BC.frame_vals(A)
        if d == 2:
            return
        for k, Y in enumerate(cf):
            walkc(z, (k,) + w, LC.lie(Y, A), d + 1)
    for z in range(5):
        walkc(z, (), base[z], 0)
    RW = LC.RealWords(cv, list(zip(L5.P1G, L5.P2G)))
    worst = 0; worst_im = 0; nw = 0
    for z in zr:
        pz = L5.lie(RF[z], G5)
        if fam == 'gp':
            pz = B5.gprime(pz)
        for s in range(3):
            for word in itertools.product(rname, repeat=s):
                A = pz
                for Lt in reversed(word):
                    A = L5.lie(RF[Lt], A)
                    if A is None:
                        break
                ref = np.zeros((L5.NQ, B5.P)) if A is None else B5.norm(A) * np.ones((L5.NQ, 1))
                got = RW.norms(word, z)
                got = np.zeros_like(ref) if got is None else got
                worst = max(worst, np.abs(got - ref).max() / max(ref.max(), 1e-30)); nw += 1
                acc = RW.value_modes(word, z)
                if acc:
                    for (p1, p2) in [(0.3, 1.1), (2.0, 0.7)]:
                        tot = sum(v * np.exp(1j * (m[0] * p1 + m[1] * p2)) for m, v in acc.items())
                        worst_im = max(worst_im, np.abs(tot.imag).max() / max(np.abs(tot.real).max(), 1e-30))
    print('%s: %d real words: max rel diff complex-vs-real %.2e; max imag/real %.2e' % (fam, nw, worst, worst_im), flush=True)
print('total %.1f s' % (time.time() - t0))
