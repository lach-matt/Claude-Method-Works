"""RIG-LIE task 1 check: the chart engine (che.py, thin balls at the background's point jets) against lie5c (float) at
RIG-S1's node sets, word by word (complex single-mode words: their k-norms are phase-independent).
usage: val_che.py SEED NODESET NT NS [N]   (NT, NS: how many t- and sigma-nodes, evenly picked; all x-nodes)"""
import sys, os, time, json, itertools, numpy as np
S = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(S, '..', 'rig')); sys.path.insert(0, os.path.join(S, '..', 'g0'))
os.chdir(os.path.join(S, '..', 'rig'))
import sources as S0
import lie5 as L5, lie5c as LC
sys.path.insert(0, S)
import cells as CL, che as CH, ball as BL
seed, nd, NT, NS = int(sys.argv[1]), sys.argv[2], int(sys.argv[3]), int(sys.argv[4])
N = int(sys.argv[5]) if len(sys.argv) > 5 else 5
G = np.load('%s/grid.npz' % nd); tg, sg, xg = G['tg'], G['sg'], G['xg']
tg = tg[np.linspace(0, len(tg) - 1, NT).round().astype(int)]; sg = sg[np.linspace(0, len(sg) - 1, NS).round().astype(int)]
Zc = np.load(CL.APP[seed]); Cd = {k: Zc[k] for k in Zc.files}
T0 = time.time()
# ---- lie5c reference
F, Uf, Vf, Xf = S0.approx_from_cheb(Cd, CL.CHART, tg, sg, xg, N)
B = LC.Background(F, Uf, Xf, N); P = B.P
cf = B.cfields(); GC = B.ten(B.G)
ref = {}
def hn(T_): return B.hnorm(T_)
pis = [LC.lie(Y, GC) for Y in cf]
WORDS1 = [(z, ()) for z in range(5)] + [(z, (y,)) for z in range(5) for y in range(5)]
WORDS2 = [(z, (y1, y2)) for z in (0, 1, 3) for y1 in range(5) for y2 in range(5)]
for z in range(5):
    p = pis[z]; g1 = B.gprime(p); g2 = B.cov(g1)
    ref[('P', z, ())] = hn(p); ref[('G1', z, ())] = hn(g1); ref[('G2', z, ())] = hn(g2)
    for y in range(5):
        lp = LC.lie(cf[y], p); lg1 = LC.lie(cf[y], g1)
        ref[('P', z, (y,))] = hn(lp); ref[('G1', z, (y,))] = hn(lg1); ref[('G2', z, (y,))] = hn(LC.lie(cf[y], g2))
        ref[('G3', z, (y,))] = hn(B.cov(lg1))
        if z in (0, 1, 3):
            for y1 in range(5):
                ref[('P', z, (y1, y))] = hn(LC.lie(cf[y1], lp))
                if N >= 5:
                    l2 = LC.lie(cf[y1], lg1)
                    ref[('G1', z, (y1, y))] = hn(l2); ref[('G3', z, (y1, y))] = hn(B.cov(l2))
Rr = B.riemann_c(); ref[('R', 0, ())] = hn(Rr)
for y in range(5):
    l1 = LC.lie(cf[y], Rr); ref[('R', 0, (y,))] = hn(l1)
    for y1 in range(5):
        l2 = LC.lie(cf[y1], l1); ref[('R', 0, (y1, y))] = hn(l2)
        if N >= 5 and y1 in (0, 1):
            for y0 in range(5):
                ref[('R', 0, (y0, y1, y))] = hn(LC.lie(cf[y0], l2))
# H': |(L^w pi^{##})^{11}| in the k-orthonormal frame
Gi = B.Gi.a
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
for z in range(5):
    pu = raise2(pis[z]); ref[('H', z, ())] = np.abs(B.frame_vals(pu)[1, 1])
    for y in range(5):
        l1 = LC.lie(cf[y], pu); ref[('H', z, (y,))] = np.abs(B.frame_vals(l1)[1, 1])
        if z in (0, 1):
            for y1 in range(5):
                ref[('H', z, (y1, y))] = np.abs(B.frame_vals(LC.lie(cf[y1], l1))[1, 1])
ONLY = os.environ.get('VAL_ONLY')
if ONLY:
    keep = set()
    for it in ONLY.split(';'):
        k, z, w = it.split(':'); keep.add((k, int(z), tuple(int(c) for c in w) if w else ()))
    ref = {k: v for k, v in ref.items() if k in keep}
