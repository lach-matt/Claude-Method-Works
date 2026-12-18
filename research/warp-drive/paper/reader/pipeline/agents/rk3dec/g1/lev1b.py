# R-K3-DEC: per-parent contraction on the complete level-1 chunks of my copy (reads g1/lev1.json, cen.npz, L01.npz).
import sys, json
sys.dont_write_bytecode = True
import numpy as np
S = '/tmp/claude-0/-home-user-Claude-Method-Works/36602a96-aefb-52fa-89f4-29a4ab038dc7/scratchpad/rk3dec'
R = json.load(open(S + '/g1/lev1.json')); Z = np.load(S + '/cen.npz'); P1 = np.load(S + '/copy/levels/L01.npz')
k0 = dict(zip(Z['ids'].tolist(), Z['k3'].tolist()))
print('L01 plan: %d cells, %d chunks; elements' % (len(P1['box']), int(P1['nchunk'])), {tuple(e): int(n) for e, n in zip(*np.unique(P1['elem'], axis=0, return_counts=True))})
par = {}
for r in R: par.setdefault(r['parent'], []).append(r)
THR = 21332.0333
for p, rs in sorted(par.items()):
    ks = [r['k3'] for r in rs]; kst = [r['k3'] for r in rs if r['meets_strip']]
    print('parent %4d elem %s k3 %.6g  children %d  max child k3 %.1f (strip %.1f)  ratio %.3g  hot children %d' % (
        p, tuple(rs[0]['elem']), k0[p], len(rs), max(ks), max(kst) if kst else float('nan'), max(ks) / k0[p], sum(k >= THR for k in ks)))
