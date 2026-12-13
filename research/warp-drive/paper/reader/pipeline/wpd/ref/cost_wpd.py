"""WP-D copy of RIG-LIE2's cost_est3.py (md5 of the original in NOTES.md), with two switches by environment:
  WPD_RULE = thr (default: the thresholds, as the original) or L<factor> (e.g. L1.08: a cell fails when k3 > factor x the
  model's own sup of k3 over the nodes of D^kappa, the per-case reference the jets pass refines against);
  WPD_DEEP = 1.25 (default, the original's factor beyond level 1) or q (from level 2 on, each letter's excess over 1 is
  quartered per level: f_(l+1) = 1 + (f_l - 1)/4).
RIG-LIE2: cost_est2 with a choice of refinement and a conversion to wall-hours.
Cells' proved letters are modelled as (the largest lam-node value of each letter in the cell's block of G0w's grid)
x (a per-letter overestimate factor of the cell's level); k3 per case (k3b upper end) against (8/cap - 8)/5 for every
case whose D^kappa the block meets.  Level 0: half-width 2^-4 over D*'s chart box (16^3).  A failing cell is split
into 8 (MODE iso) or into 2 along t only (MODE t).  The factors are given per level.
Cost: cells x (O / B + m) CPU seconds (O the per-batch overhead, m the marginal per cell, B the batch size), and the
wall-hours at a share s of one core (one job) and on four free cores (four jobs at s = 1).
Per-level overrides in FACTORS: '_e' (level 0 only: half-width 2^-e, default 4), '_div' (MODE iso: children per axis
of a failing cell, default 2), '_cpu' (CPU-s per cell at that level; default O / B + m).
usage: cost_est3.py SEED FACTORS.json MODE O m B  -> prints, and costest3_s<SEED>_<MODE>_<FACTORS>.json"""
import sys, json, numpy as np
import k3b as KB
KAP = 0.01
seed = int(sys.argv[1]); facf = sys.argv[2]; FAC = json.load(open(facf)); MODE = sys.argv[3]
O, m, B = float(sys.argv[4]), float(sys.argv[5]), int(sys.argv[6])
import os
THS = float(os.environ.get('THSCALE', '1'))   # sensitivity: thresholds divided by THSCALE (letters of the model too low)
TH = {'A': (21332.03 if seed == 1 else 71110.3) / THS, 'S': (9217.45 if seed == 1 else 30729.5) / THS}
RULE = os.environ.get('WPD_RULE', 'thr'); DEEP = os.environ.get('WPD_DEEP', '1.25'); DOMS = tuple(os.environ.get('WPD_DOMS', 'AS'))
NAMES = ['L1', 'L2', 'L3', 'LR0', 'LR1', 'LR2', 'LR3', 'H0', 'H1', 'H2']
T0 = -1 - 2.0 ** -24
D = {}
for dom, us in (('A', '-2.0'), ('S', '-1.1')):
    Z = np.load('k3n_s%d_%s_lam.npz' % (seed, us))
    tg, sg, xg = Z['tg'], Z['sg'], Z['xg']; sh = (len(tg), len(sg), len(xg))
    U, V = Z['U'].reshape(sh), Z['V'].reshape(sh)
    inD = (U + KAP * (V - 0.5) <= float(us)) & (V + KAP * (U + 10) <= 3.5)
    Ls = np.stack([Z['Lk'][1], Z['Lk'][2], Z['Lk'][3], Z['LR'][0], Z['LR'][1], Z['LR'][2], Z['LR'][3], Z['H'][0], Z['H'][1], Z['H'][2]]).reshape((10,) + sh)
    D[dom] = dict(tg=tg, sg=sg, xg=xg, inD=inD, L=Ls)
SB = {d: KB.case_consts(seed, d) for d in ('A', 'S')}
if RULE.startswith('L'):
    fac_ = float(RULE[1:])
    for dom in ('A', 'S'):
        d = D[dom]; Lf = d['L'].reshape(10, -1)[:, d['inD'].ravel()]
        k = KB.k3(Lf[0], Lf[1], Lf[2], list(Lf[3:7]), list(Lf[7:10]), SB[dom][0], SB[dom][1])[0]
        TH[dom] = fac_ * float(np.max(k))
    print('rule %s: references (model sup of k3 over D^kappa nodes) x %.3f: A %.1f, S %.1f' % (RULE, fac_, TH['A'], TH['S']))
if DEEP == 'q':
    for l in range(2, len(FAC)):
        FAC[l] = dict(FAC[l]); FAC[l].update({nm: 1 + (FAC[l - 1][nm] - 1) / 4 for nm in NAMES})
    while len(FAC) < 8:
        FAC.append(dict(FAC[-1])); FAC[-1].update({nm: 1 + (FAC[-2][nm] - 1) / 4 for nm in NAMES})


