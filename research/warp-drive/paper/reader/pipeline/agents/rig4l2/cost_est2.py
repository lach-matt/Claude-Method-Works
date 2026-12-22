"""RIG-LIE2: the share of a seed's cover a branch and bound must refine, estimated from the program's per-node letters
with RIG-S1's lie5c letters ('lam' dumps; the engine reproduces the program's k3 there to ~2 % at the maxima, part 1).
A cell's proved letters are modelled as (the largest node value of each letter in the cell's block of G0w's grid nodes)
x (a per-letter overestimate factor of the level); its k3 per case from these (k3b, Ball upper end); the cell passes
when k3 < the case's threshold (8/cap - 8)/5 for every case whose D^kappa it meets.  Blocks: per axis the grid
coordinates inside the cell, or the two bracketing ones when none is inside.  Level 0: half-width 2^-4 cells over D*'s
chart box (16^3); failing cells split into 8.  usage: cost_est2.py SEED FACTORS.json  (list per level of
{L1, L2, L3, LR0..LR3, H0..H2}); prints cells and failures per level."""
import sys, json, numpy as np
import k3b as KB
KAP = 0.01
seed = int(sys.argv[1]); FAC = json.load(open(sys.argv[2]))
TH = {'A': 21332.03 if seed == 1 else 71110.3, 'S': 9217.45 if seed == 1 else 30729.5}
NAMES = ['L1', 'L2', 'L3', 'LR0', 'LR1', 'LR2', 'LR3', 'H0', 'H1', 'H2']
T0 = -1 - 2.0 ** -24
D = {}
for dom, us in (('A', '-2.0'), ('S', '-1.1')):
    Z = np.load('k3n_s%d_%s_lam.npz' % (seed, us))
    tg, sg, xg = Z['tg'], Z['sg'], Z['xg']; sh = (len(tg), len(sg), len(xg))
    U, V = Z['U'].reshape(sh), Z['V'].reshape(sh)
    inD = (U + KAP * (V - 0.5) <= float(us)) & (V + KAP * (U + 10) <= 3.5)
    Ls = np.stack([Z['Lk'][1], Z['Lk'][2], Z['Lk'][3], Z['LR'][0], Z['LR'][1], Z['LR'][2], Z['LR'][3], Z['H'][0], Z['H'][1], Z['H'][2]]).reshape((10,) + sh)
    D[dom] = dict(tg=tg, sg=sg, xg=xg, inD=inD, L=Ls, k3=Z['k3'].reshape(sh))
SB = {d: KB.case_consts(seed, d) for d in ('A', 'S')}


def block(g, lo, hi):
    i = np.nonzero((g >= lo) & (g <= hi))[0]
    if len(i): return i[0], i[-1] + 1
    j = np.searchsorted(g, lo)
    return max(j - 1, 0), min(j + 1, len(g))


def cell_letters(dom, C, h):
    d = D[dom]; n = len(C)
    out = np.zeros((10, n)); meet = np.zeros(n, bool); k3n = np.zeros(n)
    for c in range(n):
        a0, a1 = block(d['tg'], C[c, 0] - h, C[c, 0] + h)
        b0, b1 = block(d['sg'], C[c, 1] - h, C[c, 1] + h)
        c0, c1 = block(d['xg'], C[c, 2] - h, C[c, 2] + h)
        m = d['inD'][a0:a1, b0:b1, c0:c1]
        if not m.any(): continue
        meet[c] = True
        out[:, c] = d['L'][:, a0:a1, b0:b1, c0:c1].reshape(10, -1).max(axis=1)
        k3n[c] = d['k3'][a0:a1, b0:b1, c0:c1].max()
    return out, meet, k3n


h = 2.0 ** -4
C = np.array([[T0 + 2 * h * i + h, -1 + 2 * h * j + h, -1 + 2 * h * k + h] for i in range(16) for j in range(16) for k in range(16)])
total = 0; rec = []
for lev, fac in enumerate(FAC):
    f = np.array([fac[nm] for nm in NAMES])[:, None]
    fail = np.zeros(len(C), bool); meets = np.zeros(len(C), bool); worst = {}
    for dom in ('A', 'S'):
        Lc, meet, k3n = cell_letters(dom, C, h)
        Lf = Lc * f
        sb, nu = SB[dom]
        k = KB.k3(Lf[0], Lf[1], Lf[2], list(Lf[3:7]), list(Lf[7:10]), sb, nu)[0]
        k = np.where(meet, k, 0.0)
        meets |= meet; fail |= meet & (k >= TH[dom])
        worst[dom] = float(k.max())
    n = int(meets.sum()); nf = int(fail.sum()); total += n
    rec.append(dict(level=lev, halfwidth=h, cells=n, fail=nf, worst=worst))
    print('level %d (half-width 2^%d): %5d cells, %5d fail (%5.1f %%); worst cell k3 A %.0f (th %.0f), S %.0f (th %.0f)' % (
        lev, round(np.log2(h)), n, nf, 100.0 * nf / max(n, 1), worst['A'], TH['A'], worst['S'], TH['S']), flush=True)
    if nf == 0: break
    Cf = C[fail & meets]; h /= 2
    C = np.array([c + h * np.array(dd) for c in Cf for dd in [(a, b, g) for a in (-1, 1) for b in (-1, 1) for g in (-1, 1)]])
print('total cells evaluated: %d%s' % (total, '' if rec[-1]['fail'] == 0 else ' (failures remain at the last level given)'))
json.dump(dict(seed=seed, factors=FAC, levels=rec, total=total), open('cost_est2_s%d_%s' % (seed, sys.argv[2].split('/')[-1]), 'w'), indent=1)
