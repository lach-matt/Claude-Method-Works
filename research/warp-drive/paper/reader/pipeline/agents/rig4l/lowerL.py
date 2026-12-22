"""RIG-LIE: a proved lower bound L of K3 = sup_(D^kappa) k3 per case, and the node landscape of k3 (floats), from the
validation runs' thin-ball words.

Proved part: at each node p that lies in D^kappa of the case (bnbk3's ball filter on the degenerate cell {p}: 'sure'), every
letter is at least the norm of each of its words in T alone (mode 0: the norm does not depend on the phase, and K12, K34 act
on it as 0), and the engine's thin ball gives a lower end of that norm; k3 is nondecreasing in every letter, so the lower
end of k3 at these lower letters (other words 0) is a lower bound of k3(p) <= K3.  The node values of the engine are
validated against lie5c (section 1a) but the lower bound uses only the engine's balls.
Float part: k3 at the nodes from the upper ends of all words (the letters' triangle bound), for orientation only.
usage: lowerL.py      -> lowerL.json"""
import json, ast, sys, numpy as np
import che as CH, letters as LT, k3b as KB, ball as BL
import importlib

out = {}
for seed, nd in ((1, 'dA2'), (2, 'dS15')):
    Z = np.load('valche_s%d_%s_N5.npz' % (seed, nd))
    keys = [ast.literal_eval(k) for k in Z['keys']]
    cls = {}
    for i, k in enumerate(keys):
        zc, wc = CH.canon(k[1], k[2]); cls.setdefault((k[0], zc, wc), i)
    tonly = np.array([k[1] == 0 and all(c == 0 for c in k[2]) for k in keys])

    def mk(arr, Tonly):
        def valf(kind, z, w):
            if Tonly and not (z == 0 and all(c == 0 for c in w)):
                return np.zeros(arr.shape[1])
            zc, wc = CH.canon(z, w)
            if kind == 'G3' and not w: kind = 'G2'
            i = cls.get((kind, zc, wc))
            if i is None and kind == 'G2':
                i = cls.get(('G3', zc, wc))
            if i is None:
                return np.zeros(arr.shape[1])
            return arr[i]
        return LT.real_bounds(valf, arr.shape[1])

    lo = np.maximum(Z['lo'], 0.0)
    NLlo = mk(lo, True)
    NLhi = mk(Z['hi'], False)
    tg, sg, xg = Z['tg'], Z['sg'], Z['xg']
    P = np.array([[t, s, x] for t in tg for s in sg for x in xg])
    for dom in ('A', 'S'):
        sys.argv = ['bnbk3.py', str(seed), dom, 'tmk', '1', '8', '16', '16', '0.01', '0', '--coarse', 'none']
        g = {}
        src = open('bnbk3.py').read()
        exec(compile(src[:src.index('CNAMES = ')], 'bnbk3_head', 'exec'), g)
        boxes = np.stack([P, P], axis=2)
        may, sure = g['flags'](boxes)
        sure &= (P[:, 0] <= g['t_end'])
        SB, NU = g['SB'], g['NU']
        kl_up = KB.k3(NLlo['L'][0], NLlo['L'][1], NLlo['L'][2], NLlo['LR'], NLlo['H'], SB, NU)[0]
        kl = KB.k3.lower
        kh = KB.k3(NLhi['L'][0], NLhi['L'][1], NLhi['L'][2], NLhi['LR'], NLhi['H'], SB, NU)[0]
        z = np.zeros(len(P))
        k0 = KB.k3(z, z, z, [z] * 4, [z] * 3, SB, NU)[0]
        k0lo = KB.k3.lower
        i = int(np.argmax(np.where(sure, kl, -np.inf)))
        rec = dict(nodes=nd, n_nodes=len(P), n_in_Dkappa=int(sure.sum()),
                   L_proved=float(kl[i]) if sure.any() else None, L_node=P[i].tolist() if sure.any() else None,
                   k3_letters0_lower=float(k0lo.max()),
                   k3_float_nodes_in_Dkappa=dict(min=float(kh[sure].min()), median=float(np.median(kh[sure])), max=float(kh[sure].max()),
                                                 argmax=P[np.nonzero(sure)[0][np.argmax(kh[sure])]].tolist()) if sure.any() else None)
        nm = [('L', i, 'L%d' % (i + 1)) for i in range(3)] + [('LR', i, 'LR%d' % i) for i in range(4)] + [('H', i, 'H%d' % i) for i in range(3)]
        inn = sure & (np.abs(P[:, 2]) <= 0.99)
        rec['letter_max_nodes_in_Dkappa'] = {n: float(NLhi[k][i][sure].max()) for k, i, n in nm} if sure.any() else None
        rec['letter_max_nodes_in_Dkappa_absx_le_0.99'] = {n: float(NLhi[k][i][inn].max()) for k, i, n in nm} if inn.any() else None
        rec['k3_float_max_absx_le_0.99'] = float(kh[inn].max()) if inn.any() else None
        out['%d%s' % (seed, dom)] = rec
        print(seed, dom, json.dumps(rec), flush=True)
json.dump(out, open('lowerL.json', 'w'), indent=1)
# k3 (this report's k3b, floats in, Ball out) at RIG-S1's sampled letter suprema as rig2/sens.py lists them (the decoupled
# supremum: each letter's maximum taken separately), for comparison with G0x's K3 floats
S1 = {'1A': ([10.84, 44.65, 2220], [3.673, 12.40, 51.49, 2552], [0.1868, 0.751, 1.739]),
      '1S': ([58.59, 699.8, 86169], [17.77, 64.52, 806.0, 98798], [0.997, 7.31, 32.9])}
for cs, (Lk, LR, H) in S1.items():
    SB, NU = KB.case_consts(int(cs[0]), cs[1])
    a = lambda v: np.array([float(v)])
    k = KB.k3(a(Lk[0]), a(Lk[1]), a(Lk[2]), [a(x) for x in LR], [a(x) for x in H], SB, NU)[0]
    out['k3_at_RIG-S1_letters_' + cs] = float(k[0])
    print('k3 at RIG-S1 letters', cs, float(k[0]), flush=True)
json.dump(out, open('lowerL.json', 'w'), indent=1)