def block(g, lo, hi):
    i = np.nonzero((g >= lo) & (g <= hi))[0]
    if len(i): return i[0], i[-1] + 1
    j = np.searchsorted(g, lo)
    return max(j - 1, 0), min(j + 1, len(g))


def cell_letters(dom, C, H):
    d = D[dom]; n = len(C)
    out = np.zeros((10, n)); meet = np.zeros(n, bool)
    for c in range(n):
        a0, a1 = block(d['tg'], C[c, 0] - H[c, 0], C[c, 0] + H[c, 0])
        b0, b1 = block(d['sg'], C[c, 1] - H[c, 1], C[c, 1] + H[c, 1])
        c0, c1 = block(d['xg'], C[c, 2] - H[c, 2], C[c, 2] + H[c, 2])
        mm = d['inD'][a0:a1, b0:b1, c0:c1]
        if not mm.any(): continue
        meet[c] = True
        out[:, c] = d['L'][:, a0:a1, b0:b1, c0:c1].reshape(10, -1).max(axis=1)
    return out, meet


E0 = FAC[0].get('_e', 4); h = 2.0 ** -E0; nn = 2 ** (E0 - 0)
C = np.array([[T0 + 2 * h * i + h, -1 + 2 * h * j + h, -1 + 2 * h * k + h] for i in range(nn) for j in range(nn) for k in range(nn)])
H = np.full(C.shape, h)
total = 0; rec = []; cpu = 0.0
for lev, fac in enumerate(FAC):
    f = np.array([fac[nm] for nm in NAMES])[:, None]
    print('level %d: half-width %.3g' % (lev, H[0, 0]), end='  ')
    fail = np.zeros(len(C), bool); meets = np.zeros(len(C), bool); worst = {'A': 0.0, 'S': 0.0}
    for dom in DOMS:
        Lc, meet = cell_letters(dom, C, H)
        Lf = Lc * f
        sb, nu = SB[dom]
        k = KB.k3(Lf[0], Lf[1], Lf[2], list(Lf[3:7]), list(Lf[7:10]), sb, nu)[0]
        k = np.where(meet, k, 0.0)
        meets |= meet; fail |= meet & (k >= TH[dom])
        worst[dom] = float(k.max())
    n = int(meets.sum()); nf = int(fail.sum()); total += n
    cpl = fac.get('_cpu', O / B + m); cpu += n * cpl
    rec.append(dict(level=lev, cells=n, fail=nf, worst=worst, cpu_per_cell=cpl))
    print('level %d: %6d cells, %6d fail (%5.1f %%); worst k3 A %.0f (th %.0f), S %.0f (th %.0f)' % (
        lev, n, nf, 100.0 * nf / max(n, 1), worst['A'], TH['A'], worst['S'], TH['S']), flush=True)
    if nf == 0: break
    sel = fail & meets
    Cf, Hf = C[sel], H[sel]
    if MODE == 'iso':
        dv = fac.get('_div', 2)
        off = (2 * np.arange(dv) + 1 - dv) / dv
        dd = np.array([(a, b, g) for a in off for b in off for g in off], float)
        C = (Cf[:, None, :] + Hf[:, None, :] * dd[None]).reshape(-1, 3); H = np.repeat(Hf / dv, dv ** 3, axis=0)
    else:
        dd = np.array([(-1, 0, 0), (1, 0, 0)], float)
        Hn = Hf.copy(); Hn[:, 0] *= 0.5
        C = (Cf[:, None, :] + Hn[:, None, :] * dd[None]).reshape(-1, 3); H = np.repeat(Hn, 2, axis=0)
out = dict(seed=seed, mode=MODE, factors=FAC, levels=rec, total=total, unresolved=rec[-1]['fail'] > 0, O=O, m=m, B=B,
           cpu_s=cpu, wall_h={'s0.2': cpu / 0.2 / 3600, 's0.45': cpu / 0.45 / 3600, 's0.7': cpu / 0.7 / 3600, '4cores': cpu / 4 / 3600})
print('total %d cells%s; CPU %.3g s = %.1f core-hours; wall-hours: %.1f at 0.2 core, %.1f at 0.45, %.1f at 0.7, %.1f on 4 free cores' % (
    total, ' (failures remain)' if out['unresolved'] else '', cpu, cpu / 3600, out['wall_h']['s0.2'], out['wall_h']['s0.45'], out['wall_h']['s0.7'], out['wall_h']['4cores']))
json.dump(out, open(os.environ.get('WPD_OUT', 'cost_wpd_s%d_%s_%s_%s_%s.json' % (seed, ''.join(DOMS), RULE, DEEP, facf.split('/')[-1].replace('.json', ''))), 'w'), indent=1)