t_ref = time.time() - T0
print('ref done %.1fs, %d words' % (t_ref, len(ref)), flush=True)
# ---- chart engine at the same points (thin balls)
tI = [(t, t) for t in tg]; sI = [(s, s) for s in sg]; xI = [(x, x) for x in xg]
Fj, (Ug, Vg, Xg) = CL.cell_jets(CL.Background(seed), tI, sI, xI, N, point=True)
shp = Ug.shape
def flat(b): return b.reshape(-1)
Fl = {k: CH.BJet(v.c.reshape((v.c.shape[0], -1)), N) for k, v in Fj.items()}
Uv = flat(Ug); Xv = flat(Xg)
xs = np.broadcast_to(xg[None, None, :], shp).reshape(-1)
res = {}; reslo = {}; reshi = {}
T1 = time.time()
for side in ('A', 'B'):
    sel = np.nonzero(xs <= 0)[0] if side == 'A' else np.nonzero(xs > 0)[0]
    Fs = {k: CH.BJet(v.c[:, sel], N) for k, v in Fl.items()}
    C = CH.Chart(Fs, Uv[sel], Xv[sel], N, side=side, check=True)
    sw = side == 'B'
    Zf = [C.T] + [C.field_Z(*CH.SGN[k]) for k in range(4)]
    def eng(kind, z, w):
        zc, wc = CH.canon(z, w, swap=sw)
        key = (kind, zc, wc)
        if key in cache: return cache[key]
        if kind == 'R':
            if not w: T_ = C.riemann_up()
            else: T_ = C.lie(Zf[wc[0]], getT('R', zc, wc[1:]))
        else:
            T_ = getT(kind, zc, wc)
        if kind == 'H':
            Fv, q = C.contract_vec(T_, C.E1)
            xm = np.sqrt(C.Xval.mid) ** abs(q)
            v = np.abs(Fv.c[0].mid) * xm
            lo = Fv.c[0].abslo() * np.sqrt(np.maximum(C.Xval.lower(), 0)) ** abs(q)
            hi = Fv.c[0].absup() * np.sqrt(np.maximum(C.Xval.upper(), 0)) ** abs(q)
        else:
            S_ = C.norm2(T_).c[0]
            v = np.sqrt(np.maximum(S_.mid, 0))
            lo = np.sqrt(np.maximum(S_.lower(), 0)); hi = np.sqrt(np.maximum(S_.upper(), 0))
        cache[key] = (v, lo, hi)
        return cache[key]
    tens = {}
    def getT(kind, z, w):
        key = (kind, z, w)
        if key in tens: return tens[key]
        if kind == 'R':
            T_ = C.riemann_up() if not w else C.lie(Zf[w[0]], getT('R', z, w[1:]))
        elif kind == 'P':
            T_ = C.lie(Zf[z], C.g) if not w else C.lie(Zf[w[0]], getT('P', z, w[1:]))
        elif kind == 'H':
            T_ = C.raise2(getT('P', z, ())) if not w else C.lie(Zf[w[0]], getT('H', z, w[1:]))
        elif kind == 'G1':
            T_ = C.gprime(getT('P', z, ())) if not w else C.lie(Zf[w[0]], getT('G1', z, w[1:]))
        elif kind == 'G2':
            T_ = C.cov(getT('G1', z, ())) if not w else C.lie(Zf[w[0]], getT('G2', z, w[1:]))
        elif kind == 'G3':
            T_ = C.cov(getT('G1', z, w))
        tens[key] = T_
        return T_
    cache = {}
    print('side', side, len(sel), 'pts', flush=True)
    for key in ref:
        kind, z, w = key
        for d in (res, reslo, reshi):
            d.setdefault(key, np.zeros(len(xs)))
        v, lo, hi = eng(kind, z, w)
        res[key][sel] = v; reslo[key][sel] = lo; reshi[key][sel] = hi
    print('side', side, 'done %.1fs' % (time.time() - T1), flush=True)
t_eng = time.time() - T1
# ---- comparison
out = {'seed': seed, 'nodes': nd, 'N': N, 'npts': int(len(xs)), 't_ref_s': t_ref, 't_eng_s': t_eng, 'kinds': {}}
ax = np.abs(xs)
arb = []
for kind in ('P', 'G1', 'G2', 'G3', 'R', 'H'):
    rl = []; worst = (0, None)
    for key in ref:
        if key[0] != kind: continue
        r = ref[key].ravel(); e = res[key]
        scale = np.maximum(np.abs(r), 1e-300)
        rel = np.abs(e - r) / np.maximum(scale, 1e-12 * np.abs(r).max())
        m_in = rel[ax <= 0.99].max(); m_out = rel[ax > 0.99].max()
        rl.append((float(m_in), float(m_out)))
        # arbitration: points where the float disagrees by more than 1e-10: is lie5c's value outside the engine's ball?
        dis = rel > 1e-10
        if dis.any():
            outside = dis & ((r < reslo[key] * (1 - 1e-15)) | (r > reshi[key] * (1 + 1e-15)))
            brel = ((reshi[key] - reslo[key]) / np.maximum(np.abs(e), 1e-300))[dis]
            arb.append(dict(word=str(key), n_disagree=int(dis.sum()), n_float_outside_ball=int(outside.sum()),
                            max_abs_x=float(ax[dis].max()), min_abs_x=float(ax[dis].min()), max_rel=float(rel[dis].max()),
                            max_ball_relwidth=float(brel.max())))
        if m_in > worst[0]: worst = (float(m_in), str(key))
    out['kinds'][kind] = {'n_words': len(rl), 'max_rel_absx_le_0.99': max(a for a, b in rl), 'max_rel_absx_gt_0.99': max(b for a, b in rl),
                          'worst_word': worst[1]}
out['arbitration'] = arb
out['ball_relwidth_max_by_kind'] = {k: float(max(np.max((reshi[key] - reslo[key]) / np.maximum(res[key], 1e-300)) for key in ref if key[0] == k))
                                    for k in ('P', 'G1', 'G2', 'G3', 'R', 'H')}
print(json.dumps({k: v for k, v in out.items() if k != 'arbitration'}, indent=1))
print('arbitration: %d words with disagreements > 1e-10; float outside the engine ball at %d points; max |x| there %s' % (
    len(arb), sum(a['n_float_outside_ball'] for a in arb), max([a['max_abs_x'] for a in arb], default=None)))
json.dump(out, open(os.path.join(S, 'valche_s%d_%s_N%d%s.json' % (seed, nd, N, '_only' if ONLY else '')), 'w'), indent=1)
np.savez(os.path.join(S, 'valche_s%d_%s_N%d%s.npz' % (seed, nd, N, '_only' if ONLY else '')), xs=xs, tg=tg, sg=sg, xg=xg,
         keys=np.array([str(k) for k in ref]), ref=np.array([ref[k].ravel() for k in ref]), eng=np.array([res[k] for k in ref]),
         lo=np.array([reslo[k] for k in ref]), hi=np.array([reshi[k] for k in ref]))
