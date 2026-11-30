"""python3 cmpV.py NEWTAG OLDTAG: the containment, pointwise and at the supremum, of the constants dumped with G0V_NPZ
(first_*: C_1 of every family at x_D, C_1^(Gamma B) at omega 0.95/0.8/0.66/0.5, C_(1,rho); zero_*: C_S^f, C_S^h per mu): per case the
largest log10 new/old over the points (must be <= 0 for pointwise containment), the same for the suprema, and the targets (computed)."""
import numpy as np, json, sys, os
new, old = sys.argv[1], sys.argv[2]
CASES = [(1, '-2.0', 's1 D_A'), (2, '-2.0', 's2 D_A'), (1, '-1.1', 's1 D*'), (2, '-1.1', 's2 D*')]
for N in (4, 6):
    for s, u, nm in CASES:
        res = []
        for kind in ('first', 'zero'):
            fa = '%s_s%d_%d_%s%s.npz' % (kind, s, N, u, new); fb = '%s_s%d_%d_%s%s.npz' % (kind, s, N, u, old)
            if not (os.path.exists(fa) and os.path.exists(fb)): res.append('%s missing' % kind); continue
            A, B = np.load(fa), np.load(fb)
            pw, sp, worst = -9.0, -9.0, ''
            for k in A.files:
                if k not in B.files: continue
                a, b = A[k].ravel(), B[k].ravel(); r = np.log10(a / b); m = float(r.max()); q = float(np.log10(a.max() / b.max()))
                if m > pw: pw, worst = m, k
                sp = max(sp, q)
            res.append('%s: %d arrays, pointwise max log10 new/old %+.4f (%s), suprema max %+.4f' % (kind, len(A.files), pw, worst, sp))
        ja = 'levelV_s%d_%d_%s%s.json' % (s, N, u, new); jb = 'levelV_s%d_%d_%s%s.json' % (s, N, u, old)
        if os.path.exists(ja) and os.path.exists(jb):
            va = json.load(open(ja))['%.2f' % float(u)]['rule']['1|-']; vb = json.load(open(jb))['%.2f' % float(u)]['rule']['1|-']
            res.append('target %.3f vs %.3f (%+.3f); S_F %.2f vs %.2f' % (va[0], vb[0], va[0] - vb[0], va[23], vb[23]))
        print('L%d %-7s %s' % (N, nm, ' | '.join(res)))
