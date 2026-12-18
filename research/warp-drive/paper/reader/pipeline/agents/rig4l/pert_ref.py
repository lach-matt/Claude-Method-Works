"""RIG-LIE task 1: float conditioning of lie5c's reference words.  The background jets are perturbed by independent
random relative amounts of a few units of roundoff (|delta| <= 4u per coefficient) and the words recomputed; the spread
of a word, normalised as in anal_val.py (by the largest word of its group at the point), is what any double-precision
evaluation of that word can be trusted to.  usage: pert_ref.py SEED NODESET NT NS NREP"""
import sys, os, json, ast, numpy as np
S = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(S, '..', 'rig')); sys.path.insert(0, os.path.join(S, '..', 'g0'))
os.chdir(os.path.join(S, '..', 'rig'))
import sources as S0
sys.path.insert(0, S)
import cells as CL, refwords as RW
seed, nd, NT, NS, NREP = int(sys.argv[1]), sys.argv[2], int(sys.argv[3]), int(sys.argv[4]), int(sys.argv[5])
N = 5
G = np.load('%s/grid.npz' % nd); tg, sg, xg = G['tg'], G['sg'], G['xg']
tg = tg[np.linspace(0, len(tg) - 1, NT).round().astype(int)]; sg = sg[np.linspace(0, len(sg) - 1, NS).round().astype(int)]
Zc = np.load(CL.APP[seed]); Cd = {k: Zc[k] for k in Zc.files}
F, Uf, Vf, Xf = S0.approx_from_cheb(Cd, CL.CHART, tg, sg, xg, N)
r0 = RW.ref_words(F, Uf, Xf, N)
keys = list(r0)
xs = np.broadcast_to(xg[None, None, :], (len(tg), len(sg), len(xg))).reshape(-1)
rng = np.random.default_rng(5)
spread = {k: np.zeros(len(xs)) for k in keys}
u = 2.0 ** -53
for rep in range(NREP):
    Fp = {}
    for k, v in F.items():
        c = v.c if hasattr(v, 'c') else v
        cp = c * (1 + 4 * u * rng.uniform(-1, 1, c.shape))
        Fp[k] = type(v)(cp, v.N) if hasattr(v, 'c') else cp
    r1 = RW.ref_words(Fp, Uf, Xf, N)
    for k in keys:
        spread[k] = np.maximum(spread[k], np.abs(r1[k].ravel() - r0[k].ravel()))
    print('rep %d done' % rep, flush=True)
grp = lambda k: ('L' if k[0] in ('P', 'G1', 'G2', 'G3') else k[0], len(k[2]))
inner = np.abs(xs) <= 0.99
out = {}
for g in sorted(set(grp(k) for k in keys)):
    kk = [k for k in keys if grp(k) == g]
    sc = np.max([np.abs(r0[k].ravel()) for k in kk], axis=0)
    sp = np.array([spread[k] for k in kk]) / np.maximum(sc, 1e-300)
    out['%s|w|=%d' % g] = dict(max_spread_over_scale_inner=float(sp[:, inner].max()), median=float(np.median(sp[:, inner])))
print(json.dumps(out, indent=1))
np.savez(os.path.join(S, 'pertref_s%d_%s.npz' % (seed, nd)), keys=np.array([str(k) for k in keys]),
         spread=np.array([spread[k] for k in keys]), ref=np.array([r0[k].ravel() for k in keys]), xs=xs)
json.dump(out, open(os.path.join(S, 'pertref_s%d_%s.json' % (seed, nd)), 'w'), indent=1)
