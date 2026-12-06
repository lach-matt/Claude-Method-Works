"""RIG-LIE: sensitivity of k3 to the crude letters, at the letters of the validation nodes (lie5c's words through the
triangle bound; Lambda_3 taken as Lambda_2 times the node-set ratio max L3/L2 is not available, so Lambda_3 := 3 Lambda_2).
Floats only: a planning measurement, not a bound."""
import numpy as np, json, sys
import k3b as KB, letters as LT, che as CH, ast
Z = np.load('valche_s1_dA2_N5.npz')
keys = [ast.literal_eval(k) for k in Z['keys']]
cls = {}
for i, k in enumerate(keys):
    zc, wc = CH.canon(k[1], k[2]); cls.setdefault((k[0], zc, wc), i)
def valf(kind, z, w):
    zc, wc = CH.canon(z, w)
    if kind == 'G3' and not w: kind = 'G2'
    i = cls.get((kind, zc, wc))
    if i is None and kind == 'G2':          # G2 with |w| = 2 not in the set: use G3 of the same word
        i = cls.get(('G3', zc, wc))
    return Z['ref'][i]
lt = LT.real_bounds(valf, len(Z['xs']))
L = lt['L']; LR = lt['LR']; H = lt['H']
for seed, dom in ((1, 'A'), (2, 'A'), (1, 'S'), (2, 'S')):
    sb, nu = KB.case_consts(seed, dom)
    base = KB.k3(L[0], L[1], L[2], LR, H, sb, nu)[0]
    i = int(np.argmax(base))
    row = {'k3_max_nodes': float(base[i])}
    for f in (2, 10, 100, 1000):
        k = KB.k3(L[0], L[1] * f, L[2] * f, [LR[0]] + [a * f for a in LR[1:]], [H[0]] + [a * f for a in H[1:]], sb, nu)[0]
        row['crude_x%d' % f] = float(k.max() / base.max())
    for nm, mod in (('L1x1.01', lambda: KB.k3(L[0] * 1.01, L[1], L[2], LR, H, sb, nu)),
                    ('LR0x1.01', lambda: KB.k3(L[0], L[1], L[2], [LR[0] * 1.01] + LR[1:], H, sb, nu)),
                    ('H0x1.01', lambda: KB.k3(L[0], L[1], L[2], LR, [H[0] * 1.01] + H[1:], sb, nu))):
        row[nm] = float(mod()[0].max() / base.max())
    print(seed, dom, json.dumps(row))
print('--- landscape over the nodes (|x| <= 1): k3 per case; and k3 with all letters 0 (the constant part)')
for seed, dom in ((1, 'A'), (2, 'A'), (1, 'S'), (2, 'S')):
    sb, nu = KB.case_consts(seed, dom)
    base = KB.k3(L[0], L[1], L[2], LR, H, sb, nu)[0]
    z = np.zeros_like(L[0])
    k0 = KB.k3(z, z, z, [z] * 4, [z] * 3, sb, nu)[0]
    print(seed, dom, 'min %.1f med %.1f max %.1f; letters 0: %.1f' % (base.min(), np.median(base), base.max(), k0.max()))
print('--- per-letter factor 10 (ratio of the node max of k3)')
names = ['L2', 'L3', 'LR1', 'LR2', 'LR3', 'H1', 'H2']
for seed, dom in ((1, 'A'), (2, 'A'), (1, 'S'), (2, 'S')):
    sb, nu = KB.case_consts(seed, dom)
    base = KB.k3(L[0], L[1], L[2], LR, H, sb, nu)[0].max()
    out = []
    for nm in names:
        LL = [L[0], L[1], L[2]]; RR = list(LR); HH = list(H)
        if nm == 'L2': LL[1] = LL[1] * 10
        if nm == 'L3': LL[2] = LL[2] * 10
        if nm.startswith('LR'): RR[int(nm[2])] = RR[int(nm[2])] * 10
        if nm.startswith('H'): HH[int(nm[1])] = HH[int(nm[1])] * 10
        out.append('%s %.3f' % (nm, KB.k3(LL[0], LL[1], LL[2], RR, HH, sb, nu)[0].max() / base))
    print(seed, dom, '; '.join(out))
print('node maxima of the letters:', {n: float(v.max()) for n, v in zip(['L1', 'L2', 'L3'], L)}, {('LR%d' % i): float(v.max()) for i, v in enumerate(LR)}, {('H%d' % i): float(v.max()) for i, v in enumerate(H)})
