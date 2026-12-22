"""RIG-LIE2: how much of a seed's cover a branch and bound must refine, from the program's k3 landscape with the lie5c
letters ('lam' dumps; the engine reproduces them to ~2 % at their maxima, part 1) and an overestimate factor F per
level (a cell's proved k3 over the largest node k3 in the cell, measured on tn's cells).  Level 0: half-width 2^-4
cells over D*'s chart box (16^3; a cell counts if it holds a node of D^kappa of either domain); a cell passes when
F * (largest node k3 in it, each case it meets) < the case's threshold (8/cap - 8)/5; failing cells split into 8.
The node grid is G0w's (48 x 37 x 15): cells holding no node take the largest k3 of the nodes in the 3^3 block around
them (an estimate, not a bound).  usage: cost_est.py SEED F0 F1 F2 ...   (F per level)"""
import sys, json, numpy as np
KAP = 0.01
seed = int(sys.argv[1]); F = [float(a) for a in sys.argv[2:]]
TH = {('1', 'A'): 21332.03, ('2', 'A'): 71110.3, ('1', 'S'): 9217.45, ('2', 'S'): 30729.5}
T0 = -1 - 2.0 ** -24
def load(us):
    Z = np.load('k3n_s%d_%s_lam.npz' % (seed, us))
    tg, sg, xg = Z['tg'], Z['sg'], Z['xg']
    sh = (len(tg), len(sg), len(xg))
    U, V = Z['U'], Z['V']
    ust = float(us)
    inD = (U + KAP * (V - 0.5) <= ust) & (V + KAP * (U + 10) <= 3.5)
    T, S, X = np.meshgrid(tg, sg, xg, indexing='ij')
    return T.ravel(), S.ravel(), X.ravel(), Z['k3'], inD
cases = []
for dom, us in (('A', '-2.0'), ('S', '-1.1')):
    cases.append((dom, TH[(str(seed), dom)]) + load(us))
def cellmax(level_h, centres):
    """per case: largest node k3 (in D^kappa) within each cell of half-width level_h around centres (n, 3)"""
    out = []
    for dom, th, T, S, X, k3, inD in cases:
        m = np.full(len(centres), -1.0)
        for i, c in enumerate(centres):
            sel = inD & (np.abs(T - c[0]) <= level_h) & (np.abs(S - c[1]) <= level_h) & (np.abs(X - c[2]) <= level_h)
            if sel.any():
                m[i] = k3[sel].max()
            else:
                sel = inD & (np.abs(T - c[0]) <= 3 * level_h) & (np.abs(S - c[1]) <= 3 * level_h) & (np.abs(X - c[2]) <= 3 * level_h)
                if sel.any(): m[i] = k3[sel].max()
        out.append((dom, th, m))
    return out
h = 2.0 ** -4
e = np.arange(16) * 2 * h + h
C = np.array([[T0 + 2 * h * i + h, -1 + 2 * h * j + h, -1 + 2 * h * k + h] for i in range(16) for j in range(16) for k in range(16)])
rec = []; total = 0
for lev, f in enumerate(F):
    cm = cellmax(h, C)
    meets = np.zeros(len(C), bool); fail = np.zeros(len(C), bool)
    for dom, th, m in cm:
        meets |= m >= 0
        fail |= (m >= 0) & (f * m >= th)
    n = int(meets.sum()); nf = int(fail.sum())
    rec.append(dict(level=lev, halfwidth=h, F=f, cells=n, fail=nf))
    total += n
    print('level %d half-width 2^%d F %.2f: %d cells, %d fail (%.2f %%)' % (lev, round(np.log2(h)), f, n, nf, 100.0 * nf / max(n, 1)))
    if nf == 0: break
    Cf = C[fail]; h /= 2
    C = np.array([c + h * np.array(d) for c in Cf for d in [(a, b, g) for a in (-1, 1) for b in (-1, 1) for g in (-1, 1)]])
print('total cells evaluated: %d' % total)
json.dump(dict(seed=seed, F=F, levels=rec, total=total), open('cost_est_s%d.json' % seed, 'w'), indent=1)
